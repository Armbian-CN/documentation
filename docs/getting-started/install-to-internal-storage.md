---
title: 安装到内部存储
seo_title: "将 Armbian 安装到 eMMC、SSD、NVMe 或 UFS"
description: "用 armbian-install 或 UEFI 首次启动向导迁移系统，了解 SPI 启动、Windows 双启动、文件系统和使用口令或 FIDO2 安全密钥的 LUKS 加密。"
---
# 安装到内部存储 { #installing-to-internal-storage }

`armbian-install` 可以把正在运行的系统复制到另一块磁盘，也可以只写入引导加载程序。请从用于启动的 SD 卡或 U 盘中运行：

    sudo armbian-install

安装程序只显示当前开发板支持的选项。

在 UEFI 系统上，[首次启动向导](first-boot-and-login.md)也可在设置结束后把系统复制到内部存储。参见[通过首次启动向导复制系统](#copy-from-the-first-run-wizard)。

!!! warning "备份数据"

    安装程序会擦除目标磁盘。Windows 双启动模式除外。
    `split-emmc` 模式还会擦除内部 eMMC，请备份两块存储设备。

## 安装步骤 { #steps }

1. **选择操作。** 只有开发板支持多种操作时，安装程序才会显示这个选项。

    ![选择操作](../images/armbian-install-action.png)

2. **选择目标磁盘。** 列表可显示 SD 卡、eMMC、NVMe、SATA、USB 和 UFS 设备。正在使用的磁盘不会显示。

    ![选择目标磁盘](../images/armbian-install-disk.png)

3. **选择启动模式。** 参见[启动模式](#boot-modes)。

    ![选择启动模式](../images/armbian-install-mode.png)

4. **选择根文件系统。** 参见[文件系统](#file-systems)。

    ![选择根文件系统](../images/armbian-install-fs.png)

5. **选择是否加密。** 可以对根文件系统加密。参见[加密根文件系统](#encrypted-root-luks)。

    ![加密根文件系统](../images/armbian-install-encrypt.png)

6. **确认安装。** 安装程序会对磁盘分区、复制系统并写入引导加载程序。

    ![确认安装](../images/armbian-install-confirm.png)

重新启动。除 `sd` 和 `standalone` 模式外，重启前请拔下原启动介质。

## 通过首次启动向导复制系统 { #copy-from-the-first-run-wizard }

UEFI 系统在首次设置完成后会提供复制选项，其他系统目前没有这项功能。可选设备必须有足够空间，并且系统能够从它启动，包括 NVMe、SATA、eMMC、UFS 和 USB。镜像在首次设置完成后才扩展根文件系统，使复制的数据量保持较小。

1. **选择系统运行位置。** 可以继续从启动介质运行，也可以复制到另一块磁盘。如果保留启动介质，根文件系统会扩展到占满该介质的可用空间。

    ![图形向导：安装到内部存储](../images/firstrun-gui-install.png)

    如果磁盘上有 Windows，还会显示 **Install next to Windows**（与 Windows 并存安装）。参见[通过向导配置 Windows 双启动](#next-to-windows-from-the-first-run-wizard)。

2. **确认操作。** 这一步将复制到整块磁盘，擦除目标盘上的所有分区和数据。确认后选择 **Erase all data**（擦除所有数据）。向导会按原样复制系统，保留相同的分区布局、文件系统和加密设置。如果需要自定义分区，请继续从启动介质运行，并使用 `armbian-install`。

    ![图形向导：擦除磁盘](../images/firstrun-gui-erase.png)

    图形向导的 **Advanced**（高级）选项会执行全新安装：

    * **文件系统**：可选择当前内核支持的 `ext4`、`btrfs` 或 `f2fs`。
    * **加密**：可加密根文件系统。点击此项会打开独立页面，参见[通过首次启动向导配置加密](#encryption-from-the-first-run-wizard)。

    ![图形向导：启用加密的高级安装](../images/firstrun-gui-advanced.png)

3. **等待完成。** 向导会先检查磁盘并保存打开的文件，然后显示复制进度。期间请勿关机。

    ![图形向导：正在复制](../images/firstrun-gui-copying.png)

4. **关机。** 选择 **Power off**（关机）或按 **Enter**。拔下启动介质，再开机。计算机会从内部存储启动，根文件系统会扩展到占满磁盘的可用空间。

    ![图形向导：复制完成](../images/firstrun-gui-copied.png)

复制完成后请在下次启动前拔下原启动介质。它和目标磁盘有相同的分区和文件系统标识。

文本向导的步骤相同，但没有「高级」选项。从 Live ISO 启动时，文本向导会在确认后提供加密选项。输入 `yes` 确认：

![文本向导：安装到内部存储](../images/firstrun-text-install.png)

![文本向导：擦除磁盘](../images/firstrun-text-erase.png)

![文本向导：复制完成](../images/firstrun-text-copied.png)

从 Live ISO 启动时，向导会重新创建分区，并使用 `armbian-install` 的默认文件系统安装。**Advanced**（高级）选项还包含文件系统、加密及目标系统的[桌面和内核](first-boot-and-login.md#desktop-and-kernel)设置。选择 **Try without installing**（试用而不安装）时，系统只在内存中运行，关机后改动会丢失。

也可以通过命令行执行同样的复制操作：

    sudo armbian-install clone --target /dev/nvme0n1 --yes

### 通过首次启动向导配置加密 { #encryption-from-the-first-run-wizard }

选择 **Encrypt Armbian**（加密 Armbian），再选择开机时如何解锁：

* **Passphrase**（口令）：输入两次口令，以后每次启动都需输入。
* **No passphrase**（无口令）：使用密钥文件自动解锁根文件系统。磁盘被盗时，此方式无法防止他人访问数据。
* **Unlock with a FIDO security key**（用 FIDO 安全密钥解锁，例如 [YubiKey](https://link.amazon/B06zAnnZm)）：开机时触碰安全密钥。插入 FIDO2 密钥后才会出现此选项，选中后会隐藏口令输入框。
* **Also log in with a touch**（也可触碰登录）：使用安全密钥时默认开启。也可用它登录、解锁锁屏和确认 `sudo`，参见[安全密钥](first-boot-and-login.md#security-key)。

![图形向导：使用安全密钥加密](../images/firstrun-gui-encryption.png)

使用安全密钥时，安装程序会提示触碰密钥。每次提示都会说明这是第几次触碰及其用途：

1. 注册登录功能，仅在启用 **Also log in with a touch** 时进行。
2. 创建磁盘密钥。
3. 确认磁盘密钥。

密钥闪烁时请触碰它。

![图形向导：触碰安全密钥](../images/firstrun-gui-touch.png)

最后，向导会显示由 8 组 5 位数字组成的**恢复密钥**。没有安全密钥时可用它解锁 Armbian。恢复密钥只显示一次，请记录下来。选择 **I wrote down the recovery key**（我已记下恢复密钥）后才能关机。

![图形向导：恢复密钥](../images/firstrun-gui-recovery.png)

也可以将恢复密钥保存到采用 FAT 或 exFAT 格式的 U 盘。插入 U 盘后选择 **Write the recovery key to the USB stick**（将恢复密钥写入 U 盘），向导会生成 `armbian-recovery-<id>.key` 文件。插着这个 U 盘启动时，不需要安全密钥。请同时记下恢复密钥，以便制作新的恢复 U 盘。恢复 U 盘可以解锁磁盘，应安全存放在设备之外。

![图形向导：将恢复密钥保存到 U 盘](../images/firstrun-gui-recovery-usb.png)

在文本向导中，按**左方向键**和**右方向键**选择不加密、口令或 FIDO 安全密钥。下一步会询问是否启用触碰登录。

![文本向导：加密方式](../images/firstrun-text-encryption.png)

![文本向导：触碰登录](../images/firstrun-text-login-touch.png)

![文本向导：触碰安全密钥](../images/firstrun-text-touch.png)

在最后一页，按 **w** 将恢复密钥写入 U 盘。记下恢复密钥后，按 **p** 关机。**Enter** 不会关机，因为触碰 [YubiKey](https://link.amazon/B06zAnnZm) 可能输入 **Enter**。

![文本向导：恢复密钥](../images/firstrun-text-recovery.png)

### 通过向导配置 Windows 双启动 { #next-to-windows-from-the-first-run-wizard }

**Install next to Windows**（与 Windows 并存安装）会保留 Windows 及其文件，并为 Armbian 分配独立分区。

1. **选择 Armbian 所需空间。** 安装程序优先使用可用空间。只有空间不足才缩小 Windows 分区。选择 **Make Windows smaller**（缩小 Windows 分区）确认。请先备份 Windows，分区调整时断电可能损坏系统。如果分区无法缩小，向导会给出原因，例如 BitLocker 或快速启动。
2. **等待完成并关机。** 下次开机时可在启动菜单选择 Armbian 或 Windows。

如果磁盘上已有 Linux，第一页还会提供 **Replace the Linux on**（替换磁盘上的 Linux）。Armbian 会替换原有 Linux 分区，Windows 保持不变。

这里也提供 **Advanced**（高级）选项。

## 启动模式 { #boot-modes }

安装程序只提供当前硬件和引导加载程序均支持的模式。

| 模式 | 目标磁盘 | 安装结果 |
|---|---|---|
| `emmc` | eMMC 或 SD 卡 | 引导加载程序和系统都放在此设备上。 |
| `sd` | 任意支持的磁盘 | 引导加载程序留在当前介质，系统放在目标磁盘。请保留当前介质。 |
| `split-emmc` | NVMe、SATA、USB | 擦除内部 eMMC 和目标磁盘。引导加载程序与 `/boot` 位于 eMMC，系统位于目标磁盘，eMMC 剩余空间挂载到 `/emmc_storage`。 |
| `mtd` | NVMe、SATA、USB、UFS | 将引导加载程序写入 SPI 闪存，把完整系统安装到目标磁盘。 |
| `spi` | NVMe、SATA、USB | 引导加载程序已位于板载 SPI 闪存，例如 SpacemiT K3。完整系统在目标磁盘，安装程序不改 SPI 闪存。 |
| `standalone` | NVMe、SATA、USB | 当前引导加载程序可从目标磁盘加载 `/boot`。完整系统在目标磁盘，当前介质保持原样。 |
| `ufs` | UFS | 引导加载程序在 UFS 启动逻辑单元（LU）中，系统在 UFS 磁盘上。 |
| `native` | 任意支持的磁盘 | 为 Raspberry Pi 等不使用 U-Boot 的板型提供独立安装。 |
| `uefi` | 任意支持的磁盘 | 使用 GRUB 的 UEFI 安装。 |
| `bios` | 任意支持的磁盘 | 使用 GRUB 的传统 BIOS 安装。 |
| `uefi-dualboot` | 已安装 Windows 的磁盘 | 与 Windows 10 或 11 并存安装。参见[与 Windows 双启动](#dual-boot-with-windows)。 |

开发板具备 SPI 闪存和 NVMe 磁盘时，推荐使用 `mtd` 或 `spi`，此后无需保留 SD 卡。

## 文件系统 { #file-systems }

* `ext4`：默认选项。不确定时请选择它。
* `btrfs`：支持写时复制、压缩和快照。安装程序会创建根子卷 `@` 并安装 `armbian-snapshots`。
* `f2fs`：适用于闪存存储的文件系统。

当前内核支持时才会显示 `btrfs` 和 `f2fs`。这里的 U-Boot 启动方案不能直接读取 `btrfs`、`f2fs` 或加密的根文件系统。采用这些根文件系统时，安装程序会添加一个小型 `ext4` `/boot` 分区。

## 加密根文件系统（LUKS） { #encrypted-root-luks }

安装程序可使用 LUKS 加密根文件系统。`/boot` 仍位于独立的未加密分区。`sd` 模式不支持加密。

选择启动时根文件系统的解锁方式：

* **passphrase**：在控制台输入口令。
* **ssh**：在控制台或通过 SSH 输入口令。initramfs 中的 Dropbear 默认监听 2022 端口。请先将公钥写入 `/root/.ssh/authorized_keys`。
* **key**：触碰 FIDO2 安全密钥（例如 [YubiKey](https://link.amazon/B06zAnnZm)）解锁。没有安全密钥时，可用恢复密钥解锁。系统支持时才会显示这一选项，请在选择前插入安全密钥。
* **auto**：用 `/boot` 中的密钥文件解锁。磁盘被盗时，此方式无法防止他人访问数据。

![选择解锁方式](../images/armbian-install-unlock.png)

选择 **key** 后，安装程序会要求触碰安全密钥两次：

![触碰安全密钥](../images/armbian-install-touch.png)

最后会显示由 8 组 5 位数字组成的恢复密钥。请记下它。

![恢复密钥](../images/armbian-install-recovery.png)

随后可以把恢复密钥写入 FAT 或 exFAT 格式的 U 盘。用该 U 盘可以在没有安全密钥时解锁根文件系统。请妥善保管它。选择 **Cancel**（取消）可跳过。

![将恢复密钥文件写入 U 盘](../images/armbian-install-recovery-usb.png)

使用命令行安装时，插入密钥并添加 `--security-key`。安装程序会要求触碰两次，然后显示恢复密钥。如果使用 `--autounlock`，只能用安全密钥或恢复密钥解锁。如果设置了口令，口令也仍有效。

    sudo armbian-install --target /dev/nvme0n1 --boot uefi --fs ext4 --encrypt --autounlock --security-key --yes

使用 `--recovery-key-file FILE` 可把恢复密钥写入 `FILE`，而不显示在屏幕上。

如果要为现有加密系统添加安全密钥，请运行 `sudo armbian-security-key enroll-disk`，该命令也会输出恢复密钥。由同一加密镜像生成的副本共用一个 LUKS 卷密钥。添加安全密钥无法消除共用卷密钥的风险，请先用 `armbian-config` 的 **LUKS re-key** 更新卷密钥。通过首次启动向导或 `armbian-install` 安装时会生成新卷密钥。

### 遗失安全密钥、恢复密钥或恢复 U 盘 { #a-lost-security-key-recovery-key-or-recovery-stick }

遗失的密钥或 U 盘仍可解锁磁盘，请撤销相应凭据。以下命令中的 `/dev/sdX2` 代表根文件系统所在的 LUKS 分区。

* **恢复 U 盘**：制作新的恢复 U 盘，这会撤销旧 U 盘。命令会要求输入恢复密钥。

        sudo armbian-install --api recovery-usb --luks /dev/sdX2 --usb /dev/sdY1

* **恢复密钥**：按提示触碰安全密钥。命令会输出新的恢复密钥，并移除旧恢复密钥所在的槽位。

        sudo systemd-cryptenroll --unlock-fido2-device=auto --recovery-key --wipe-slot=recovery /dev/sdX2

    关闭输出前，请记下新的恢复密钥。新密钥使用字母。安装程序和 `armbian-security-key enroll-disk` 会对数字恢复密钥的槽位作标记，因此该命令也会移除它。

    检查输出，列表应只显示一个 `recovery` 槽位，即刚创建的槽位：

        sudo systemd-cryptenroll /dev/sdX2

    如果手头有旧恢复密钥，也请确认它已无法解锁：

        sudo cryptsetup open --test-passphrase /dev/sdX2

* **安全密钥**：

    1. 先验证恢复密钥。按提示输入密钥，没有输出即表示验证通过。

            sudo cryptsetup open --test-passphrase /dev/sdX2

    2. 移除该磁盘登记的安全密钥。该命令会移除所有安全密钥条目，不要求输入密钥。

            sudo systemd-cryptenroll --wipe-slot=fido2 /dev/sdX2

    3. 插入并登记新安全密钥。命令会要求输入恢复密钥，生成新的恢复密钥并撤销旧密钥。关闭输出前请记下新的恢复密钥。

            sudo armbian-security-key enroll-disk

        确认第 1 步中的旧恢复密钥已失效。在提示中输入旧密钥，出现错误表示它已无法解锁磁盘。

            sudo cryptsetup open --test-passphrase -v /dev/sdX2

        如果仍可解锁，输出会指出槽位，例如 `Key slot 1 unlocked`。只删除这个槽位。此处不要用 `--wipe-slot=recovery`，否则新恢复密钥也会被移除。

            sudo systemd-cryptenroll --wipe-slot=1 /dev/sdX2

    4. 移除每位用户原有的触碰登录，再登记新密钥。

            sudo armbian-security-key remove-login jane
            sudo armbian-security-key enroll-login jane

    5. 从 `~/.ssh/authorized_keys` 和 GitHub 中删除遗失密钥对应的 SSH 公钥。

## 与 Windows 双启动 { #dual-boot-with-windows }

在 UEFI 系统上，如果目标盘装有 Windows，安装程序会提供 `uefi-dualboot`。Windows 会保留在磁盘上，开机时可以用 GRUB 选择系统。

* 安装程序会先使用空闲空间，必要时再缩小 Windows 分区。
* 也可以替换以前安装的 Linux 分区。
* 无法缩小启用 BitLocker 的卷。如需缩小，请在 Windows 中运行 `manage-bde -off C:` 并等解密完成。
* 在 Windows 中关闭快速启动和休眠。

![与 Windows 双启动](../images/armbian-install-dualboot-mode.png)

## 只安装引导加载程序 { #bootloader-only }

此选项用于安装或更新 U-Boot，系统本身保持不变。请在第一个菜单中选择 **Flash / update the bootloader only**（只写入或更新引导加载程序），也可以用命令行：

![只写入引导加载程序](../images/armbian-install-bootloader.png)

    sudo armbian-install bootloader --target mtd --yes            # SPI flash
    sudo armbian-install bootloader --target ufs --yes            # UFS boot LU
    sudo armbian-install bootloader --target /dev/mmcblk1 --yes   # SD or eMMC

## 非交互安装 { #non-interactive-install }

可以在脚本或通过 SSH 安装时使用命令行选项。仅当传入 `--yes` 时，安装程序才会写入磁盘。

    sudo armbian-install --target /dev/nvme0n1 --boot spi --fs ext4 --yes

以下示例安装到加密的 NVMe 存储。安装程序会提示输入口令：

    sudo armbian-install --target /dev/nvme0n1 --boot spi --fs ext4 --encrypt --yes

以下示例配置双启动，为 Armbian 分配 32 GiB：

    sudo armbian-install --target /dev/nvme0n1 --boot uefi-dualboot --fs ext4 --size 32 --yes

运行 `armbian-install --help` 查看全部选项。安装日志写入 `/var/log/armbian-install.log`。

---

**上一篇：** [登录后的配置](first-steps.md)

**下一篇：** [更新系统](updating.md)

返回[入门指南](index.md)概览。
