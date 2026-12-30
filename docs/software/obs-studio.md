---
title: "OBS Studio"
seo_title: "在 Armbian 上安装 OBS Studio"
description: "在 Armbian 上安装和运行 OBS Studio。安装适合设备的 OBS Studio 构建，可使用硬件加速。适用于 ARM64 和 x86 单板计算机。"
category: "Media"
comments: true
---
# OBS Studio


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · :material-book-open-variant:{ title="文档" } [文档](https://obsproject.com/)


<!--- header START from tools/include/markdown/OBS001-header.md --->
OBS Studio 会采用适合开发板的构建版本，方式与 Jellyfin 模块相同。支持硬件编码的开发板可以使用硬件编码器。

- **arm64 Rockchip RK3588**（厂商内核，Debian Trixie 或 Ubuntu Resolute）。安装 `obs-studio-rockchip`，由 [obs-jfmpp](https://github.com/HeyMeco/obs-jfmpp) 基于带 Rockchip MPP 与 RGA 的 jellyfin-ffmpeg 构建。包含 *Rockchip MPP H.264/HEVC* 硬件编码器、用于 RK3588 HDMI 输入的 Rockchip HDMI Input 来源、用于 MIPI CSI 传感器的 Rockchip 摄像头来源，以及浏览器来源。硬件编码和 HDMI 输入需要厂商内核（`/dev/mpp_service`、`/dev/rga`）。该软件包提供并替代发行版的 `obs-studio`，同时为 MPP、RGA 和 DMA heap 设备安装 udev 规则。仓库中缺少 `obs-studio-rockchip` 时，将安装发行版的 `obs-studio`，该版本缺少上述编码器和来源。
- **带 NVIDIA GPU 的 x86 设备**。使用发行版的 `obs-studio`，运行时使用 *NVENC*（需要 NVIDIA 专有驱动）。
- **使用 Intel 或 AMD 的 x86 设备**。使用发行版的 `obs-studio`，通过 `/dev/dri` 使用 *VAAPI*。
- **其他 amd64 或 arm64 设备**。使用发行版的 `obs-studio`，通过 *x264* 进行软件编码。

菜单项在 amd64 和 arm64 上显示。安装会刷新软件包列表，然后报告所用软件包和可用的加速方式。可以在 OBS 的「设置 → 输出」选择硬件编码器。已有配置文件会继续使用原来的编码器。

<!--- header STOP from tools/include/markdown/OBS001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Media → OBS Studio**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://obsproject.com/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd OBS001
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_obs install` |
| 移除 OBS Studio | `armbian-config --api module_obs remove` |
| 查看状态 | `armbian-config --api module_obs status` |
| 检查支持情况 | `armbian-config --api module_obs supported` |
| 查看帮助 | `armbian-config --api module_obs help` |

---

_本应用归入 Armbian [媒体服务器、整理与编辑工具](/software/media/) 分类。_
