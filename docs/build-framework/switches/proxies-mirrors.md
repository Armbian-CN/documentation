---
seo_title: "Armbian 构建代理与镜像站选项"
description: "使用 HTTP、HTTPS 或 Git 代理及区域镜像站下载构建所需的源码、固件和软件包。"
---

# 镜像站与代理 { #mirrors }

这些选项控制源码和软件包的下载途径。如果构建主机通过单位代理上网，或访问默认上游源较慢，可选择 HTTP 代理、区域镜像站或 Git 代理。

#### USE_MAINLINE_GOOGLE_MIRROR

`string` · 默认：`no`

从 `googlesource.com` 镜像而非官方的 `git.kernel.org` 获取主线内核源码。访问官方源较慢或不稳定时可启用。它等同于设置 `MAINLINE_MIRROR=google`。

#### USE_GITHUB_UBOOT_MIRROR

`string` · 默认：`no`

旧版简写，等效于 `UBOOT_MIRROR=github`。默认已经使用 GitHub 镜像。设为 `yes` 时会覆盖其他 `UBOOT_MIRROR` 值，包括通过 `REGIONAL_MIRROR=china` 选中的 `gitee`。

#### DOWNLOAD_MIRROR

`string`

选择下载交叉编译工具链及访问 Debian 或 Ubuntu 软件包仓库使用的镜像站。留空使用官方源。默认源较慢时可选下列区域镜像：

- `china`：使用清华大学镜像站 `mirrors.tuna.tsinghua.edu.cn`。
- `bfsu`：使用北京外国语大学镜像站 `mirrors.bfsu.edu.cn`。
- 留空：使用官方源。

#### LOCAL_MIRROR

`string` · 默认：自动选择

指定 Armbian APT 镜像站，覆盖自动选择结果。**只填写主机名和路径，不含协议。** 构建写入 APT 源时会加上 `http://`，例如 `LOCAL_MIRROR="apt.example.com/armbian"` 变成 `http://apt.example.com/armbian`。若填 `https://…` 则会生成无效的 `http://https://…`。需要使用内部镜像或就近镜像时可手动指定。

#### MAINLINE_MIRROR

`string`

选择从哪个 `linux-stable.git` 镜像克隆主线内核。留空使用官方的 `git.kernel.org`。访问官方源较慢时可尝试下列镜像：

- `google`：使用 Google 镜像，与 `USE_MAINLINE_GOOGLE_MIRROR=yes` 相同。
- `tuna`：使用清华大学镜像。
- `bfsu`：使用北京外国语大学镜像，内容与 `tuna` 类似。
- `gitverse`：使用 GitVerse（`gitverse.ru`）镜像。
- `github`：内核使用 GitHub 上的稳定版镜像（`github.com/gregkh/linux`），固件仍从 `git.kernel.org` 获取。
- 留空：使用 `git.kernel.org`。

#### UBOOT_MIRROR

`string`

为主线 U-Boot（`MAINLINE_UBOOT_SOURCE`）选择 `u-boot.git` 源。

- 留空（默认）或 `github`：由 `GITHUB_SOURCE` 指定的 GitHub 镜像。
- `gitee`：Gitee 镜像，可供中国大陆用户选用。
- `denx`：官方上游 `git.u-boot-project.org`。`source.denx.de` 会重定向到该地址。

#### GITHUB_MIRROR

`string`

为构建要克隆的 GitHub 仓库选择镜像或代理。直接连接 GitHub 时留空。默认直连较慢或受网络环境限制时，可选择以下选项：

- `fastgit`：使用 FastGit 镜像（`hub.fastgit.xyz`）。
- `ghproxy`：使用 GitHub 代理，默认主机为 `ghfast.top`，可用 `GHPROXY_ADDRESS` 覆盖。
- `gitclone`：使用 gitclone.com 镜像。
- `gitproxy`：使用 Git 透传代理，由 `GITPROXY_ADDRESS` 提供基础 URL，例如不带末尾斜杠的 `https://gitproxy.example.com/github.com`。CI 运行器导出 `GITPROXY_ADDRESS` 后会自动选用。
- 留空：直接连接 GitHub。

#### GHCR_MIRROR

`string`

- `nju`：`ghcr.nju.edu.cn`。
- `dockerproxy`：`ghcr.dockerproxy.net`，也可通过 `GHCR_MIRROR_ADDRESS` 指定地址。

选择公开的 ghcr.io 镜像，用作 `OCI_PROXY`。构建通过该镜像读取产物和 Git 树，并信任其内容。上传仍发往 `OCI_SERVER`。

#### GITPROXY_ADDRESS

`string`

`GITHUB_MIRROR=gitproxy` 使用的透传代理基础 URL。所有源码克隆请求都以该地址替换 `https://github.com`。例如 `https://gitproxy.example.com/github.com`，末尾不带斜杠。CI 运行器导出该变量时，`GITHUB_MIRROR` 自动设为 `gitproxy`。仅在有可信的自管代理时手动设置。

#### REGIONAL_MIRROR

`string`

一次应用一组区域镜像预设。显式指定的镜像优先于预设，可分别覆盖。留空使用标准上游源。

- `china`: MAINLINE_MIRROR=`tuna`, UBOOT_MIRROR=`gitee`, GITHUB_MIRROR=`ghproxy`, GHCR_MIRROR=`nju`, DOWNLOAD_MIRROR=`china`
- 留空：使用默认设置。

#### HTTP_PROXY

`string` · 默认：空

HTTP 流量使用的代理 URL，会传给构建容器和其中运行的工具。只有需要通过 HTTP 代理联网时才设置。

#### HTTPS_PROXY

`string` · 默认：空

HTTPS 流量使用的代理 URL，会传给构建容器和其中运行的工具。只有需要通过代理访问 HTTPS 时才设置。

#### FTP_PROXY

`string` · 默认：空

FTP 流量使用的代理 URL，会传给构建容器和其中运行的工具。只有需要通过代理访问 FTP 时才设置。

#### NO_PROXY

`string` · 默认：空

不走上述代理的主机和域名列表，以逗号分隔。此项会传给构建容器及其中运行的工具，可用于让内部主机、镜像站或注册表直连。

#### NAMESERVER

IPv4 地址 · 默认：自动检测，检测失败时用 `1.0.0.1`

**构建期间 chroot 内**下载软件包使用的 DNS 解析器。成品镜像仍由 DHCP 或 systemd 管理 DNS。未设置时，框架从主机的 `/etc/resolv.conf` 中自动选择可用的解析器，失败时回退到 Cloudflare 的 `1.0.0.1`。例如在隔离网络中，如果 chroot 无法访问主机所用的解析器，可以显式设置。

#### GITHUB_SOURCE

`string` · 默认：`https://github.com`

下载辅助工具和部分源码时使用的 GitHub 基础 URL，例如 `bat`、`oras` 和 oh-my-zsh。可指定 GitHub 镜像或缓存代理。和 `GITHUB_MIRROR` 选择镜像预设不同，此项会直接替换 URL。

#### ARMBIAN_FIRMWARE_SOURCE

`string` · 默认：`https://github.com/armbian/firmware`

构建 Armbian 固件软件包时使用的二进制固件 Git 仓库。可指向派生项目或本地镜像。用 `ARMBIAN_FIRMWARE_BRANCH` 选择 Git 引用。

旧名称 `ARMBIAN_FIRMWARE_GIT_SOURCE` 仍可使用。

#### ARMBIAN_FIRMWARE_BRANCH

`string` · 默认：`branch:master`

构建固件软件包时使用的 `ARMBIAN_FIRMWARE_SOURCE` 引用。使用 `branch:<name>`、`tag:<name>` 或 `commit:<sha1>`。

旧名称 `ARMBIAN_FIRMWARE_GIT_BRANCH` 仍可使用，接受 `master` 等普通分支名。

#### MAINLINE_FIRMWARE_BRANCH

`string` · 默认：空

`armbian-firmware-full` 软件包所用的 `linux-firmware` Git 引用。留空时选用最新的发布标签，构建框架会缓存查询结果 6 小时。

可以设为 `tag:20260916` 或 `commit:<sha1>` 等值固定版本。使用 `branch:main` 则会持续跟随上游，固件版本可能每天变化。
