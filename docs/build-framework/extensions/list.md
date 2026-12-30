---
seo_title: "Armbian 构建扩展列表和 ENABLE_EXTENSIONS"
description: "按字母顺序查阅 Armbian 官方构建扩展，了解用途及如何用 ENABLE_EXTENSIONS 启用。"
---


# 扩展参考 { #extensions-reference }

本页按字母顺序列出官方构建扩展。源码位于构建仓库的 [`extensions/`](https://github.com/armbian/build/tree/main/extensions) 目录。

启用一个或多个扩展：

```bash
./compile.sh BOARD=... BRANCH=... ENABLE_EXTENSIONS="ext-name,another-ext"
```

!!! info "生成来源"
    条目来自 `armbian/build` 扩展源文件开头的 `# @description`。如要修改上游描述，请修改对应源码中的说明。另有专页的扩展会附链接。


## allwinner-kernel-bump

自动把全志（`sunxi*`）板型的 `edge` 内核提升至最新主线版本。重新启动构建时，读取 `master` 的新 `KERNEL_MAJOR_MINOR`，把 `KERNELPATCHDIR` 指向 `archive/sunxi-<ver>`，从 `xff.cz` 获取 Megous 的 Git bundle，再生成 `patches.megous` 和 `series.conf`。仅适用于 sunxi edge 构建。

## amlogic-fip-blobs

获取 Amlogic SoC 组装引导加载程序所需的 FIP（固件映像包）二进制文件。通过 `fetch_from_repo` 把 `retro98boy/amlogic-fip-blobs` 的固定提交克隆到源码工具缓存。仅为依赖这些专有固件启动的 Amlogic 板型启用。

## apa

在镜像中设置 `APA_IS_ACTIVE`，添加 `github.armbian.com/apa` 软件源并启用 Armbian 软件包归档（APA）。从该源安装 `armbian-common` 和 `armbian-bsp`。若已选择 `DESKTOP_ENVIRONMENT`（XFCE、KDE 或 GNOME），还安装对应的 `armbian-desktop-*` 元软件包。

## applications-ha

构建 Home Assistant Supervised 镜像。启用 `docker-ce`，安装 `os-agent` 和由 Armbian 打补丁的 `homeassistant-supervised` 软件包，在内核命令行添加 AppArmor，并安装 NetworkManager、AppArmor 和 CIFS/NFS 支持。需要非 `MINIMAL` 的 Debian 镜像，成品名追加 `-homeassistant`。

## applications-kali

在 Debian 镜像中预置 Kali 的 `kali-rolling` APT 仓库，并加上 `-kali` 后缀。安装 Kali 的签名公钥并写入软件源列表，将 Kali 软件包的优先级设为 50，只有显式请求时才会安装。登录提示会列出可安装的 `kali-tools-*` 软件包。

## applications-omv

在镜像中预装 NAS 网页管理平台 OpenMediaVault（OMV）。定制仓库后，在 chroot 内执行 `armbian-config --api module_omv install` 并追加 `-omv` 后缀。仅支持 Debian `bookworm` 和 `trixie`，其他发行版会使构建报错。

## arm64-compat-vdso

用 `CONFIG_COMPAT` 和 `CONFIG_COMPAT_VDSO` 构建 arm64 内核，让使用该内核的主机原生运行 armhf 用户空间。armhf 根文件系统及 chroot 步骤因此可省去 `qemu-user-static` 模拟。框架用 `PREFER_NATIVE_ARMHF` 自动检测。GCC 构建需要 32 位 ARM 交叉编译器。

## armbian-config

从 Armbian 的 APT 仓库安装管理工具 `armbian-config`。添加 `http://github.armbian.com/configng` 软件源（stable/main，使用 `APT_SIGNING_KEY_FILE` 对应的签名密钥），在 chroot 中安装该包。软件包由 `armbian/configng` 构建，定期合并到主仓库。

## armbian-live-patch

在 BSP 中安装 Armbian Live Patch 的 systemd 服务及其辅助程序 `/usr/lib/armbian/armbian-live-patch`。服务在启动时和 APT 升级前从 `dl.armbian.com/_patch` 下载脚本，用 Armbian 密钥环验证 GPG 签名后执行，可向部署中的系统分发小型修复。

## bcmdhd

通过 DKMS 安装 Broadcom `bcmdhd` 无线驱动。按 `BCMDHD_TYPE` 从 `armbian/bcmdhd-dkms` 的 GitHub 发布下载最新的 `pcie`、`sdio` 或 `usb` 版 `.deb`，在 chroot 中构建。强制设置 `INSTALL_HEADERS=yes`。未设置类型或没有可用的内核头文件时跳过。

## bcmdhd-spacemit

为 SpacemiT 板型安装 Broadcom `bcmdhd` Wi-Fi 驱动。按 `BCMDHD_SPACEMIT_TYPE` 或 `BCMDHD_SPACEMIT_TAG` 从 Codeberg 的 `sven-ola/bcmdhd-spacemit-dkms` 发布获取 `pcie`、`sdio` 或 `usb` 版 DKMS `.deb`，并在 chroot 中构建。强制设置 `INSTALL_HEADERS=yes`，因此需要可用的内核头文件。

## bluetooth-hciattach

为需要手动串口挂接的板型配置蓝牙。安装 `bluetooth`、`bluez` 和 systemd 服务，由服务按 `BLUETOOTH_HCIATTACH_PARAMS` 与 `BLUETOOTH_HCIATTACH_RKFILL_NUM` 运行 `rfkill unblock` 和 `hciattach`。只部署在 `vendor*` 或 `legacy*` BSP 分支，主线内核通过 serdev 挂接蓝牙。

## brostrend-aic8800-dkms

为 BroStrend USB 适配器安装 AIC8800 的 Wi-Fi 与蓝牙 DKMS 驱动。从 GitHub 上的 `Shadowrom2020/aic8800-dkms` 获取最新发布，在 chroot 中构建内核模块。强制设置 `INSTALL_HEADERS=yes`，因而需要可用的内核头文件包。

## c-plus-plus-compiler

添加 `prepare-host.sh` 默认不再提供的 C++ 编译器。在 `EXTRA_BUILD_DEPS` 中追加原生 `g++` 和 arm64 交叉编译器 `g++-aarch64-linux-gnu`，riscv64 等不适用的主机会跳过后者。有 C++ 构建需求时可启用。

## ccache-remote

启用 `ccache` 及远程 Redis 或 HTTP/WebDAV 后端，在构建主机之间共享编译缓存。可显式设定 `CCACHE_REMOTE_STORAGE`，也可通过 DNS-SD/Avahi、DNS SRV（`CCACHE_REMOTE_DOMAIN`）或旧版 `ccache.local` 自动发现。需要 ccache 4.4 或更新版本，主机上的项目路径必须一致。

参见 [ccache-remote 扩展](/build-framework/extensions/ccache-remote/)。

## cleanup-space-final-image

移除 `netronome`、`mrv`、`mellanox` 等体积较大的少用固件，卸载镜像中的 ext4 分区后运行 `zerofree`，使空闲块更容易压缩，并通过 `du` 记录最大的目录。用 `${LOOP}p?` 查找分区，只覆盖 `p1`–`p9`。引入 `fs-tools::zerofree`，可用于缩小发布镜像。

## cloud-init

使用 NoCloud 数据源安装并配置 `cloud-init`，从 FAT 格式的 `armbi_boot` 分区读取配置。添加 `cloud-init` 和 `cloud-initramfs-dyn-netconf`，强制设置 `BOOTFS_TYPE=fat`，提供默认的主机名与 DHCP 配置，禁用 `armbian-first-run`，并添加 `-ci` 后缀。

## detect-unused-extensions

供开发和测试使用，检测扩展里已定义却未被调用的钩子函数。通过靠后的 `extension_metadata_ready` 钩子扫描 `defined_hook_point_functions` 并告警。内含一个刻意未调用的函数，用于检查检测器本身。

## docker-ce

从 Docker 官方 APT 仓库预装 Docker CE。获取 Docker GPG 公钥，按 Debian 或 Ubuntu 版本设置 `download.docker.com` 软件源，在 chroot 安装 `docker-ce`、`docker-ce-cli`、`containerd.io` 和 `docker-compose-plugin`。

## fake-vcgencmd

安装一个 `vcgencmd` 兼容脚本，让依赖该命令的 Raspberry Pi 软件可在其他开发板上运行。从 `clach04/fake_vcgencmd` v0.0.2 下载脚本及 LICENSE、README，把脚本装为 `/usr/bin/vcgencmd` 并赋予执行权限。`rpi4b` 提供原版程序，因此跳过此扩展。

## fs-btrfs-support

添加 `prepare-host.sh` 不再默认安装的 Btrfs 支持。将 `btrfs-progs` 加入主机依赖及镜像软件包，并依照 `BTRFS_CHECKSUM` 把 `xxhash_generic` 或 `blake2b_generic` 写入 initramfs。在 `main-config.sh` 中设置 `ROOTFS_TYPE=btrfs` 时自动启用。

## fs-cryptroot-support

通过 `cryptsetup luksFormat` 用 LUKS 加密根分区，要求独立启动分区，并在镜像中安装 `cryptsetup-initramfs`。支持口令、自动生成的解锁密钥文件、或通过 `dropbear-initramfs` 使用 SSH 远程解锁（`CRYPTROOT_SSH_UNLOCK`）。设置 `CRYPTROOT_ENABLE=yes` 时自动启用。

## fs-f2fs-support

将 `f2fs-tools` 加入 `EXTRA_BUILD_DEPS`，为构建 F2FS 根文件系统提供主机工具，这些工具已不再由 `prepare-host.sh` 默认安装。设置 `ROOTFS_TYPE=f2fs` 时由 `main-config.sh` 自动启用。

## fs-nilfs2-support

为主机和镜像安装 `nilfs-tools`，将 `nilfs2` 模块追加到 `/etc/initramfs-tools/modules`，以便启动时挂载 NILFS2 根文件系统。设置 `ROOTFS_TYPE=nilfs2` 时由 `main-config.sh` 自动启用。

## fs-xfs-support

将 `xfsprogs` 安装到镜像中，同时将 `fs-tools::xfsprogs` 加入主机依赖，以便创建 XFS 根文件系统。`prepare-host.sh` 不再默认提供该工具，设置 `ROOTFS_TYPE=xfs` 时由 `main-config.sh` 自动启用。

## gateway-dk-ask

为 Mono Gateway DK（LS1046A）集成 NXP ASK 数据面加速。在内核树中构建 CDX、FCI、auto-bridge、sfp-led 和 lp5812 模块，再在 chroot 中构建用户空间工具（`fmlib`、`fmc`、`libfci`、`libcli`、`dpa-app`、`cmm`）及打过补丁的库，最终生成单个 `gateway-dk-ask` `.deb`。

## gen-sample-extension-docs

从实际注册的钩子生成扩展参考，将全部钩子的 Markdown 文档写到 `userpatches/extensions/hooks.auto.docs.md`，并输出带完整注释的 `sample-extension.sh` 模板。适合扩展作者查看可用钩子。

## grub

为支持 UEFI 的 amd64、arm64、loong64 板型配置 GRUB，也可支持 amd64 BIOS 启动。启用 `DISTRO_GENERIC_KERNEL` 时从发行版内核启动。安装 `grub-efi`，生成 `grub.cfg`，并设置 `GRUB_GFXPAYLOAD_LINUX=text` 及 `splash plymouth.ignore-serial-consoles`，让帧缓冲控制台继续使用 `fbcon` 并显示内核启动信息。

## grub-riscv64

为支持 UEFI 的 64 位 RISC-V 板型设置 GRUB，使用 `riscv64-efi` 目标及 GPT/ESP 分区布局。安装 `grub-efi` 和 `efibootmgr`，把 DTB 复制到 ESP。控制台与启动画面的命令行约定同 `grub` 扩展。

## grub-with-dtb

在 `grub` 的基础上为只支持 EFI 的 ARM64 设备（如 ThinkPad X13s 或飞腾 D2000）用设备树而非 ACPI 启动。需要设置 `BOOT_FDT_FILE` 或 `GRUB_FDT_FILE`。安装内核钩子及自定义 GRUB 脚本 `09_linux_with_dtb.sh`，把 DTB 放入启动分区。

## gxlimg

获取并编译 `repk/gxlimg` 的固定提交，为构建主机提供打包 Amlogic 镜像的 `gxlimg`。函数 `gxlimg_repack_fip_with_new_uboot` 从已有 FIP 提取 BL2 和 BL3x，再与新的 `u-boot.bin` 一起为 `gxl`、`g12a`、`g12b` SoC 打包。

## image-output-abl

为 Qualcomm 或 Snapdragon 板型将镜像重新打包成 Android Boot Loader（ABL）格式。添加主机依赖 `mkbootimg`，把根文件系统提取成 `.rootfs.img`。用 `ABL_DTB_LIST` 中的每个 DTB 各生成一个含 gzip 压缩内核的启动镜像，并用 `ABL_DTB_LIST[0]` 生成一个恢复镜像。设置了 `UEFI_GRUB_TARGET` 或 `BOOTFS_TYPE` 时跳过。

## image-output-arduino

为 Arduino UNO Q（Qualcomm QRB2210）生成可用 QDL 写入的 `.tar`。用 `dd` 分离启动分区和根分区，从根文件系统提取 U-Boot 的 `boot.img`，然后加入构建期间从 `armbian/qcombin` 下载的 Qualcomm firehose 刷写二进制文件。

## image-output-iso

将 UEFI 镜像转换为可从 BMC/IPMI 虚拟光驱启动的 Live `.iso`。使用 `xorriso`、`mksquashfs` 和 `grub-mkstandalone`，将内核、`live-boot` initrd、squashfs 根文件系统及独立 GRUB 打包成混合 ISO9660，默认不保留 `.img`。仅用于采用 `grub` 扩展的 `uefi-*` 板型和关闭 Secure Boot 的环境。

## image-output-oowow

借助从 krescue 仓库下载并缓存的 `xze` 工具，将镜像转换为 Khadas OOWOW 恢复格式，嵌入由 `KHADAS_OOWOW_BOARD_ID` 匹配的板型元数据。由于 xze 自行使用 xz 压缩，强制 `COMPRESS_OUTPUTIMAGE` 只进行校验或不做后处理。必须设置板型标识。

## image-output-ovf

用 `qemu-img` 把 `image-output-qcow2` 生成的 qcow2 转换为 VMware VMDK，并扩大磁盘 47G。生成对应的 `.vmx`，打包成 `.vmware.zip` 供 VMware 等虚拟化平台导入。可用 `OVF_VM_CPUS` 和 `OVF_VM_RAM_GB` 设置虚拟机资源，用 `OVF_KEEP_QCOW2` 或 `OVF_KEEP_IMG` 保留中间产物。

## image-output-qcow2

通过 `qemu-img convert` 将原始镜像转换为 QEMU/KVM 使用的 qcow2，并添加主机依赖 `qemu-utils`。可用 `QCOW2_RESIZE_AMOUNT` 扩大磁盘。除非 `QCOW2_KEEP_IMG=yes`，否则删除原 `.img`。设置 `SKIP_QCOW2=yes` 时完全跳过，例如 Azure VHD 扩展会这样设置。

## image-output-sophgo-emmc-installer

为 Sophgo SG200x（Milk-V Duo S）把成品 `.img` 改写成 eMMC 安装卡。提取 `fip-emmc.bin`，将完整镜像包装成 `armbian.emmc` CIMG 数据，生成可启动的 FAT 卡，由 U-Boot 的 `cvi_update` 写入 eMMC。在没有可用运行系统来启动安装时按需使用。

## image-output-utm

依赖 `image-output-qcow2`，用调整容量后的 qcow2 和生成的 `config.plist` 打包为 `.utm.zip`，供 Apple Silicon 或 Intel Mac 在 UTM 中运行 Armbian。用 `UTM_VM_CPUS` 和 `UTM_VM_RAM_GB` 配置虚拟 CPU 和内存。

## image-output-vhd-azure

用 `qemu-img convert -O vpc` 生成 Microsoft Azure 所需的固定格式 VHD。先把原始磁盘大小向上调整到整数 MB 再加 512 字节。它强制设置 `SKIP_QCOW2=yes`，与 `image-output-qcow2` 互斥。除非 `VHD_KEEP_IMG=yes`，否则删除原 `.img`。

## image-output-vhdx

用 `qemu-img` 将 `image-output-qcow2` 生成的磁盘转换成动态 Microsoft Hyper-V VHDX，并扩大 47G。连同创建虚拟机的 PowerShell 脚本打包为 `.hyperv.zip`。可用 `VHDX_KEEP_QCOW2` 或 `VHDX_KEEP_IMG` 保留中间产物。

## initramfs-usb-gadget-ums

initramfs 的 `init-premount` 阶段可让开发板以 USB 大容量存储设备工作。内核命令行包含 `ums=yes` 时，它会通过 USB 暴露所有块设备，并在此处等待而不继续启动。主机可以用兼容的镜像写入工具直接写入 eMMC、SD 或 NVMe，操作前请确认目标设备。

## interactive-shell

完成其他定制后，在构建中的镜像根文件系统里打开交互式 root Shell。退出 Shell 会继续构建。跨架构时通过 qemu-user 运行，必须有可用终端。

## jethub-burn

为 JetHub J80、J100 和 J200 生成 Amlogic USB 写入镜像。拉取 `jethome-iot/jethome-tools`，编译板型的 DTB 分区并提取根文件系统，再让 `aml_image_v2_packer_new` 使用 U-Boot 软件包中的 `u-boot.nosd.bin` 打包。在常规镜像旁生成 `${version}.burn.img`。

## kernel-debug-tiers

为无显示器的开发板加入分级调试信息，使串口诊断功能（Magic SysRq、KGDB、pstore）能够输出符号。`KERNEL_DEBUG_TIER` 取 0–3，默认 1。档位依次加入 printk 与卡死检测、pstore/ramoops 与完整 kallsyms，以及通过串口使用的 KGDB/KDB。需要 `DEBUG_INFO_BTF`，设置 `KERNEL_BTF=no` 会报错。

## kernel-rust

为内核启用 Rust（`CONFIG_RUST`）。在 `${SRC}/cache/tools/rustup/` 安装由 rustup 管理的工具链（`RUST_VERSION`、`bindgen-cli`、`rust-src`），按内容哈希区分缓存，并传入 `RUSTC`、`RUSTFMT`、`BINDGEN` 作为 make 参数。`linux-headers` 中附带预构建的 Rust crate 产物，以便构建树外 Rust DKMS 模块。

参见 [kernel-rust 扩展](/build-framework/extensions/kernel-rust/)。

## kernel-version-toolchain

在内核产物版本中加入编译器名称及主要、次要版本号（例如 `gcc13.3` 或 `clang20.1`）。通过 `KERNEL_COMPILER` 找到编译器二进制文件，用 `-dumpfullversion` 读取版本，并在产物哈希中添加 `_T` 字段。主机工具链更新后，框架可重新构建缓存的内核。

## lowmem

调整内存不足 256 MB 的开发板的用户空间：生成含 `MODULES=dep` 和固定 `RUNSIZE` 的 initramfs 配置，安装 `lowmem-mkswap` 交换文件服务与 `armbian-lowmem` 默认配置，禁用 `armbian-ramlog` 和 zram 交换。用于改善低内存设备上的 APT、locale-gen 和启动过程。

## lsmod

根据采集的 `lsmod` 列表运行 `make localmodconfig`，只编译实际加载的模块，以缩短编译时间。读取 `userpatches/lsmod/${LSMOD}.lsmod`，其中 `LSMOD` 默认使用 `$BOARD`。缺少文件时构建会报错。

## lvm

在根分区上通过 `lvm2` 创建 PV、VG 和 LV，将根文件系统放在 LVM 逻辑卷上，卷容量约为根文件系统所占空间的 130%。许多引导加载程序无法读取 LVM，因此强制启用独立启动分区（`BOOTPART_REQUIRED=yes`）。用 `${LVM_VG_NAME:-armbivg}` 指定卷组名，镜像带 `-lvm` 后缀。

## marvell-tools

下载组装 Marvell Armada A3720/A8040 引导加载程序所需的工具源码。固定提交的组件包括 `A3700-utils`（bschnei 的派生版本，修复新工具链的编译错误）、`mv-ddr-marvell` 和用于 WTMI 安全固件的 CZ.NIC `mox-boot-builder`。`binaries-marvell` 和 `cryptopp` 跟踪可变分支，因此固件的可复现性取决于这些分支。EspressoBin 和 MacchiatoBin 的引导加载程序构建会用到该扩展。

## mtkflash

从 `grinn-global/mtk-flash` 克隆并构建 Rust 工具 `mtk-flash`，在构建完成后通过 `/dev/ttyACMx` 将生成的 `lk.bin`、`fip.img` 和磁盘镜像写入 MediaTek 板型。需要 Rust 工具链和主机直接访问 USB，不能在 Docker 中运行。用 `MTKFLASH_TTYACM_DEVICE` 选择接口。

## net-chrony

在镜像中安装 `chrony`，用于网络对时。它是具备客户端和服务器功能的 NTP 实现，适合需要快速同步、间歇性连接或网络抖动的场景，可替代 `systemd-timesyncd`。

## net-network-manager

通过 Netplan 和 NetworkManager 管理网卡。安装 `network-manager`、`network-manager-openvpn`、`netplan.io` 及所需的桌面、Ubuntu 和 VPN 组件；启用 `systemd-resolved`，停用 `NetworkManager-wait-online`，并部署 Netplan 和 NetworkManager 配置。由 `NETWORKING_STACK=network-manager` 选择。

## net-systemd-networkd

通过 `systemd-networkd` 和 Netplan 管理网络。安装 `netplan.io`，启用 `systemd-networkd` 和 `systemd-resolved`，并安装 Netplan、networkd 配置以及 `systemd-networkd-wait-online`、`apt-daily-upgrade` 的覆盖配置。需设置 `NETWORKING_STACK=systemd-networkd`，Netplan 配置文件权限设为 `600`。

## net-systemd-timesyncd

在镜像中添加 `systemd-timesyncd`，并在 chroot 中启用 `systemd-timesyncd.service` 以进行网络对时。这是 systemd 的轻量 SNTP 客户端，可在不需要完整 NTP 功能时替代 `chrony`。

## nicod-armbian-gaming

把 NicoD 的 `armbian-gaming` 项目启动器装入镜像。脚本 `/usr/local/bin/nicod-armbian-gaming` 在首次运行时克隆或 `git pull` 更新 `NicoD-SBC/armbian-gaming`，随后运行其中的 `armbian-gaming.sh`。镜像名会加上 `-gaming`。

## nomod

运行 `make mod2noconfig` 关闭几乎所有内核模块，仅保留内置功能。生成的内核特意配置为不适合启动，仅用于加快测试内核镜像构建和打包流程。

## nvidia

安装 NVIDIA 专有驱动，在 DKMS 中构建内核模块并禁用 `nouveau`。从 chroot 的 APT 索引中选择版本最高的 `nvidia-dkms-<N>`，也可按 `NVIDIA_DRIVER_VERSION` 或 Debian 的 `nvidia-dkms` 元软件包选择。强制设置 `INSTALL_HEADERS=yes`，并安装 `armbian-nvidia-autodetect`，在没有 GPU 的设备上停用驱动。精简镜像或没有可用内核头文件时跳过。

## odin2-preset-firstrun

为 Odin2 掌机把用户 `odin2`、区域设置、时区、Shell 和有线及无线网络选项预写入 `/root/.not_logged_in_yet`，并克隆 `Squishy123/odin2-scripts`，安装 `install-odin2-scripts` 启动器。**安全提醒：**扩展把 root 和用户的密码都写死为 `1234`。请在构建前更改扩展中的值，或在首次启动时重设两个密码，再将设备接入可被其他主机访问的网络。

## photonicat-pm

为 Ariaboard Photonicat 路由器安装 `photonicat-pm` DKMS 电源管理驱动。从 `HackingGate/photonicat-pm` 获取最新发布的 deb，在 chroot 中构建，并强制设置 `INSTALL_HEADERS=yes`。需要可用的内核头文件；内核版本大于等于 6.20 时跳过。

## preset-firstrun

写入 `/root/.not_logged_in_yet` 来预设首次启动向导，以便无人值守地配置网络、区域设置、时区、Shell 和账户。默认示例启用以太网和 Wi-Fi，并通过 `PRESET_NET_USE_STATIC=1` 选用静态地址。启用前必须修改 SSID 和密钥、静态 IP、掩码、网关、DNS，以及 `RootPassword`、`UserPassword` 等占位值。

## r8125-dkms

用 DKMS 安装 Realtek 官方 `r8125`（v9.016.01）2.5GbE 驱动，并禁用有故障的内核驱动 `r8169`。主机下载 `awesometic/realtek-r8125-dkms`，再在 chroot 内针对目标内核添加、构建和安装模块。强制设置 `INSTALL_HEADERS=yes`。EasePi-A2 的 rk35xx 厂商内核需要此项，因为 `r8169` 存在 RTL8125B 发送问题。

## radxa-aic8800

为 Radxa 板型安装 AIC8800 的 Wi-Fi DKMS 驱动与固件。从 `radxa-pkg/aic8800` 的最新发布下载 `aic8800-<type>-dkms` 和固件 deb，`pcie`、`sdio` 或 `usb` 类型由 `AIC8800_TYPE` 决定。模块在 chroot 中构建。强制设置 `INSTALL_HEADERS=yes`，需可用的内核头文件，内核版本大于等于 7.3 时跳过。

## rkbin-tools

拉取 Rockchip 的 `rkbin`（默认 `armbian/rkbin`），将主机工具 `loaderimage` 和 `trust_merger` 装入 `/usr/local/bin`，只在 Git 提交变更时重装。Rockchip 的 U-Boot/TPL/SPL 镜像打包需要这些工具，可用 `RKBIN_GIT_URL` 和 `RKBIN_GIT_BRANCH` 覆盖来源。

## rkdevflash

构建 Radxa 的 `rkdeveloptool`，通过 USB 把新镜像写入已连接的 Rockchip 设备。启用 `rkbin-tools` 获取 `ROCKUSB_BLOB` 指定的 SPL 加载程序，等待连接，将设备从 Maskrom 切换到 Loader 模式，写入镜像（`wl`）后复位。不能在 Docker 中运行。

## rkusbboot

从 `RadxaNaoki/rkusbboot` 获取并构建 Rockchip 的 `rkusbboot`，添加 `libusb`、`libudev` 等主机依赖，并启用 `rkbin-tools` 获取加载程序。为主线 U-Boot 启用 `CONFIG_ROCKCHIP_MASKROM_IMAGE`，构建后通过 USB 将镜像加载到 Maskrom 模式设备的内存中并启动。不能在 Docker 中运行。

## sophgo-sg200x-aic8800

为 Sophgo SG200x/Milk-V Duo S 适配 SDIO 接口的 AIC8800D80 Wi-Fi 6 和蓝牙 5。将固定版本的 `queenkjuul/aic8800-milkv-duos` 厂商驱动复制到内核树中，使用编译时指定的固件路径构建树内模块，并配置 modprobe 加载顺序和蓝牙挂接服务。

## sunxi-tools

从 `linux-sunxi/sunxi-tools` Git 仓库为主机构建安装 `sunxi-tools`，例如 `sunxi-fexc`，仅在提交哈希变动后重新编译。还会提供全志引导加载程序和 crust 所需的 32 位 armhf（`gcc-arm-linux-gnueabi`）与 OpenRISC（`gcc-or1k-elf`）交叉工具链。只有在 Docker 外构建时才需要添加这些编译器。

## sysrq-serial-trigger

启用串口控制台上的 Magic SysRq，以便无显示器设备卡死时由管理者同步数据、重新挂载为只读并重启。设置 `MAGIC_SYSRQ` 和 `MAGIC_SYSRQ_SERIAL`，指定非空的 `SYSRQ_SERIAL_SEQUENCE`（默认 `sysrq`），将 U-Boot 的 `BOOTDELAY` 改为 5，并写入 `kernel.sysrq=1` 以启用全套命令。

## syterkit-allwinner

将 SyterKit 引导加载程序写入全志成品镜像的指定偏移。按 `SYTERKIT_BOARD_ID` 下载 `YuzukiHD/SyterKit` 最新发布并解压，用 `dd` 将 `extlinux_boot_bin_card.bin` 写入环回设备的 8 KB 偏移处。使用 SyterKit 启动的全志板型会自动启用。

## ti-debpkgs

添加 Texas Instruments 官方 Debian 仓库（`TexasInstruments/ti-debpkgs`），并安装 `TI_PACKAGES` 中的软件包。通过 GitHub API 从仓库的 `dists` 检查 APT 发行版套件，以 `RELEASE` 或 `TI_DEBPKGS_SUITE`、`TI_DEBPKGS_FALLBACK_SUITES` 覆盖值为准，并配置 APT 优先级。没有匹配套件时跳过。

## u-boot-menu

在支持的板型上配置 U-Boot extlinux 启动菜单。安装 Debian 或 Ubuntu 的 `u-boot-menu`，写入 `/etc/default/u-boot`（标签、10 秒超时、FDT 目录和 `${SRC_CMDLINE}` 提供的命令行），再在 chroot 中运行 `u-boot-update` 生成 `extlinux.conf`。支持 `EXTLINUX_SPECIFIC_FDT` 和 `EXTLINUX_UINITRD`。

## uboot-binman-fix-pkg-resources

将 U-Boot 的 `binman` 工具（`tools/binman/control.py`）从 `pkg_resources` 改为 `importlib.resources`，修复 `setuptools >= 82` 移除 `pkg_resources` 后的兼容性。只有发现该文件仍导入 `pkg_resources` 时才修改，适用于 v2024.x 至 v2025.04。

## uboot-btrfs

在 `post_config_uboot_target` 钩子阶段对引导加载程序配置运行 `scripts/config --enable CONFIG_CMD_BTRFS`，让 U-Boot 可以从 Btrfs 格式的 `/boot` 读取内核和启动脚本。

## uboot-fix-pylibfdt-swig

修复旧版 U-Boot 的 `pylibfdt` 无法用 SWIG 4.3 或更新版本（Debian Trixie）构建的问题。新版 SWIG 给 `SWIG_Python_AppendOutput()` 增加了第三个参数。该扩展将两处 pylibfdt 路径下 `libfdt.i` 和 `libfdt_wrap.c` 的双参数调用改写为版本无关的 `SWIG_AppendOutput()` 宏。找不到旧调用时跳过，可与 `uboot-binman-fix-pkg-resources` 配合使用。

## uboot-mainline-mmc-env-storage

让没有 SPI 闪存的板型将主线 U-Boot 环境持久保存到 eMMC 或 SD 卡。上游此条描述未完整列出其他功能。

## uefi-edk2-rk3588

为 Rockchip RK3588 集成 edk2-porting UEFI/EDK2 固件，启用 `grub-with-dtb` 和 `initramfs-usb-gadget-ums`，强制采用 GPT，未设置 `GRUB_CMDLINE_LINUX_DEFAULT` 时设为 `acpi=off`。下载 `edk2-porting/edk2-rk3588` 的最新发布镜像，用 `dd` 写入环回设备，再创建供 SPL 使用的 `uboot` 分区。需指定 `UEFI_EDK2_BOARD_ID`。

## ufs

设置 `SECTOR_SIZE=4096` 并添加 `-ufs` 后缀，生成符合 UFS 扇区对齐要求的镜像。要求 `sfdisk`（util-linux）至少为 2.41，主机须为 Debian Trixie（13）或更新版本。Docker 构建可设 `DOCKER_ARMBIAN_BASE_IMAGE=debian:trixie`。实际构建镜像时才检查版本。

## uwe5622-allwinner

为采用 Spreadtrum UWE5622（AW859A）的全志板型启用 Wi-Fi 与蓝牙。添加 `sprdbt_tty` 模块及 `bluez`、`rfkill` 软件包，安装 `aw859a-wifi` 和 `aw859a-bluetooth` 服务，并部署蓝牙连接所需的 `hciattach_opi` 二进制文件。

## v4l2loopback-dkms

在 chroot 中用 DKMS 构建 `v4l2loopback` 虚拟摄像头模块，安装 `v4l2loopback-dkms`、`v4l2loopback-utils` 和 `v4l-utils`。强制设置 `INSTALL_HEADERS=yes`，需要可用的内核头文件包。精简命令行镜像或版本不低于 7.2 的内核会跳过，后者无法构建该模块。

## vmware-vm

通过启用 `image-output-ovf` 生成供 VMware 使用的 VMDK 和 OVF，并在访客系统安装 `open-vm-tools`。构建桌面镜像时还安装 `open-vm-tools-desktop` 和 `xserver-xorg-video-vmware` 以改善显示集成。

## watchdog

安装 `watchdog` 守护进程并配置硬件看门狗。取消 `/etc/watchdog.conf` 中 `watchdog-device` 的注释，让守护进程使用 `/dev/watchdog` 重置卡死的设备。适用于有硬件看门狗、需要自动恢复的板型。

## wayland-sessions-mask

对 GPU 或驱动的 Wayland 支持不稳定或有限的板型，屏蔽 Wayland 桌面会话。将空标记文件放入 `/usr/local/share/wayland-sessions/`，覆盖 `/usr/share/wayland-sessions/` 的对应条目。这种方式独立于桌面环境，并能保留到升级之后。在板型配置中用 `enable_extension` 启用。

## xorg-lima-serverflags

将 `40-serverflags.conf` 安装到 `/etc/X11/xorg.conf.d`，规避开源 Lima 驱动的 GPU 自动检测问题。关闭 `AutoAddGPU`，启用 `dmabuf_capable` 调试标记，添加一个 `OutputClass`，使 Rockchip 使用带 glamor 加速的 `modesetting` 驱动作为主 GPU。

## yt6801

以 DKMS 安装 Motorcomm YT6801 以太网驱动。通过 GitHub API 查找 `amazingfate/yt6801-dkms` 的最新发布，在 chroot 下载其 `.deb` 并针对目标内核构建安装。若 `GITHUB_MIRROR=ghproxy`，会通过 ghproxy 下载。强制设置 `INSTALL_HEADERS=yes`，需要可用的内核头文件。

## zfs

在镜像中安装 OpenZFS。在 chroot 安装 `zfs-dkms` 和 `zfsutils-linux`，通过 DKMS 构建 `zfs` 内核模块。强制 `INSTALL_HEADERS=yes`。当 `KERNEL_HAS_WORKING_HEADERS` 不为 `yes` 时跳过。
