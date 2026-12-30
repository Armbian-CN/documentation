---
seo_title: "Armbian：添加开发板或板型系列"
description: "如何在 Armbian 构建框架中添加板型，包括板型配置、支持状态、SoC 系列配置和示例。"
---

# 添加开发板或板型系列 { #adding-a-new-board-or-board-family }

Armbian 使用两种配置文件描述硬件：

- **板型配置**：每个板型一份，位于 [`config/boards/`](https://github.com/armbian/build/tree/main/config/boards)，定义板型名称，并选择所属系列、U-Boot 配置和设备树。
- **板型系列配置**：每个 SoC 系列一份，位于 [`config/sources/families/`](https://github.com/armbian/build/tree/main/config/sources/families)，保存系列内各板型共用的内核源码、U-Boot 分支、CPU 限制和专用调优设置。

板型配置通过 `BOARDFAMILY` 选定所属系列，框架在构建时合并两者。如果 SoC 系列已受支持，通常只需**新增板型配置**。引入尚未支持的 SoC 时，还需要**新增系列配置**。

## 板型配置 { #board-config }

创建 `config/boards/<board>.<status>`。去掉扩展名后就是构建命令的 `BOARD` 参数。例如 `config/boards/bananapim5.conf` 对应 `./compile.sh build BOARD=bananapim5`。

### 支持状态后缀 { #status-suffix }

扩展名表示板型的支持状态，用于选择板型时筛选，也会在登录提示中显示：

| 扩展名 | 含义 |
|---|---|
| `.conf` | 标准支持，有活跃维护者负责发布稳定镜像 |
| `.csc` | 社区支持，通常由社区适配或没有活跃维护者 |
| `.tvb` | 电视盒子，由社区维护，支持级别与 `.csc` 相同 |
| `.wip` | 开发中，有维护者承诺负责，但镜像尚不稳定 |
| `.eos` | 服务结束，不再维护 |

尚无维护者承诺的新板型通常以 `.csc` 开始，正在适配的板型可能使用 `.wip`。各级别要求见[开发板支持规则](/contribute/board-support-rules/)。

### 关键字段 { #key-fields }

最小板型配置应包含板型标识、系列以及引导加载程序和内核所用设置：

```bash
# Amlogic S905X3 quad core 2-4GB RAM SoC eMMC GBE USB3 SPI
BOARD_NAME="Banana Pi M5"          # "COMPANY PRODUCT VERSION"; used for hostname/welcome text
BOARD_VENDOR="sinovoip"
BOARDFAMILY="meson-sm1"            # the family file in config/sources/families/
BOARD_MAINTAINER="igorpecovnik"    # space-separated GitHub logins (empty for unmaintained)
INTRODUCED="2021"                  # year the board reached the market
BOOTCONFIG="bananapi-m5_defconfig" # U-Boot defconfig name (see the u-boot configs/ tree)
BOOT_FDT_FILE="amlogic/meson-sm1-bananapi-m5.dtb"  # device tree, relative to the dtb dir
KERNEL_TARGET="current,edge"       # which kernel branches to build (legacy/current/edge)
KERNEL_TEST_TARGET="current"       # subset built by CI / release automation
SERIALCON="ttyAML0"                # serial console device (optionally :baud)
```

常用的额外设置包括 `DESKTOP_SUPPORT`、`BOOT_LOGO`、`MODULES_BLACKLIST`、`DEFAULT_OVERLAYS`、`OVERLAY_PREFIX`、`IMAGE_PARTITION_TABLE`、`BOOTFS_TYPE`、`CPUMIN`、`CPUMAX` 和 `PACKAGE_LIST_BOARD`。还可以定义板型专用的**钩子函数**。例如，Banana Pi M5 的配置通过 `fetch_sources_tools__…` 和 `post_uboot_custom_postprocess__…` 钩子获取 Amlogic FIP 二进制文件，并对 U-Boot 进行后处理。

!!! tip "完整字段参考"
    每项板型配置均在[开发板配置](board-configuration.md)中说明。不清楚某个字段时，可在框架源码中搜索：
    ```bash
    grep -r -A5 -B5 "BOOT_FDT_FILE" lib/ config/
    ```

## 板型系列配置 { #board-family-config }

如果是全新的 SoC 系列，添加 `config/sources/families/<family>.conf`，其中 `<family>` 是板型配置中的 `BOARDFAMILY`。系列配置保存以下共享内容：

- **内核源码和分支**：按 `BRANCH` 设置 `KERNELSOURCE`、`KERNELBRANCH`、`KERNEL_MAJOR_MINOR`、`KERNELPATCHDIR` 和 `LINUXCONFIG`。
- **U-Boot 源码分支和补丁目录**：`BOOTBRANCH`、`BOOTPATCHDIR`，板型可用 `BOOTBRANCH_BOARD` 或 `BOOTPATCHDIR` 覆盖。
- **架构和平台**：`ARCH`，通常还通过 `source "${BASH_SOURCE%/*}/include/<soc>_common.inc"` 加载共享配置。
- **CPU 限制和调频策略**：`CPUMIN`、`CPUMAX` 和 `GOVERNOR`。
- **钩子函数**：例如 `family_tweaks()`、`uboot_custom_postprocess()` 和 `write_uboot_platform()`。

`BOARDFAMILY` 到构建时所用系列的映射见 [`config/sources/README.md`](https://github.com/armbian/build/blob/main/config/sources/README.md)。

## 内核和 U-Boot 补丁 { #kernel-and-u-boot-patches }

板型和系列专用的补丁放在 [`patch/kernel/`](https://github.com/armbian/build/tree/main/patch/kernel) 和 [`patch/u-boot/`](https://github.com/armbian/build/tree/main/patch/u-boot) 下，由 `KERNELPATCHDIR` 或 `BOOTPATCHDIR` 指定子目录。内核配置位于 `config/kernel/linux-<family>-<branch>.config`，可用 `./compile.sh rewrite-kernel-config` 重新生成。

## 提交前测试 { #test-before-you-submit }

为声明的每个内核目标构建并验证能否启动：

```bash
./compile.sh build BOARD=<board> BRANCH=current
```

将镜像写入介质，确认可通过串口或网络进入登录界面，并检查板型应支持的外设。尚不能生成稳定镜像的适配工作应使用 `.wip` 状态。

## 提交配置 { #submit }

向 [armbian/build](https://github.com/armbian/build) 提交包含新配置及必要补丁的拉取请求。如果打算维护该板型，将 `BOARD_MAINTAINER` 设为自己的 GitHub 用户名，并选择与维护承诺相符的[支持状态后缀](#status-suffix)。各级别的义务见[开发板支持规则](/contribute/board-support-rules/)。

## 参考资料 { #further-reading }

已提交的板型和系列适配拉取请求可以作为修改文件范围的参考：

- [新增 Nexell S5P6818 SoC 系列（NanoPC-T3+、NanoPi M3、NanoPi Fire3）](https://github.com/armbian/build/pull/10674)：包含三份板型配置、一份系列配置、启动环境和脚本、内核配置、U-Boot 支持及完整的主线适配补丁系列。
- [https://github.com/armbian/build/pull/3176/files](https://github.com/armbian/build/pull/3176/files)
- [https://github.com/armbian/build/pull/3138/files](https://github.com/armbian/build/pull/3138/files)
- [https://github.com/armbian/build/pull/7902/files](https://github.com/armbian/build/pull/7902/files)
- [https://github.com/armbian/build/pull/8208/files](https://github.com/armbian/build/pull/8208/files)
