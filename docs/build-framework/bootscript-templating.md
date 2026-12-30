---
seo_title: "Armbian 启动脚本模板"
description: "了解 .template 文件如何通过 envsubst 生成 Armbian 启动脚本，以及板型配置中必须设置的 BOOTSCRIPT_TEMPLATE__ 变量。"
---

# 启动脚本模板 { #bootscript-templating }

启动脚本是 U-Boot 用于加载内核、设备树和初始内存盘，并启动内核的短脚本。许多开发板只需要调整加载地址、串口控制台或厂商等少量参数，即可共用同一个模板。

## 工作原理 { #how-it-works }

模板是文件名以 `.template` 结尾的启动脚本，例如 `boot-generic.cmd.template`。板型专用值用变量占位符表示。变量名均以 `BOOTSCRIPT_TEMPLATE__` 开头，例如 `$BOOTSCRIPT_TEMPLATE__LOAD_ADDR`。

构建过程中，[ `envsubst` ](https://www.gnu.org/software/gettext/manual/html_node/envsubst-Invocation.html) 会用构建环境中的对应值替换占位符。生成的普通启动脚本（如 `boot.cmd`）会写入启动分区和板级支持包。若仍有未替换的占位符，构建会报错停止。检查只能发现未被替换的占位符；若变量被设置为空（如 `BOOTSCRIPT_TEMPLATE__ALIGN_TO=''`），占位符会被替换为空字符串，检查仍会通过，但地址计算将缺少对齐值。因此必须为下文五个板型参数提供非空值。

有两种配置会影响镜像最终使用的启动脚本。设置 `SRC_EXTLINUX=yes` 时，框架生成 `extlinux.conf`，不把启动脚本安装到镜像或板级支持包，`BOOTSCRIPT` 因此不生效。设置 `ROOTFS_TYPE=nfs` 时仍会渲染模板，但会用 NFS 启动脚本覆盖镜像上的 `/boot/boot.cmd`，板级支持包仍可能含有先前生成的脚本。

在板型配置中，用 `BOOTSCRIPT` 选择模板，格式为 `source:destination`：

```bash
BOOTSCRIPT='boot-generic.cmd.template:boot.cmd'
```

冒号前是构建仓库 [`config/bootscripts/`](https://github.com/armbian/build/tree/main/config/bootscripts) 下的模板文件名，冒号后是写入启动分区的文件名。只有以 `.template` 结尾的文件才会渲染，其余脚本保持原样复制。

## 板型配置必须设置的变量 { #variables-a-board-config-must-set }

使用通用模板的开发板须在板型配置中定义以下变量。如果缺少某一项，构建会报错。

| 变量 | 含义 |
| --- | --- |
| `BOOTSCRIPT_TEMPLATE__ALIGN_TO` | 启动脚本计算加载地址时的对齐边界，例如 `0x00001000`（4 KiB）。ARM64 板型通常把内核 `Image` 对齐到 2 MiB（`0x00200000`）边界。 |
| `BOOTSCRIPT_TEMPLATE__BOARD_FAMILY` | 开发板的 CPU 系列，例如 `sun8i`，会作为系列名写入生成的启动脚本。 |
| `BOOTSCRIPT_TEMPLATE__BOARD_VENDOR` | 厂商标识，例如 `allwinner`，用于查找设备树和覆盖层文件。 |
| `BOOTSCRIPT_TEMPLATE__LOAD_ADDR` | 加载脚本和设备树文件时使用的地址，例如 `0x45000000`。具体值取决于架构。 |
| `BOOTSCRIPT_TEMPLATE__ROOTFS_TYPE` | 根文件系统的类型，例如 `ext4` 或 `f2fs`。可使用构建中的 `ROOTFS_TYPE` 作为回退值，例如 `"${ROOTFS_TYPE:-ext4}"`。 |

另外两个变量应该在板型配置中留空，框架会根据控制台设置自动填入：

| 变量 | 含义 |
| --- | --- |
| `BOOTSCRIPT_TEMPLATE__DISPLAY_CONSOLE` | 留空。框架根据 `DISPLAYCON` 和内核命令行填入。 |
| `BOOTSCRIPT_TEMPLATE__SERIAL_CONSOLE` | 留空。框架根据 `SERIALCON` 和内核命令行填入。 |

请用常规变量设置控制台，例如 `SERIALCON="ttyS0:115200,ttyGS0"`。多个设备用逗号分隔。支持的写法见 [Linux 内核串口控制台文档](https://www.kernel.org/doc/html/latest/admin-guide/serial-console.html)。

`BOOTSCRIPT_TEMPLATE__CREATE_DATE` 只能由框架设置，不应写在板型配置中。它记录启动脚本渲染的日期和时间，并写入生成文件的开头。

## 板型配置示例 { #example-board-config }

以下板型配置使用通用启动脚本模板：

```bash
DISPLAYCON=''
SERIALCON="ttyS0:115200,ttyGS0"

BOOTSCRIPT='boot-generic.cmd.template:boot.cmd'
BOOTSCRIPT_TEMPLATE__ALIGN_TO='0x00001000'
BOOTSCRIPT_TEMPLATE__BOARD_FAMILY="${BOARDFAMILY:-sun8i}"
BOOTSCRIPT_TEMPLATE__BOARD_VENDOR='allwinner'
BOOTSCRIPT_TEMPLATE__DISPLAY_CONSOLE='' # leave empty here, use DISPLAYCON instead
BOOTSCRIPT_TEMPLATE__LOAD_ADDR='0x45000000'
BOOTSCRIPT_TEMPLATE__ROOTFS_TYPE="${ROOTFS_TYPE:-ext4}"
BOOTSCRIPT_TEMPLATE__SERIAL_CONSOLE='' # leave empty here, use SERIALCON instead
```

板型会逐步切换到通用脚本，许多板型目前仍使用自己的独立脚本。

## 注意板型系列配置的覆盖 { #watch-out-for-family-overrides }

`config/sources/families/` 或 `config/sources/families/includes/` 中的系列配置可以覆盖板型配置中的 `BOOTSCRIPT`。如果系列文件直接赋值，板型自己的设置会丢失。要为系列提供默认值，同时保留板型选择，请使用回退表达式：

```bash
declare -g BOOTSCRIPT="${BOOTSCRIPT:-boot-sunxi.cmd}:boot.cmd"
```

请检查系列内的每款板型，确认实际选中的脚本符合预期。

## 通用启动脚本的执行流程 { #what-the-generic-bootscript-does }

由 [`boot-generic.cmd.template`](https://github.com/armbian/build/blob/main/config/bootscripts/boot-generic.cmd.template) 生成的通用脚本包含 `sunxi`、`mvebu` 和 `rockchip64` 启动脚本原本各自重复实现的步骤：

1. 定义 U-Boot 环境变量。
2. 从 `armbianEnv.txt` 加载 U-Boot 环境。
3. 根据加载的环境设置生成内核命令行。
4. 处理设备树（DT）。
5. 处理内核镜像。
6. 处理并加载初始内存盘。
7. 启动内核并传入初始内存盘与设备树的位置。

先加载设备树，再加载内核镜像，最后加载初始内存盘。如果 U-Boot 支持 `setexpr`，脚本会计算后两者的加载地址，避免它们在内存中重叠。否则使用 U-Boot 或默认环境提供的固定地址。只有 `load_addr_calc` 为空（默认）时才探测 `setexpr`。若在 `/boot/armbianEnv.txt` 中设置 `load_addr_calc=off`，即使 U-Boot 支持 `setexpr` 也会使用固定地址。

生成的 `boot.cmd` 开头会标注它来自模板。不要直接编辑生成文件；可通过 `/boot/armbianEnv.txt` 修改受支持的启动参数。

## 参考资料 { #references }

- 通用启动脚本模板：
  [`config/bootscripts/boot-generic.cmd.template`](https://github.com/armbian/build/blob/main/config/bootscripts/boot-generic.cmd.template)
- 构建仓库中的详细指南：
  [`config/bootscripts/boot-generic.cmd.template.md`](https://github.com/armbian/build/blob/main/config/bootscripts/boot-generic.cmd.template.md)
- 渲染代码：
  [`render_bootscript_template` in `lib/functions/rootfs/distro-agnostic.sh`](https://github.com/armbian/build/blob/main/lib/functions/rootfs/distro-agnostic.sh)
- 功能合并记录：
  [armbian/build pull request #8935](https://github.com/armbian/build/pull/8935)
- [U-Boot Shell 命令](https://docs.u-boot.org/en/latest/usage/index.html#shell-commands)
- [U-Boot 环境变量](https://docs.u-boot.org/en/latest/usage/environment.html)
- [Linux 设备树的使用方式](https://www.kernel.org/doc/html/latest/devicetree/usage-model.html)
- [Linux 初始内存盘](https://docs.kernel.org/admin-guide/initrd.html)
