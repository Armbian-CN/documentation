---
seo_title: "Armbian 内核与 U-Boot 构建选项"
description: "配置内核源码、编译器、设备树、BTF、stubble UKI、TF-A 和 U-Boot。"
---

# 内核与引导加载程序 { #kernel }

这些选项控制如何下载、配置和构建内核与引导加载程序，涵盖内核源码、编译器、BTF、stubble UKI、TF-A 和 U-Boot。

#### KERNEL_GIT

`string`

- `shallow`
- `full`
- 不设置（默认）：由框架决定。

选择需要从头构建 Linux 内核时获取 Git 源码树的方式。为减少上游 Git 服务器的负载，Armbian 将每天导出的 Git 树缓存在 ghcr.io，只需要用 `git fetch` 获取较少的增量。

- `shallow`：只获取单个 `stable` 分支的浅层历史。下载量和磁盘占用较小，适合资源有限且只构建一个内核的设备。
- `full`：获取完整的源码树，包括 Torvalds 的 `master` 和所有受支持的 `stable` 分支。初次下载和磁盘开销较大，适合在同一台 CI 服务器或工作站上反复构建多个内核。

#### KERNEL_COMPILER

`string`

指定内核编译器。通常由板型配置设置，可指定 `clang` 来使用 LLVM 编译内核。

示例：

```sh
./compile.sh KERNEL_COMPILER=clang
```

#### KERNEL_MENUCONFIG

`string` · 默认：`menuconfig`

打开交互式内核配置工具时使用的 `make` 目标。默认的 `menuconfig` 采用 ncurses 菜单，也可改用 `nconfig`、`xconfig` 或 `gconfig` 等界面。只有构建暂停以配置内核时才生效，参见 `KERNEL_CONFIGURE`。

#### KERNEL_KEEP_CONFIG

`yes` | `no`

- `yes`：使用同一内核分支、设备系列和版本的上次编译配置。
- `no`：使用默认配置或用户提供的配置。

复用上一次为同一分支、系列和版本构建时导出到 `config/` 输出目录的 `.config`，避免从默认或自定义 defconfig 重新配置。进行内核选项迭代时可启用，以保留 `menuconfig` 的改动；如需从版本控制下的配置可复现地构建，则保持关闭。

#### KERNEL_BUILD_DTBS

`string` · 默认：`yes`

用 `make dtbs` 构建设备树二进制文件，并与内核镜像一起打包，让开发板取得对应的硬件描述。多数 ARM 和 RISC-V 开发板依赖设备树，因此默认开启。amd64 等不使用设备树的架构会在配置中设为 `no`，通常无需手动更改。

#### KERNEL_INSTALL_TYPE

`string` · 默认：`install`

指定安装内核镜像的 `make` 目标。多数架构使用 `install`，armhf 的压缩 `zImage` 使用 `zinstall`，部分系列（如 Amlogic Meson）的 U-Boot 镜像使用 `uinstall`。板型和架构配置会设置所需的值，通常只在移植使用不同镜像格式的平台时覆盖。

#### KERNEL_EXTRA_CFLAGS

`string` · 默认：空

将额外选项追加到内核的 `KCFLAGS`，在编译所有内核对象时交给编译器。例如新工具链把旧代码的一项警告视为错误时，可用 `-Wno-error=enum-int-mismatch` 针对性地降为警告。正常构建请留空，部分系列已为特定内核自动设置此项。

#### DISABLE_KERNEL_PATCHES

`yes` | `no`（默认）

将内核补丁目录配置置空，使构建不应用 Armbian 内核补丁，尽量接近原生上游源码。树外无线驱动依赖打过补丁的源码，因此同时强制设为 `EXTRAWIFI=no`。常规镜像需要补丁提供修复和板型支持，仅在排查问题是否来自 Armbian 补丁时启用。

#### KERNEL_CVE_PATCHES

`yes` | `no`（默认）

先在干净的稳定版源码上应用 [armbian/cve](https://github.com/armbian/cve) 中尚未进入该稳定内核的安全修复。

- 只适用于 `KERNEL_CVE_SERIES` 指定的稳定内核系列。不适用于由板型系列设置 `KERNELSOURCE` 的厂商内核。
- 内核提交必须是该修复系列的基准提交。armbian/cve 会在基准提交上验证补丁可应用且能通过构建。如果使用其他提交，构建会告警并跳过这些修复。
- 内核版本会增加带 armbian/cve 短提交前缀的 `CVE` 字段，例如 `CVE890d`。armbian/cve 有新提交时，该字段通常会改变并触发重新构建内核。
- 构建日志按 `CVE-ID : subject` 的格式列出修复。
- 设置 `OFFLINE_WORK=yes` 时跳过这些修复。

未启用 `KERNEL_CVE_PATCHES=yes` 时，内核及其版本保持原样。

示例：

```sh
./compile.sh kernel BOARD=rockpro64 BRANCH=current KERNEL_CVE_PATCHES=yes
```

#### KERNEL_CVE_SERIES

`string` · 默认：`6.18 7.3`

指定设置了 `KERNEL_CVE_PATCHES=yes` 时可以应用修复的内核系列。对于其他系列，构建会告警并保留原内核。

#### KERNEL_CVE_REPO / KERNEL_CVE_BRANCH

`string` · 默认：`https://github.com/armbian/cve` / `main`

提供 CVE 修复系列的 Git 仓库及分支。通常只在测试 armbian/cve 的派生仓库时更改。

#### KERNEL_BTF

`string`

- `yes`
- `no`

控制是否为内核构建 BTF（BPF 类型格式）调试信息，现代 eBPF 工具会用到它。BTF 生成和链接阶段需要较多内存，框架默认按主机可用内存判断，内存不足时会报错而非长时间使用交换空间。设为 `no` 可生成不含 BTF 的内核；设为 `yes` 可在内存不足时强制启用，但可能大量使用交换空间。板型系列也可以设为 `no`。详情见 <https://docs.kernel.org/bpf/btf.html>。

#### KERNEL_DO_STUBBLE

`string`

- `yes`
- `no`（默认）

构建并打包 [stubble](https://github.com/ubuntu/stubble)，即 Canonical 在 `systemd-stub` 基础上开发的 EFI 启动组件，可在启动时根据硬件 ID 数据库选择设备树。启用后，框架会为目标架构（`amd64`、`arm64` 或 `riscv64`）交叉编译 `stubble.efi`，并在打包内核时用 `ukify` 组装统一内核镜像（UKI）`.efi`。其中包含内核、stubble 启动组件、匹配的设备树（`finddtbs.py` 使用硬件 ID 数据库和 `--devicetree-auto` 选择），以及用于 Secure Boot 撤销的 SBAT 段。

结果是一个可通过 EFI 启动的已签名 UKI，它会自动选择本机所需的设备树，适用于使用设备树的通用 UEFI 镜像。`uefidt` 系列（板型 `uefi-arm64-dt`）默认启用，其他系列按需设置；通过 U-Boot 启动的板型不使用这一功能。构建主机上的 systemd `ukify` 必须支持 `--devicetree-auto`。

#### STUBBLE_GIT_URL

`string` · 默认：`https://github.com/ubuntu/stubble.git`

指定获取 stubble 源码的 Git 仓库，只在 `KERNEL_DO_STUBBLE=yes` 时生效。默认使用 Canonical 上游仓库，可指向派生项目或本地镜像，以适应受限网络或固定打过补丁的版本。

#### STUBBLE_GIT_BRANCH

`string` · 默认：`branch:main`

指定从 `STUBBLE_GIT_URL` 检出的 Git 引用，使用 `type:name` 形式（`branch:`、`tag:` 或 `commit:`）。默认 `branch:main` 跟踪 stubble 上游主分支。可使用指定的标签或提交以便复现构建，也可跟踪派生仓库的其他分支。

#### ATF_LOG_LEVEL

`integer` · 默认：`40`

设置传给 Arm Trusted Firmware（TF-A）的 `LOG_LEVEL`，控制安全固件在启动早期输出的信息量。数值越高信息越多，默认 `40` 为信息级别，`20` 等较低值只输出错误或警告。部分板型系列会减少常规启动输出，排查 TF-A 或安全世界启动问题时可调高。

#### ATF_SKIP_LDFLAGS

`string` · 默认：`no`

Armbian 通常给 TF-A 构建添加 `--no-warn-rwx-segment` 链接器选项，避免新版 binutils 输出可写且可执行段的相关警告。如果该 TF-A 源码的链接过程不接受或不能正确处理此选项，可设为 `yes` 以不传入它。通常仅按板型调整。

#### ATF_SKIP_LDFLAGS_WL

`string` · 默认：`no`

控制向 TF-A 构建传递 `--no-warn-rwx-segment` 的方式。默认用 GCC 的 `-Wl,` 前缀转发给链接器。当 `TF_LDFLAGS` 直接传给 `ld` 而不经过 GCC 时，应设为 `yes` 以避免使用该前缀。如果设了 `ATF_SKIP_LDFLAGS=yes`，此选项会被忽略。

#### UBOOT_LOGLEVEL

`integer`

- `0` 至 `9`：U-Boot 日志详细程度。
- `6`：默认。

通过构建时的 `CONFIG_LOG_MAX_LEVEL` 和 `CONFIG_LOG_DEFAULT_LEVEL` 设置 U-Boot 控制台输出。范围是 `0`（静默）至 `9`（最详细），默认 `6` 为信息级别。一些板型使用 `1` 以减少启动输出。排查启动失败时，可以调高它。

#### FORCE_UBOOT_UPDATE

`string` · 默认：`no`

升级运行中系统的 BSP 时，安装后脚本会将 U-Boot 重新写入启动设备。默认关闭，因为写入错误或中断可能导致无法启动。部分板型的引导加载程序位于焊接的 SPI 或 eMMC，需要与根文件系统同步，因此在板型配置中设为 `yes`。请在核对板型要求并确认恢复方式之后再手动启用。

#### UBOOT_HASH_EXTRA

`string` · 默认：空

加入 U-Boot 产物缓存哈希的额外文字。修改此值会使缓存失效，触发重新构建和打包。某些板型会从外部引入 DDR 初始化、TEE 或厂商固件二进制文件，其内容不在普通缓存键的输入中，可通过此项纳入版本标记或校验和。一般请留空。

#### SRC_EXTLINUX

`string` · 默认：`no`

改用标准的 `extlinux/extlinux.conf` 启动。设为 `yes` 时，框架生成供 U-Boot distro-boot 读取的 extlinux 配置，跳过 Armbian 传统启动脚本及 `armbianEnv.txt` 启动流程。两套启动机制互斥，请按照板型的 U-Boot 要求选择。
