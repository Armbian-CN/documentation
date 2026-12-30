---
seo_title: "Armbian ccache-remote 扩展：共享编译缓存"
description: "通过 Redis 或 HTTP WebDAV 在构建主机之间共享 ccache，加快内核和 U-Boot 的重复编译。"
---

# 扩展：ccache-remote { #extension-ccache-remote }

[ccache](https://ccache.dev/) 缓存编译对象，可加快内核和 U-Boot 的重复构建。默认每台主机各用一份本地缓存。此扩展提供共享远程缓存，可让多台构建机、CI 服务器和开发者工作站复用此前编译的对象。

适用场景：

- 在家庭实验室里使用多块单板计算机构建。第一台机器写入缓存，其他机器之后可复用。
- CI 服务器和开发者的笔记本共用一个缓存，开发者可复用 CI 编译的对象。
- 主机磁盘被清空，本地缓存丢失，但远程缓存仍可用。

扩展支持两种后端：

- **Redis**：延迟较低，适用于高速局域网。缓存驻留在服务器内存中，容量受可用内存限制。
- **HTTP/WebDAV**（nginx）：延迟略高，但缓存存放在磁盘，可以提供远大于内存的容量。适合容量优先的场景。

### 自动发现和手动配置 { #auto-discovery-vs-explicit-configuration }

最简单的部署方式是 **Avahi（DNS-SD）**。服务器发布缓存服务，且各构建主机已安装 Avahi 后，只需启用扩展即可，无需填写 URL。

如果不能或不准备使用 Avahi，请通过 `CCACHE_REMOTE_STORAGE` 指定服务器 URL。远程服务器也可用 `CCACHE_REMOTE_DOMAIN` 进行 DNS SRV 查询。参见[参数](#parameters)。

此扩展会自动启用 [`ccache`](../switches/performance.md#ccache)，设置 `PRIVATE_CCACHE=yes` 并负责 ccache 配置，包括将设置传入 Docker 容器。

## 快速开始 { #quick-start }

如果局域网内的缓存服务器已经在运行，并通过 DNS-SD（Avahi）发布服务，可以直接启用扩展：

```bash
./compile.sh BOARD=<board> BRANCH=<branch> ENABLE_EXTENSIONS="ccache-remote"
```

显式指定 Redis 服务器：

```bash
./compile.sh BOARD=<board> BRANCH=<branch> \
  ENABLE_EXTENSIONS="ccache-remote" \
  CCACHE_REMOTE_STORAGE="redis://192.168.1.65:6379"
```

显式指定 HTTP/WebDAV 服务器：

```bash
./compile.sh BOARD=<board> BRANCH=<branch> \
  ENABLE_EXTENSIONS="ccache-remote" \
  CCACHE_REMOTE_STORAGE="http://192.168.1.65:8088/ccache/"
```

通过用户配置文件持续启用：

```bash
enable_extension "ccache-remote"
# optionally:
# CCACHE_REMOTE_STORAGE="redis://192.168.1.65:6379"
```

## 要求 { #requirements }

- **ccache**：版本 4.4 或更新，需支持远程存储。
- **Redis 后端**：构建主机能够访问 Redis 服务器。
- **HTTP 后端**：带 WebDAV 模块的 nginx（`nginx-extras`）。
- **自动发现**：构建主机上有 `avahi-browse`（由 `avahi-utils` 提供）。

## 参数 { #parameters }

| 变量 | 默认值 | 说明 |
|---|---|---|
| **`CCACHE_REMOTE_STORAGE`** | 空 | 远程存储 URL，未设置时尝试自动发现。 |
| **`CCACHE_REMOTE_DOMAIN`** | 空 | 用于 DNS SRV 发现的域名，例如 `example.com`。 |
| **`CCACHE_REMOTE_ONLY`** | `no` | 设为 `yes` 时关闭本地缓存，仅使用远程存储，以节省磁盘空间。 |
| **`CCACHE_REDIS_CONNECT_TIMEOUT`** | `500` | Redis 连接超时，单位为毫秒。 |
| **`CCACHE_READONLY`** | 空 | 设为任意非空值时只读取缓存，不写入新条目。 |
| **`CCACHE_RECACHE`** | 空 | 重新编译并更新缓存，不复用已有缓存条目。 |
| **`CCACHE_RESHARE`** | 空 | 将已有的本地缓存条目推送到远程存储。 |
| **`CCACHE_MAXSIZE`** | 空 | 本地缓存上限，例如 `10G`。 |
| **`CCACHE_NAMESPACE`** | 空 | 用于隔离项目或分支缓存的命名空间。 |
| **`CCACHE_DISABLE`** | 空 | 设为任意非空值时完全关闭 ccache。 |

支持变量的完整列表见扩展源码中的 `CCACHE_PASSTHROUGH_VARS` 数组，或 [ccache 远程存储配置参考](https://ccache.dev/manual/latest.html#config_remote_storage)。

### CCACHE_REMOTE_STORAGE 的 URL 格式 { #ccache_remote_storage-url-format }

```text
Redis:  redis://[[USER:]PASSWORD@]HOST[:PORT][|attribute=value...]
HTTP:   http://HOST[:PORT]/PATH/[|attribute=value...]
```

常见属性：

| 属性 | 默认值 | 说明 |
|---|---|---|
| `connect-timeout` | `100` ms | 连接超时。网速较慢时可调大。 |
| `operation-timeout` | `10000` ms | 单次操作超时。 |

示例：

```text
redis://192.168.1.65:6379|connect-timeout=500
redis://default:secretpass@192.168.1.65:6379|connect-timeout=500
http://192.168.1.65:8088/ccache/
```

!!! warning
    Redis 密码直接放入 URL 时，不能包含 `/`、`+`、`=` 或空格，否则会影响解析。可用以下命令生成兼容的密码：
    ```bash
    openssl rand -hex 24
    ```

## 发现缓存服务器 { #server-discovery }

如果没有设置 `CCACHE_REMOTE_STORAGE`，扩展按以下顺序尝试自动发现：

1. **DNS-SD**（mDNS 或 Avahi）：在局域网中查找 `_ccache._tcp`。构建主机需要安装 `avahi-browse`，服务器需要发布 DNS-SD 服务。如果同时发现 Redis 与 HTTP，优先使用 Redis。

2. **DNS SRV**：已设置 `CCACHE_REMOTE_DOMAIN` 时，查询 `_ccache._tcp.DOMAIN`。适合远程或云端构建服务器。

3. **旧版 mDNS**：为兼容旧设置，尝试解析 `ccache.local`，使用 6379 端口的 Redis。

以上方式均未找到服务器时，自动回退到本地缓存。

## 多主机共享缓存的条件 { #cache-sharing-requirements }

要在多台机器间共享缓存，**Armbian 源码树在各主机上的路径必须一致**，例如 `/home/build/armbian`。ccache 会将工作目录计入缓存键，路径不同时不会命中同一条目。

Docker 构建使用统一的容器内部路径，不受此限制。

## 配置服务器 { #server-setup }

### Redis（推荐） { #redis-recommended }

1. 安装：

    ```bash
    apt install redis-server avahi-daemon avahi-utils
    ```

2. 配置 Redis。从扩展目录复制 `misc/redis/redis-ccache.conf` 并在 `/etc/redis/redis.conf` 中引入：

    ```bash
    echo "include /etc/redis/redis-ccache.conf" >> /etc/redis/redis.conf
    systemctl restart redis-server
    ```

3. 设置密码。服务器位于非隔离网络时尤其需要：

    ```bash
    openssl rand -hex 24   # use output as password
    # set requirepass <password> in redis-ccache.conf
    ```

4. 发布 DNS-SD 服务，以便构建主机自动发现：

    ```bash
    # Static (always advertise):
    cp misc/avahi/ccache-redis.service /etc/avahi/services/

    # Or tied to redis-server lifecycle:
    cp misc/systemd/ccache-avahi-redis.service /etc/systemd/system/
    systemctl enable --now ccache-avahi-redis
    ```

### HTTP/WebDAV (nginx)

1. 安装：

    ```bash
    apt install nginx-extras avahi-daemon avahi-utils
    ```

2. 启用 WebDAV 站点：

    ```bash
    cp misc/nginx/ccache-webdav.conf /etc/nginx/sites-available/ccache-webdav
    ln -s /etc/nginx/sites-available/ccache-webdav /etc/nginx/sites-enabled/
    mkdir -p /var/cache/ccache-webdav/ccache
    chown -R www-data:www-data /var/cache/ccache-webdav
    systemctl reload nginx
    ```

3. 验证：

    ```bash
    curl -X PUT -d "test" http://localhost:8088/ccache/test.txt
    curl http://localhost:8088/ccache/test.txt
    ```

    !!! warning
        示例 nginx 配置没有认证。只应在可信的专用网络上使用。

4. 发布 DNS-SD 服务：

    ```bash
    cp misc/avahi/ccache-webdav.service /etc/avahi/services/
    ```

### DNS SRV 记录（远程服务器） { #dns-srv-records-remote-servers }

构建主机无法通过 mDNS 访问缓存服务器时，请设置 `CCACHE_REMOTE_DOMAIN` 并创建下列 DNS 记录：

Redis 后端：
```text
_ccache._tcp.example.com.  SRV  0 0 6379 ccache.example.com.
_ccache._tcp.example.com.  TXT  "type=redis"
```

HTTP/WebDAV 后端：
```text
_ccache._tcp.example.com.  SRV  0 0 8088 ccache.example.com.
_ccache._tcp.example.com.  TXT  "type=http" "path=/ccache/"
```

### mDNS 客户端要求 { #mdns-client-requirements }

若要在构建主机上解析 `.local` 主机名，请运行：

```bash
# Option A: systemd-resolved
apt install libnss-resolve

# Option B: standalone
apt install libnss-mdns
```

## 参考资料 { #references }

- [ccache 远程存储文档](https://ccache.dev/manual/latest.html#config_remote_storage)
- [ccache Redis 配置指南](https://ccache.dev/howto/redis-storage.html)
- [ccache HTTP 配置指南](https://ccache.dev/howto/http-storage.html)
