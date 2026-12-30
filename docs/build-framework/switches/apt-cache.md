---
seo_title: "Armbian 构建的 APT 缓存选项"
description: "使用 apt-cacher-ng、本地 .deb 缓存和 APT 代理加速重复构建，并配置 ORAS 客户端来源。"
---

# APT 缓存 { #apt }

跨多次构建保存 Debian 和 Ubuntu 软件包，避免重复下载。

#### MANAGE_ACNG

`string` · 默认：`no`

控制是否使用 `apt-cacher-ng`。它是面向 Debian 和 Ubuntu 软件仓库的缓存代理，可以从磁盘提供已下载的软件包，加快重复构建。默认关闭。接受 `yes`、`no` 或下述完整 URL。除 `yes`、`no` 或空值外，必须提供有效的 `http` 或 `https` URL，否则构建会中止。

- `yes` 在构建主机上启动由框架管理的 `apt-cacher-ng` 实例。此模式不兼容容器构建。
- 也可提供自行管理的 `apt-cacher-ng` 实例地址，例如 `"http://apt-cacher.example.com:3142"`。

#### APT_PROXY_ADDR

`string` · 默认：空

外部 APT 缓存代理地址，用于初始化根文件系统及在 chroot 中执行 APT 操作。**默认留空**，也就是不使用外部代理。设置后，如果 `MANAGE_ACNG` 未管理自己的实例，debootstrap 和 chroot 中的 APT 会使用此代理。CI 运行器通常设置该值以共享缓存。如果用 `MANAGE_ACNG=yes` 管理实例且未指定此地址，则默认使用 `localhost:3142`。

#### APT_CACHER_NG_CACHE_DIR

`string` · 默认：`/var/cache/apt-cacher-ng`

由 `MANAGE_ACNG=yes` 管理的 `apt-cacher-ng` 实例保存软件包缓存的位置。默认使用 `/var/cache/apt-cacher-ng`。容量不足时可改用更大或更快的卷，也可以将其指向持久存储，让不同构建共享缓存。

#### USE_LOCAL_APT_DEB_CACHE

`string` · 默认：`yes`

将已下载的 `.deb` 文件缓存在 `$SRC/cache/aptcache`，后续构建可复用未变化的软件包。默认启用，可缩短重复构建的时间。设为 `no` 时每次都重新下载，耗时和流量会增加，框架也会给出提示。

#### ORAS_REPO

`string` · 默认：`oras-project`

指定下载 ORAS 客户端二进制文件的 GitHub 组织。ORAS 用于推送和拉取 OCI 缓存产物。默认从上游 `oras-project` 下载，也可指定分支项目或镜像。没有官方二进制文件的架构（如 loong64）由框架自动切换来源，通常无需手动设置。
