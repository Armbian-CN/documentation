---
title: 首次启动与登录
seo_title: "Armbian 首次启动与登录"
description: "首次启动开发板后，使用图形或文本向导设置账户、密码、网络、语言、GitHub 密钥、桌面与内核，并了解如何使用 FIDO2 安全密钥解锁和登录。"
---
# 首次启动与登录 { #first-boot-and-login }

## 首次启动 { #first-boot }

如果使用 SD 卡，请将卡插入插槽，再给开发板通电。使用速度较慢的开发板和 Class 10 SD 卡时，通过 DHCP 联网的首次启动过程可能需要两分钟。

## 首次启动设置 { #first-run-setup }

首次启动时，设置向导会询问几个问题并创建用户账户。向导有两种界面，设置步骤相同：

- **图形向导**：用于桌面镜像，以及配有触摸屏且未连接键盘的开发板，在屏幕上显示。
- **文本向导**：用于命令行镜像，可通过屏幕、串口控制台或 SSH 操作。

首次通过 SSH 连接开发板时，使用 **root** 登录，初始密码为 **1234**。可以使用 [Angry IP Scanner](https://angryip.org/)查找开发板的 IP 地址。

向导会依次询问：

1. **网络（Network）。** 没有有线连接时，向导会列出找到的 Wi-Fi 网络。也可以跳过此步。
2. **用户名（Username）。** 创建本地账户时，输入新用户名，例如 `jane`。也可输入 `@` 和 GitHub 用户名，例如 `@jane-doe`，向导会查找该账户并使用它的姓名、用户名和 SSH 公钥。
3. **密码（Password）。** 为新用户和 `root` 设置同一个密码。新用户可以使用 `sudo`。
4. **自定义（Customize，可选）。** 可以设置 Shell、语言、时区、键盘、姓名和用户名，并选择**禁用 root 通过 SSH 使用密码登录（Disable root password login over SSH）**。如果使用 GitHub 账户，还可导入其 SSH 密钥并应用 dotfiles。镜像需要支持首次登录时应用 dotfiles，向导会将该账户下公开的 `armbian-dotfiles` 仓库文件放入新用户的主目录。部分镜像也可选择**桌面**和**内核**，参见[桌面与内核](#desktop-and-kernel)。
5. **安装（Install，仅 UEFI）。** 如果有另一块存储设备，向导会询问是否将系统复制过去。图形向导还可通过**高级（Advanced）**选项使用新的文件系统和加密功能进行安装。从 Live ISO 启动时，文本向导也支持加密。参见[安装到内部存储](install-to-internal-storage.md#copy-from-the-first-run-wizard)。

**禁用 root 通过 SSH 使用密码登录**默认开启。有可用密钥时，`root` 只使用密钥通过 SSH 登录，导入的 SSH 密钥对 `root` 也有效。如无可用密钥，则仍保留密码登录。如果其他 sshd 配置允许 root 密码登录，首次登录时会显示警告。可运行 `sudo sshd -T -C user=root,host=localhost,addr=127.0.0.1 | grep permitrootlogin` 检查，`-C` 会应用与 `root` 匹配的 `Match` 配置块。如果希望保留 `root` 的密码登录，可在「自定义」中取消勾选此选项。

向导根据开发板所在位置选择语言、时区和键盘。按 **F2** 可切换到英语，再按一次可切回。

### 桌面与内核 { #desktop-and-kernel }

桌面镜像会显示**桌面（Desktop）**选项，列出本版本支持的桌面环境和软件包组合，包括精简、中等或完整。向导会在设置过程中下载所选桌面并替换已安装的桌面。

如果软件仓库中有其他内核分支，且开发板已联网，向导会显示**内核（Kernel）**选项。每个分支都会显示对应的 Linux 版本：

* **current**：推荐使用的内核。
* **edge**：较新的内核，测试较少。
* **legacy**：供需要旧内核的硬件使用。
* **vendor**：开发板厂商提供的内核。

新内核会在设置过程中安装，重启后生效。向导的最后一页会提供**立即重启（Restart now）**选项。

* 图形向导：**桌面**和**内核**都在「自定义」中，各自打开独立页面。
* 文本向导：**桌面**在「自定义」中。内核是设置密码之后的独立步骤，可用**左方向键**和**右方向键**切换分支。

从 Live ISO 启动时，两项设置都位于安装界面的**高级**部分。安装过程会下载所需的软件包，已安装的系统会在首次启动时切换到所选配置。

### 加密磁盘 { #encrypted-disk }

如果加密系统使用加密口令，启动界面会提示输入口令。如果使用密钥文件，启动界面会显示 **Unlocking encrypted disk**（正在解锁加密磁盘），磁盘会自动解锁。

如果使用安全密钥，屏幕会显示 **Touch the security key to unlock the disk.**（触碰安全密钥以解锁磁盘）。按提示触碰密钥。如果手边没有安全密钥：

* 插入恢复 U 盘，磁盘会自动解锁。
* 也可以按 **Enter**，输入包含连字符的恢复密钥。

图形向导可以将系统加密安装到另一块存储设备。从 Live ISO 启动时，文本向导也支持此操作。参见[在首次启动向导中加密](install-to-internal-storage.md#encryption-from-the-first-run-wizard)。

### 安全密钥 { #security-key }

启用 **Also log in with a touch**（也可触碰登录）后，可使用 FIDO2 安全密钥登录，密码也仍然可用。

* 在开发板屏幕上登录时，按提示触碰安全密钥。约 30 秒没有触碰后，会改为提示输入密码。
* 在登录界面、锁屏界面、`sudo`、`su` 和 polkit 中，可在密码栏留空时按 **Enter**，再触碰安全密钥。
* 通过 SSH、Cockpit、xrdp 或串口控制台操作时，请使用密码或 SSH 密钥。来自另一台计算机的请求不会触发本机安全密钥闪烁。

使用 `armbian-security-key` 管理安全密钥：

    sudo armbian-security-key status                # the keys present and what they unlock
    sudo armbian-security-key enroll-login jane     # a touch logs jane in
    sudo armbian-security-key remove-login jane     # the password only
    sudo armbian-security-key lock-on-removal on    # removal of the key locks all sessions
    sudo armbian-security-key enroll-ssh jane       # an SSH key on the security key (ed25519-sk)
    sudo armbian-security-key enroll-disk --usb /dev/sdb1   # the key unlocks the disk, recovery key file on a USB stick

**拔出时锁定（Lock on removal）**适用于支持通过 `loginctl lock-sessions` 锁定会话的桌面，已在 XFCE 上测试。

触碰 [YubiKey](https://link.amazon/B06zAnnZm) 也可能输入一次性密码（OTP），因此在登录界面可能先输入一个错误的密码。可通过 USB 运行 `ykman config usb --disable OTP` 关闭 OTP 应用。这也会关闭 HMAC-SHA1 质询应答功能，可能影响密码数据库或加密磁盘。请先核对所有依赖 OTP 或质询应答的用途。要重新启用，运行 `ykman config usb --enable OTP`。

### 登录 GitHub { #github-sign-in }

如果使用 GitHub 账户，向导会提供**登录（Sign in）**选项，并显示设备代码和二维码。在手机或电脑上打开 [github.com/login/device](https://github.com/login/device) 并输入代码。登录后，向导会为设备创建 SSH 密钥，并将其作为签名密钥添加到 GitHub 账户。随后，从该设备签名的提交会显示已验证标记。

默认情况下，设备只能签署提交。启用**从此设备推送（Push from this device）**还会添加用于登录的密钥，并保留 GitHub CLI 的登录状态。这样，设备就可以向该账户的所有仓库推送。请在登录前选定该选项，登录时会向 GitHub 申请相应权限。

如果启用**从此设备推送**，同时插有 FIDO2 安全密钥，向导会在安全密钥上创建第二个 SSH 密钥。按设置提示触碰安全密钥。GitHub 会将该密钥用于登录，推送时需要触碰安全密钥。触碰后连接会保持 60 分钟，这段时间内继续推送无需重复触碰。提交仍由设备的签名密钥签署，无需触碰。

* 图形向导：该选项在 GitHub 卡片内，位于**登录**旁边，仅在登录前显示。
* 文本向导：该选项位于「自定义」中。登录后修改会使用新代码重新发起登录，设置流程会等待登录完成或取消。

即使不登录，向导也可根据查到的账户设置新用户的 `git` 姓名和电子邮件地址。该账户的 SSH 公钥可以用于以新用户或 `root` 登录。

### 图形向导 { #graphical-wizard }

![图形向导：设置账户](../images/firstrun-gui-account.png)

找到 GitHub 账户后，可以选择是否**登录**：

![图形向导：已找到 GitHub 账户](../images/firstrun-gui-github.png)

登录界面会显示设备代码和登录页面的二维码：

![图形向导：登录 GitHub](../images/firstrun-gui-signin.png)

**自定义**会打开其他设置：

![图形向导：自定义](../images/firstrun-gui-customize.png)

点击**时区**、**语言**或**键盘**，会打开带搜索框的列表：

![图形向导：地区和键盘](../images/firstrun-gui-region.png)

**桌面**和**内核**各自打开独立页面：

![图形向导：选择桌面](../images/firstrun-gui-desktop.png)

![图形向导：选择内核](../images/firstrun-gui-kernel.png)

没有有线连接时，向导会先显示可用的 Wi-Fi 网络：

![图形向导：连接 Wi-Fi](../images/firstrun-gui-wifi.png)

### 文本向导 { #text-wizard }

文本向导使用相同的步骤，每个屏幕处理一个问题。屏幕底部显示快捷键。按 **Enter** 继续，按 **Tab** 打开「自定义」，按 **F3** 开始登录 GitHub。

![文本向导：设置用户名](../images/firstrun-text-username.png)

![文本向导：已找到 GitHub 账户](../images/firstrun-text-account.png)

当终端尺寸至少为 80 列、24 行，且字体支持半块字符时，会显示二维码。否则会以文本显示登录网址和设备代码：

![文本向导：登录 GitHub](../images/firstrun-text-signin.png)

![文本向导：连接 Wi-Fi](../images/firstrun-text-wifi.png)

![文本向导：自定义](../images/firstrun-text-customize.png)

如果有其他可用的内核分支，向导会显示内核选择步骤：

![文本向导：选择内核](../images/firstrun-text-kernel.png)

设置结束后会显示登录提示。使用桌面镜像时，桌面环境会启动。

在文本向导中按 **Ctrl-C** 可以改用纯文本提示。

??? note "纯文本提示（备用方式）"
    未安装向导时（例如在 `armhf` 镜像上）、在文本向导中按 **Ctrl-C** 后，或终端类型不可用时（例如通过 SSH 自动化且设置了 `TERM=dumb`），会显示纯文本提示。

    在本机控制台上，提示会先询问键盘布局。通过 SSH 或串口控制台连接时，使用的是连接端计算机的键盘布局。

    ```text
    Welcome to Armbian!

    Documentation: https://docs.armbian.com | Community support: https://forum.armbian.com

    IP address: 192.168.1.42

    Create root password: ********
    Repeat root password: ********

    Shell: BASH

    Creating a new user account. Press <Ctrl-C> to abort

    Please provide a username (eg. your first name): jane
    Create user (jane) password: ********
    Repeat user (jane) password: ********

    Please provide your real name: Jane

    Dear Jane, your account jane has been created and is sudo enabled.
    Please use this account for your daily work from now on.

    Internet connection was not detected.

    Connect via wireless? [Y/n] y

    Detected wireless networks:

    1        NETWORK
    2        MY-WIFI

    Enter a number of SSID: 2

    Enter a password for MY-WIFI: ********

    Detected timezone: Europe/Ljubljana

    Set user language based on your location? [Y/n] y

    Generating locales: sl_SI.UTF-8
    root@bananapim2pro:~#
    ```

???+ tip "自动配置"
    可以提前填写向导的所有答案，让系统在首次启动时跳过提问。参见[首次启动自动配置](../user-guide/autoconfig.md)。

---

**上一篇：** [写入镜像](writing-the-image.md)

**下一篇：** [登录后的配置](first-steps.md)

返回[入门指南](index.md)概览。
