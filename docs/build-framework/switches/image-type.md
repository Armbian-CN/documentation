---
seo_title: "Armbian 镜像类型选项：精简版与桌面版"
description: "使用 BUILD_MINIMAL 构建精简命令行镜像，或使用 BUILD_DESKTOP、DESKTOP_ENVIRONMENT 和 DESKTOP_TIER 构建桌面镜像。"
---

# 镜像类型 { #image }

Armbian 提供三类镜像：仅含基本命令行软件的精简版、标准命令行或服务器版（以下两个选项均未启用时的默认类型），以及桌面版。构建桌面镜像时还可以选择桌面环境和预装应用档位。

#### BUILD_MINIMAL

`string`

- `yes`：构建仅含必要软件包的精简命令行镜像。
- `no`（默认）

生成尽可能小的镜像，不安装桌面，也不包含标准命令行镜像附带的其他服务器工具。它启动较快，适用于无显示器的设备及单应用部署，便于按需安装软件。此选项与 `BUILD_DESKTOP=yes` 互斥。两个选项均为 `no` 时构建标准命令行或服务器镜像。

#### BUILD_DESKTOP

`string`

- `yes`：构建带图形桌面的镜像。
- `no`（默认）

在基础系统上安装图形桌面。使用 [`DESKTOP_ENVIRONMENT`](#desktop_environment) 选择桌面环境，使用 [`DESKTOP_TIER`](#desktop_tier) 选择预装软件档位。交互构建时会提示选择这两项。此选项与 `BUILD_MINIMAL=yes` 互斥。

#### DESKTOP_ENVIRONMENT

`string`

设置 `BUILD_DESKTOP=yes` 时要安装的桌面环境，例如 `xfce`、`gnome`、`kde-plasma`、`mate` 或 `cinnamon`。在命令行设置后会跳过交互提示。[armbian-config](/config/desktops/) 会按发行版定义可选桌面，各板型与发行版组合的可用环境可能不同。

#### DESKTOP_TIER

`string`

- `minimal`：只安装桌面环境，几乎不附带额外应用。
- `mid`：桌面环境及常用应用，例如浏览器、文件管理器、媒体播放器与工具（交互模式下的默认选项）。
- `full`：桌面环境及全套预装应用，包括占用空间较多的办公和生产力软件。

控制桌面镜像中预装的软件数量，以便在镜像大小和开箱可用性之间取舍。

#### TUNING_PROFILE

`string` · 默认：桌面镜像为 `desktop`，其他镜像为 `sbc`

- `sbc`：从 SD 卡或 eMMC 启动，尽量减少写入以延长闪存寿命。
- `balanced`：使用发行版默认设置。
- `desktop`：交互式使用，优先保持图形界面的响应速度。
- `builder`：使用 SSD 或 NVMe 的编译或 CI 主机。
- `nas`：有大量持续写入的文件服务器。
- `none`：不应用调优方案。

指定镜像首次启动时应用的 [armbian-config 调优方案](/config/storage/#tuning-profile)。调优方案设置交换倾向、脏数据上限、回写间隔、ext4 提交间隔和 CPU 能耗偏好。启动后仍可通过 `armbian-config` 更改。
