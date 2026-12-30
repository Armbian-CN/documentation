---
seo_title: "Armbian userpatches：自定义补丁和配置"
description: "使用 userpatches 添加内核、U-Boot 和 TF-A 补丁，设置自定义配置、扩展、首次启动预设和镜像脚本。"
---

# 用户配置 { #user-configurations }

构建的自定义文件放在 `userpatches/` 中。更新框架时无需改动这些文件，执行 `git pull` 后也可继续使用。该目录在首次运行时创建，可以通过 [`USERPATCHES_PATH`](/build-framework/switches/host-docker/#userpatches_path) 更改其位置。

## 配置文件 { #configuration-files }

运行 `./compile.sh <name>` 时，框架会载入名为 `userpatches/config-<name>.conf` 的 Bash 脚本，后缀也可用 `.conf.sh`。每行写一个 `PARAM=value`，适用于所有[构建选项](/build-framework/switches/)，并可通过简短命令复用。

```bash
# userpatches/config-myboard.conf
BOARD="bananapim5"
BRANCH="current"
RELEASE="trixie"
BUILD_MINIMAL="no"
BUILD_DESKTOP="no"
```

```bash
./compile.sh myboard        # sources userpatches/config-myboard.conf
```

命令行参数优先于配置文件。配置脚本还可以使用条件判断、定义[钩子函数](/build-framework/extensions/hooks/)，以及载入其他配置文件。

## 用户补丁 { #patches }

构建先读取框架的 `patch/` 目录，再合并 `userpatches/` 下对应目录的补丁。这样可以添加、覆盖或禁用补丁，同时保留框架原有文件：

| 组件 | 框架补丁目录 | 用户补丁目录 |
|---|---|---|
| 内核 | `patch/kernel/<KERNELPATCHDIR>/` | `userpatches/kernel/<KERNELPATCHDIR>/` |
| U-Boot | `patch/u-boot/<BOOTPATCHDIR>/` | `userpatches/u-boot/<BOOTPATCHDIR>/` |
| ATF (TF-A) | `patch/atf/<ATFPATCHDIR>/` | `userpatches/atf/<ATFPATCHDIR>/` |

构建日志会输出它实际读取的补丁目录：

```text
[🌱] Started patching process for [ kernel rockchip64 current ]
[🌱] Looking for user patches in [ userpatches/kernel/archive/rockchip64-6.12 ]
```

补丁文件都必须以 `.patch` 结尾。如果 `userpatches/` 中存在同名文件，它会覆盖框架中的补丁。要替换某个 Armbian 补丁，可将它复制到对应目录后修改；要禁用该补丁，可在那里创建同名空文件。

!!! tip "创建和更新补丁"
    可以使用交互式[补丁命令](/build-framework/commands/advanced/)，例如 `kernel-patch`、`uboot-patch`、`atf-patch` 和 `crust-patch`。这些命令会暂停构建，供你修改源码，之后根据差异生成补丁。用 `rewrite-kernel-patches` 或 `rewrite-uboot-patches` 可根据新源码重新生成现有补丁。

## 自定义内核配置 { #custom-kernel-configuration }

要自定义内核 `.config`，请使用开发板所需的文件名，把配置放入 `userpatches/` 或 `userpatches/config/kernel/`。构建日志会显示预期文件名：

```text
[🌱] Using kernel config provided by user [ userpatches/linux-rockchip64-current.config ]
```

按上面的示例，需要提供 `userpatches/linux-rockchip64-current.config`。也可使用 [`kernel-config`](/build-framework/commands/basic/) 交互式编辑内核配置。

## 覆盖板型系列的源码配置 { #family-source-overrides }

如果存在 `userpatches/config/sources/families/<LINUXFAMILY>.conf`，框架会在自身的板型系列配置之外加载该文件。这样可覆盖整个 SoC 系列的内核或 U-Boot 源码、分支及系列专用设置。构建日志会显示实际加载的文件：

```text
[🌱] Sourcing family configuration userpatches/config/sources/families/sunxi64.conf
```

## 扩展 { #extensions }

将自定义[构建扩展](/build-framework/extensions/)放在 `userpatches/extensions/`。框架先查找该目录，再查找自身的 `extensions/`，因此自定义的同名扩展优先。每次构建可通过 [`ENABLE_EXTENSIONS`](/build-framework/switches/image-contents/#enable_extensions) 选择启用的扩展。

## 首次启动预设 { #first-boot-presets }

全新镜像包含 `/root/.not_logged_in_yet` 标记文件，它会触发首次启动的交互式设置，包括 root 密码、账户、区域设置和网络。可用 `userpatches/firstboot.conf` 预先填写这些值，以便首次启动无人值守。可用设置见[首次启动自动配置](/user-guide/autoconfig/)。

## 镜像定制脚本 { #image-customization-script }

镜像完成前，框架会在目标根文件系统的 chroot 中运行 `userpatches/customize-image.sh`，该文件首次运行时由模板生成。借此可安装额外软件包、添加文件或调整配置。把要添加的文件放到 `userpatches/overlay/`，脚本可通过 `/tmp/overlay` 访问。

即使构建主机与目标架构不同，chroot 也会通过 `qemu-user-static` 执行目标架构的代码。如果架构相同，则可以原生执行，参见 [`PREFER_NATIVE_ARMHF`](/build-framework/switches/performance/#prefer_native_armhf)。你安装的软件包和执行的命令作用于目标单板计算机的架构。

## 分区与根文件系统扩容 { #partitioning-and-rootfs-resize }

默认会在构建时将根文件系统分区缩到最小，首次启动时扩展到介质可用空间。对于不超过 4 GB 的卡，会保留约 5% 的未分区空间，便于闪存控制器做磨损均衡。可用 [`FIXED_IMAGE_SIZE`](/build-framework/switches/filesystem/#fixed_image_size) 固定镜像大小，单位为 MiB。

可以通过 `customize-image.sh` 创建以下标记以控制首次启动扩容：

- `touch /root/.no_rootfs_resize`：完全跳过自动扩容。
- 向 `/root/.rootfs_resize` 写入目标值。`50%` 表示最多使用介质的一半，镜像原本更大时不会缩小；也可以用 `3887103s` 等绝对扇区数指定分区终点。不带 `%` 或 `s` 的值会被忽略。
