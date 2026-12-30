---
seo_title: "Armbian 开发板配置变量"
description: "查阅 Armbian 板型配置文件中的 BOARD_NAME、BOARD_VENDOR、BOARDFAMILY、BOOTCONFIG、KERNEL_TARGET，以及内核模块、分区和控制台等设置。"
---

# 开发板配置 { #board-configuration }

每款 Armbian 开发板由 [`config/boards/<board>.conf`](https://github.com/armbian/build/tree/main/config/boards) 描述。根据[支持状态](#support-status)，也可能使用 `.csc`、`.tvb`、`.wip` 或 `.eos` 扩展名。配置变量包含板型名称、系列、引导加载程序、内核目标，以及构建此板型时需要的其他设置。本页是变量参考。全新适配板型时，请先参阅[添加开发板](/build-framework/adding-a-board/)。

!!! tip

    如果某个变量的作用不明确，可以搜索源码查看上下文：
    `grep -r -A5 -B5 "VARIABLE_HERE" /path/to/armbian/build`

## 板型标识 { #identity }

#### BOARD_NAME

`string` · 必填

供人阅读的板型名称，用于欢迎信息、主机名等位置。惯例是 `COMPANY PRODUCT VERSION`。脚本和兼容性逻辑可能依赖该名称，请与板型配置中的约定保持一致。

- 示例：`OLIMEX Teres A64`

#### BOARD_VENDOR

`string` · 必填

厂商或制造商的小写标识，例如 `radxa`、`xunlong`、`sinovoip` 或 `amlogic`。构建框架据此按制造商对开发板分组。字段为空时无法通过 CI 验证。

- 示例：`radxa`

#### BOARDFAMILY

`string` · 必填

所属开发板系列，用于选择构建时应用的温度限制、LED 行为和默认 CPU 频率等配置。其值必须与 [`config/sources/families/`](https://github.com/armbian/build/blob/main/config/sources/README.md) 中定义的系列对应。

- 示例：`sun50iw1`

#### BOARD_MAINTAINER

GitHub 用户名列表，以空格分隔 · 建议设置

用 GitHub 用户名指定开发板维护人员。没有维护者的板型容易失去维护，因此留空时 CI 会告警。暂无维护者的 `.csc` 开发板会留空。

#### INTRODUCED

年份 · 建议设置

开发板首次上市的年份，用于清单和排序。

- 示例：`2022`

## 引导加载程序和 U-Boot { #bootloader-u-boot }

#### BOOTCONFIG

U-Boot 配置标识

构建使用的 U-Boot defconfig 名称，不带 `_defconfig` 后缀。请在 [U-Boot 源码树](https://github.com/u-boot/u-boot/tree/master/configs)中查找匹配的文件。

- 示例：`teres-i`

#### CRUSTCONFIG

crust 配置标识

构建使用的 [crust](https://github.com/crust-firmware/crust) defconfig 名称。只有当板型使用带 AR100 协处理器的全志 CPU，且 crust 固件支持该 SoC 时，才设置此项。可在 [crust 源码树](https://github.com/crust-firmware/crust/tree/master/configs)中查找对应值。

- 示例：`nanopi_m1_defconfig`

#### BOOT_LOGO

`string` · 默认：`desktop`

控制是否显示 Plymouth 启动画面。需要改变默认行为时才设置。

- `desktop`（默认）：桌面镜像显示启动画面。
- `yes`：标准命令行镜像也显示启动画面。精简镜像默认不包含 Plymouth，除非设为 `PLYMOUTH=yes`。
- `no`：始终不显示启动画面。

#### BOOT_FDT_FILE

`string`

当需要使用与 U-Boot 自动选择结果不同的设备树时，可以强制指定一个。

- `[family]/[file.dtb]`：使用指定的设备树。
- `none`：不使用设备树配置。
- 示例：`rockchip/rk3568-rock-3-a.dtb`

#### OVERLAY_PREFIX

`string`

设备树和覆盖层文件路径的前缀，用于定位 [`DEFAULT_OVERLAYS`](#default_overlays) 中指定的覆盖层。其值会以 `overlay_prefix=` 的形式写入 `armbianEnv.txt`，让系统从正确目录加载覆盖层。

- 示例：`sun8i-h3`

#### DEFAULT_OVERLAYS

DTB 覆盖层列表，以空格分隔

指定默认启用的设备树覆盖层。每个系列都带有基础 DTB，但不同板型可能接出不同的 SoC 功能，例如一块板接出四个 USB 端口，另一块板则没有相同数量。因此需要按板型启用相关的覆盖层，并用 [`OVERLAY_PREFIX`](#overlay_prefix) 定位文件。

- 示例：`usbhost0`、`usbhost2`、`usbhost3`、`cir`、`analog-codec`、`gpio-regulator-1.3v`、`uart1`

#### FORCE_BOOTSCRIPT_UPDATE

`boolean`

- `yes`：每次升级 BSP 软件包时，强制覆盖启动脚本。
- `no`（默认）：保留启动脚本，允许用户自行编辑。

通常，安装后会保留启动脚本（`boot.cmd` 或 `boot.scr`），以免板级支持包更新时覆盖本地修改。只有确实需要启动脚本随软件包更新的板型，才应设为 `yes`。当前约有二十多份板型配置采用此方式。

共用通用启动脚本的开发板使用[启动脚本模板](/build-framework/bootscript-templating/)，无需为每块板维护普通启动脚本。

## 内核 { #kernel }

#### KERNEL_TARGET

内核分支列表，以逗号分隔 · 必填

指定该板型需要构建的内核分支。标准值是 `legacy`、`current` 和 `edge`，许多板型还提供 SoC 厂商内核 `vendor` 或 `vendor-edge` 等变体。列表可使用任意有效的分支名称。未设置 `KERNEL_TARGET` 时构建会失败。

- 示例：`current,edge` 或 `vendor,current,edge`

#### KERNEL_TEST_TARGET

内核分支列表，以逗号分隔 · 建议设置

当需要测试的内核分支和构建目标不同时，用此内部选项指定测试分支。它也用于生成构建清单，并记录在 `/etc/armbian-release` 中。

- 示例：`current,edge`

#### MODULES

内核模块列表，以空格分隔

指定**所有内核分支**都要在启动时加载的内核模块。构建将各模块名写入镜像的 `/etc/modules`，以便开发板在启动早期自动加载。

#### MODULES_CURRENT / MODULES_LEGACY / MODULES_EDGE

内核模块列表，以空格分隔

与 [`MODULES`](#modules) 类似，但只用于变量后缀对应的分支。任意分支均可使用这种形式，例如 `MODULES_VENDOR`。指定分支专用列表后，属于该分支的设置会覆盖通用 `MODULES`。

#### MODULES_BLACKLIST

内核模块列表，以空格分隔

指定**所有内核分支**禁止自动加载的模块。构建将各模块名写入镜像的 `/etc/modprobe.d/blacklist-<board>.conf`。

#### MODULES_BLACKLIST_CURRENT / MODULES_BLACKLIST_LEGACY / MODULES_BLACKLIST_EDGE

内核模块列表，以空格分隔

与 [`MODULES_BLACKLIST`](#modules_blacklist) 类似，但只作用于变量后缀对应的内核分支。分支专用黑名单会替换该分支的通用 `MODULES_BLACKLIST`。

## 分区和文件系统 { #partitions-filesystem }

#### IMAGE_PARTITION_TABLE

`string` · 默认：`msdos`

镜像的分区表类型。

- `msdos`（默认）：DOS/MBR 分区表。
- `gpt`：GPT 分区表。

#### BOOTFS_TYPE

`string` · 默认：`ext4`

启动分区的文件系统。

- `none`：将 `/boot` 保留在根文件系统，不另建启动分区。
- `ext4`（默认）：[第四代扩展文件系统](https://en.wikipedia.org/wiki/Ext4)。
- `ext2`：[第二代扩展文件系统](https://en.wikipedia.org/wiki/Ext2)。
- `fat`: [FAT32](https://en.wikipedia.org/wiki/File_Allocation_Table#FAT32)

#### BOOTSIZE

`integer`（MiB） · 需要独立 `/boot` 时默认：`256`

以 MiB 为单位指定所需的独立 `/boot` 分区大小。板型的引导加载程序需要更大空间时，可以覆盖默认值。如果需要该分区但此项留空或数值过小，分区阶段会回退到 256 MiB。

## 控制台和硬件 { #console-hardware }

#### SERIALCON

终端接口列表，以逗号分隔，可附加 `:bandwidth` · 默认：`ttyS0`

指定启用的串口控制台。系统在每个接口上启动一个 getty，启动脚本和 U-Boot 也使用此设置。在接口名后附加 `:bandwidth` 可以指定非默认速率。未设置时使用 `ttyS0`。

- 示例：`ttyS0:15000000,ttyGS1`

#### DEFAULT_CONSOLE

`string` · 默认：未设置

指定启动信息的默认控制台，构建时以 `console=` 写入 `armbianEnv.txt`，适合无显示器的设备。

- `serial`：将启动信息发送到串口控制台。
- `both`：同时输出到串口和显示设备。
- 未设置（默认）：保持板型系列默认值。

#### DESKTOP_SUPPORT

`boolean`

- `yes`（默认）：该板型有桌面镜像和命令行镜像。
- `no`：只提供命令行镜像。

如果板型没有显示输出，或者桌面环境无法正常使用，可以设为 `no`，效果如下：

- 构建清单会跳过该板型的桌面目标。务必在板型文件中设置，因为清单生成器只读取板型文件。
- 尝试为该板型构建桌面镜像时会报错并停止。
- Plymouth 会被关闭。

`HAS_VIDEO_OUTPUT` 已移除。在板型文件设置此变量会导致构建报错并停止。框架会忽略在板型系列文件中设置的该变量。

#### POWER_MANAGEMENT_FEATURES

`boolean`

- `yes`：启用 systemd 睡眠模式，包括挂起、休眠和混合睡眠。
- `no`（默认）：关闭所有睡眠模式。

控制构建出的镜像是否允许系统睡眠。由于多数单板计算机上的挂起和休眠不稳定，默认关闭。只在已验证睡眠功能正常的硬件上启用。

#### CPUMIN

`integer`（kHz）

CPU 可降至的最低频率。默认值因板型系列而异，例如 sunxi8 系列为 `480000`。只在需要覆盖系列默认值时设置。

#### CPUMAX

`integer`（kHz）

CPU 可提升到的最高频率。默认值因板型系列而异，例如 sunxi8 系列为 `1400000`。只在需要覆盖系列默认值时设置。

#### GOVERNOR

`string`

CPU 调频策略，例如 `ondemand`、`schedutil` 或 `performance`。只要某个 CPU 簇使用 `ondemand`，系统启动时就会应用该策略的调优参数。

#### CPUMIN_POLICY*n*, CPUMAX_POLICY*n*, GOVERNOR_POLICY*n*

`CPUMIN` 和 `CPUMAX` 为 `integer`（kHz），`GOVERNOR` 为 `string`

覆盖 big.LITTLE SoC 上某个 CPU 簇的 `CPUMIN`、`CPUMAX` 和 `GOVERNOR` 设置。编号 `<n>` 代表该簇的第一个 CPU，对应 `/sys/devices/system/cpu/cpufreq/policy<n>`。例如，`GOVERNOR_POLICY4=performance` 为 RK3399 的 Cortex-A72 簇设置调频策略。构建会拒绝非整数频率。

#### CPUBOOST

`string` · 默认：`false`

- `true`：启动时开启 CPU 睿频。
- `off`：启动时关闭 CPU 睿频。
- `false`（默认）：保持内核默认设置。

构建会将全部 CPU 频率参数写入 `/etc/default/cpufrequtils`。`armbian-hardware-optimization` 会在启动时应用这些参数，也可用 `armbian-config` 修改。

## 软件 { #software }

#### SKIP_ARMBIAN_REPO

`boolean` · 默认：`no`

- `yes`：镜像不启用 Armbian APT 仓库（`armbian.sources` 保持 `.disabled` 状态）。
- `no`（默认）：包含 Armbian 软件包仓库。

禁用后，系统只使用基础 Debian 或 Ubuntu 软件包仓库。适合在 Armbian 尚未建立新版仓库时开发新版本，或制作不应安装 Armbian 仓库软件包的镜像。

#### PACKAGE_LIST_BOARD

软件包列表，以空格分隔

在板型系列和发行版默认软件包之外，为这个板型的镜像添加软件包。

#### PACKAGE_LIST_BOARD_REMOVE

软件包列表，以空格分隔

在这个板型的镜像中移除的软件包。

#### DESKTOP_AUTOLOGIN

`boolean` · 默认：`no`

- `yes`：自动登录桌面。
- `no`（默认）：显示桌面登录提示。

## 已弃用的变量 { #deprecated }

#### BOOTCONFIG_LEGACY / BOOTCONFIG_CURRENT / BOOTCONFIG_EDGE

U-Boot 配置标识

按内核分支覆盖 U-Boot defconfig。已弃用，请改用 [`BOOTCONFIG`](#bootconfig)。

#### PACKAGE_LIST_BOARD_DESKTOP / PACKAGE_LIST_BOARD_DESKTOP_REMOVE

软件包列表，以空格分隔

只对桌面镜像添加或移除软件包的列表。已弃用，请改用 [`PACKAGE_LIST_BOARD`](#package_list_board) 或 [`PACKAGE_LIST_BOARD_REMOVE`](#package_list_board_remove)。

## 支持状态 { #support-status }

板型配置文件的扩展名表示其支持状态。登录提示会显示这一状态：

| 扩展名 | 说明 |
|:--|:--|
| `.conf` | 有标准支持的开发板 |
| `.csc` 或 `.tvb` | 社区适配或没有活跃维护者 |
| `.wip` | 开发中 |
| `.eos` | 生命周期结束 |
