---
seo_title: "Armbian 镜像品牌定制选项"
description: "用 VENDOR、VENDORURL、VENDORLOGO、MAINTAINER 等选项设置系统标识、登录提示和 .deb 软件包元数据。"
---

# 品牌定制 { #branding }

可以改写镜像的系统名称、URL、标志、登录提示颜色和软件包维护者信息，从而发布使用自有标识的镜像。一般在同一个[构建配置文件](/build-framework/getting-started/#cli)中设置这些选项。

这些选项会填充 `/etc/os-release`、`/etc/issue`、`/etc/issue.net`、`/etc/armbian-release`、`/etc/armbian-image-release`、登录提示（MOTD）以及生成的 `.deb` 软件包的 `Maintainer` 字段。

!!! info "默认值用于标记非官方构建"
    未设置这些选项时，框架采用下方列出的占位默认值。此时镜像标识为 `Armbian-unofficial`。如需定制品牌，请一并设置这些选项，参见文末[示例](#a-full-rebrand)。

#### VENDOR

`string` · 默认：`Armbian-unofficial`

厂商或操作系统名称，写入 `/etc/os-release` 的 `PRETTY_NAME`（格式为 `<VENDOR> <version> <release>`），以及 `/etc/issue`、`/etc/issue.net` 和 `/etc/armbian-release`。未设置时使用 `Armbian-unofficial`。

#### VENDORPRETTYNAME

`string` · 可选

供用户阅读的厂商名称，写入 `/etc/armbian-image-release` 的 `VENDORPRETTYNAME=`。留空时使用镜像中的 `VENDOR`。

#### VENDORCOLOR

`string`（ANSI 256 色或 `R;G;B`）· 默认：`247;16;0`

登录提示中厂商标志的颜色，写入 `/etc/armbian-release`。

#### VENDORURL

`string`（URL）· 默认：`https://duckduckgo.com/`

操作系统主页，对应 os-release 中的 `HOME_URL`。

#### VENDORDOCS

`string`（URL）· 默认：`https://docs.armbian.com/`

文档地址，写入 `/etc/armbian-release`。

#### VENDORSUPPORT

`string`（URL）· 默认：`https://community.armbian.com/`

支持服务地址，对应 os-release 中的 `SUPPORT_URL`。

#### VENDORPRIVACY

`string`（URL）· 默认：`https://duckduckgo.com/`

隐私政策地址，对应 os-release 中的 `PRIVACY_POLICY_URL`。

#### VENDORBUGS

`string`（URL）· 默认：`https://armbian.atlassian.net/`

缺陷报告地址，对应 os-release 中的 `BUG_REPORT_URL`。

#### VENDORLOGO

`string` · 默认：`armbian-logo`

写入 os-release 的 `LOGO=` 的 Freedesktop 图标名称。桌面的「关于」窗口和 `fastfetch` 等工具会从图标主题查找它。框架仅提供 `armbian-logo` 的资源（例如 `/usr/share/pixmaps/armbian-logo.svg`）。使用 `acme-logo` 等自定义名称时，须另行安装同名图标。要更换启动时显示的标志，请参见下方的 [Plymouth 启动画面](#boot-splash-plymouth)。

#### MAINTAINER

`string` · 默认：`John Doe`

软件包维护者姓名，写入生成的 `.deb` 软件包的 `Maintainer:` 字段（`DEBIAN/control` 以及软件包更新日志末尾），并记录在 `/etc/armbian-release`。此项不负责为软件包签名。

#### MAINTAINERMAIL

`string` · 默认：`john.doe@somewhere.on.planet`

维护者电子邮件地址，与 `MAINTAINER` 一同写入 `.deb` 的 `Maintainer:` 字段。

#### PLYMOUTH

`string` · 默认：`yes`

构建并安装图形化的 Plymouth 启动画面（`armbian-plymouth-theme` 软件包）。设为 `no` 时只保留文本启动输出，并可缩小镜像。对于无桌面支持的开发板（`DESKTOP_SUPPORT=no`），会强制设为 `no`。标志定制见 [Plymouth 启动画面](#boot-splash-plymouth)。

## 完整品牌定制示例 { #a-full-rebrand }

可以在构建配置中一并设置这组选项。以下为 Armbian 官方镜像使用的值：

```bash
declare -g VENDOR="Armbian"
declare -g VENDORCOLOR="247;16;0"
declare -g VENDORURL="https://www.armbian.com"
declare -g VENDORDOCS="https://docs.armbian.com"
declare -g VENDORSUPPORT="https://forum.armbian.com"
declare -g VENDORPRIVACY="https://www.armbian.com"
declare -g VENDORBUGS="https://www.armbian.com/bugs"
declare -g VENDORLOGO="armbian-logo"
declare -g MAINTAINER="Armbian Linux"
declare -g MAINTAINERMAIL="info@armbian.com"
```

!!! note "官方构建"
    设置 `VENDOR=Armbian` 时，框架会重置社区维护或不受支持的构建组合中的若干品牌字段。官方镜像使用完整的 Armbian 标识。

## Plymouth 启动画面 { #boot-splash-plymouth }

图形启动标志是 `armbian-plymouth-theme` 软件包中的单独资源。上面的 `VENDORLOGO` 不控制这个标志。

如需使用自定义启动标志，请更换构建框架中的源图片：

- **文件：**`packages/plymouth-theme-armbian/armbian-logo.png`
- **尺寸：**透明背景的正方形 PNG，构建时会缩放到 **256×256**。可以提供 256×256 或更大的正方形图片。启动画面的背景为黑色。

构建会将图片安装为 `/usr/share/plymouth/themes/armbian/bgrt-fallback.png`。当固件没有提供 BGRT 启动标志时，会使用该后备图片。单板计算机通常采用这一后备路径。

同一目录还有 `watermark.png`（333×50，居中显示的文字标志）和 `spinner.gif`（缩放成 52×52 的加载动画）。

!!! tip "保留构建框架源码"
    也可以从 `userpatches/customize-image.sh` 覆盖目标根文件系统中的 `/usr/share/plymouth/themes/armbian/bgrt-fallback.png`（256×256）。Plymouth 早期启动时使用的副本位于 initramfs，而构建会在 `customize-image.sh` 运行后重新生成 initramfs。
