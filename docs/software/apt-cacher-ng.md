---
title: "apt-cacher-ng"
seo_title: "在 Armbian 上安装 apt-cacher-ng"
description: "在 Armbian 上安装和运行 apt-cacher-ng。为 Debian 和 Ubuntu 的 apt 下载提供本地缓存。适用于 ARM64 和 x86 单板计算机。"
image: /images/APT001.png
category: "Management"
comments: true
---
# apt-cacher-ng


<!--- section image START from tools/include/images/APT001.png --->
![apt-cacher-ng](/images/APT001.png){ .app-logo }
<!--- section image STOP from tools/include/images/APT001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://www.unix-ag.uni-kl.de/~bloch/acng/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:3142`


<!--- header START from tools/include/markdown/APT001-header.md --->
**apt-cacher-ng** 是 Debian 和 Ubuntu apt 仓库的 HTTP 缓存代理。局域网上第一台下载某个 `.deb` 的主机会填充缓存，其他主机随后执行 `apt-get install` 或 `apt-get dist-upgrade` 时可从本地磁盘获取同一软件包，节省广域网带宽，并将数分钟的升级缩短到数秒。

**主要功能**

- 为 `deb.debian.org`、`archive.ubuntu.com` 及厂商镜像站提供透明 HTTP 代理。
- 使用单一端口（`3142`）和单个容器部署。
- 在 `/acng-report.html` 查看各软件包的缓存命中率。
- 缓存保存在宿主机绑定挂载目录中，容器重启后仍可使用。

<!--- header STOP from tools/include/markdown/APT001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Management → apt-cacher-ng**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://www.unix-ag.uni-kl.de/~bloch/acng/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd APT001
~~~


<!--- footer START from tools/include/markdown/APT001-footer.md --->
=== "客户端配置"

    在局域网中每台使用 apt 的主机上配置如下。

    ```sh
    echo 'Acquire::http::Proxy "http://<your.IP>:3142";' \
      | sudo tee /etc/apt/apt.conf.d/00aptproxy
    ```

=== "目录"

    - 缓存目录 `/armbian/apt-cacher-ng/cache/`

=== "查看日志"

    ```sh
    docker logs -f apt-cacher-ng
    ```

<!--- footer STOP from tools/include/markdown/APT001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_aptcacherng install` |
| 移除 apt-cacher-ng | `armbian-config --api module_aptcacherng remove` |
| 彻底清除 apt-cacher-ng 及缓存目录 | `armbian-config --api module_aptcacherng purge` |
| 查看状态 | `armbian-config --api module_aptcacherng status` |
| 查看帮助 | `armbian-config --api module_aptcacherng help` |

---

_本应用归入 Armbian [远程文件与系统管理工具](/software/management/) 分类。_
