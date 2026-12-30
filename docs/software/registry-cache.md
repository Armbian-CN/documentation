---
title: "registry-cache"
seo_title: "在 Armbian 上安装 registry-cache"
description: "在 Armbian 上安装和运行 registry-cache。缓存单个 OCI 注册表的内容。适用于 ARM64 和 x86 单板计算机。"
image: /images/REG001.png
category: "Management"
comments: true
---
# registry-cache


<!--- section image START from tools/include/images/REG001.png --->
![registry-cache](/images/REG001.png){ .app-logo }
<!--- section image STOP from tools/include/images/REG001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://distribution.github.io/distribution/recipes/mirror/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:5000`


<!--- header START from tools/include/markdown/REG001-header.md --->
**registry-cache** 为单个 OCI 注册表提供只读缓存，默认使用 `ghcr.io`。下载的内容保存在本地磁盘。标签查询仍发送到注册表，因此缓存服务需要能够访问该注册表。

Armbian 在 `ghcr.io` 上存放构建产物和 Git 树。运行多个运行器的构建主机只需下载每份产物一次。

**主要功能**

- 只读缓存，通过单端口（`5000`）和单个容器（[Distribution 注册表](https://distribution.github.io/distribution/)）部署。
- 缓存有效期为 7 天。
- 本机及其 Docker 容器可访问。若要在局域网提供服务，请在安装时设置 `BIND_ADDRESS`。

!!! warning "明文 HTTP"
    该缓存没有 TLS 或认证功能，只应在受信任的局域网提供服务。

<!--- header STOP from tools/include/markdown/REG001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Management → registry-cache**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://distribution.github.io/distribution/recipes/mirror/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd REG001
~~~


<!--- footer START from tools/include/markdown/REG001-footer.md --->
=== "Armbian 构建"

    ```sh
    ./compile.sh OCI_PROXY=<address>:5000 ...
    ```

=== "目录"

    - 缓存目录 `/armbian/registry-cache/data/`

=== "查看日志"

    ```sh
    docker logs -f registry-cache
    ```

<!--- footer STOP from tools/include/markdown/REG001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_registry_cache install` |
| 移除 OCI 注册表缓存 | `armbian-config --api module_registry_cache remove` |
| 彻底清除 OCI 注册表缓存及其缓存目录 | `armbian-config --api module_registry_cache purge` |
| 查看状态 | `armbian-config --api module_registry_cache status` |
| 查看帮助 | `armbian-config --api module_registry_cache help` |

---

_本应用归入 Armbian [远程文件与系统管理工具](/software/management/) 分类。_
