---
seo_title: "Armbian 构建目标选项：BOARD、BRANCH 和 RELEASE"
description: "设置 Armbian 的构建板型 BOARD、内核分支 BRANCH 和用户空间发行版 RELEASE。"
---

# 构建目标 { #target }

选择开发板、内核分支和用户空间发行版。指定这些选项即可跳过对应的交互提示。

#### BOARD

`string`

手动指定开发板即可跳过选择提示。值为[去掉扩展名的板型配置文件名](https://github.com/armbian/build/tree/main/config/boards)，例如 `BOARD=bananapim5` 会加载 `config/boards/bananapim5.conf`。文件定义参见[开发板配置](/build-framework/board-configuration/)。

#### BRANCH

`string`

- `vendor`
- `legacy`
- `current`（推荐）
- `edge`

手动指定内核和 U-Boot 分支即可跳过选择提示。

!!! tip "板型支持范围"
    并非所有板型都支持列出的全部分支。

#### RELEASE

`string`

官方支持：

- `trixie` (Debian 13)
- `noble` (Ubuntu 24.04)
- `resolute` (Ubuntu 26.04)

社区支持：

- `bookworm` (Debian 12)
- `forky` (Debian 14)
- `sid` (Debian unstable)
- `jammy` (Ubuntu 22.04)

手动指定用户空间发行版即可跳过选择提示。各发行版的支持状态记录在 [`config/distributions/<release>/support`](https://github.com/armbian/build/tree/main/config/distributions)；标为 `eos` 的发行版已停止支持，未列入上表。

!!! tip "官方支持范围"
    官方只支持上游 Debian 或 Ubuntu 的稳定版本或 LTS 版本。其他版本的可用性因情况而异。

#### IMAGE_VERSION

`string` · 默认：框架计算出的 `REVISION`

覆盖镜像输出中的版本字符串。此值用于镜像文件名（`<VENDOR>_<IMAGE_VERSION>_<board>_<release>_...`）和镜像中的系统标识（`/etc/issue`、`/etc/os-release`）。留空时使用框架计算的版本，设置后可为定制镜像使用自己的版本号。
