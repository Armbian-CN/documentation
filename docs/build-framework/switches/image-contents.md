---
seo_title: "Armbian 镜像内容构建选项"
description: "选择镜像所含的网络后端、内核头文件、固件、无线驱动和扩展，并配置首次启动行为。"
---

# 镜像内容 { #contents }

选择根文件系统中的软件，包括固件、内核软件包、网络后端、额外驱动及构建扩展，并设置首次启动行为。

#### INSTALL_ARMBIAN_FIRMWARE

`string` · 默认：`yes`

安装 `armbian-firmware` 软件包，其中包含许多开发板上的 Wi-Fi、蓝牙、GPU 和其他外设所需的二进制固件。默认启用。只有自行提供固件或需要尽量缩小根文件系统时，才设为 `no`。

#### BOARD_FIRMWARE_INSTALL

`string` · 默认：空

选择要安装的固件软件包。空值安装标准 `armbian-firmware`；设置 `-full` 会安装覆盖更多外设的 `armbian-firmware-full`，但镜像占用的空间也会增加。

#### INSTALL_HEADERS

`string`

- `yes`：预装内核头文件。
- `no`（默认）

在镜像中预装与内核版本匹配的头文件，便于在运行中的开发板上编译 DKMS 等树外内核模块。头文件会增加镜像体积，默认不安装。

#### EXTRAWIFI

`yes`（默认） | `no`

构建并提供主线内核之外的 Wi-Fi 和蓝牙适配器驱动，支持多种常见的 USB 和 SDIO 芯片。默认启用。设为 `no` 时只使用内核中已有的驱动，可用于精简镜像，或仅使用已受主线支持的适配器。参见[驱动列表](https://github.com/armbian/build/blob/main/lib/functions/compilation/patch/drivers_network.sh)。

#### BSPFREEZE

`string`

- `yes`：锁定 Armbian 板级支持软件包，不随常规升级更换版本。
- `no`（默认）

锁定 Armbian 的 U-Boot、内核、DTB 和板级支持元软件包，让运行中系统的 `apt upgrade` 不替换它们。适用于需要固定已验证板级组件的长期部署或可复现部署。

#### SKIP_ARMBIAN_REPO

`string`

- `yes`
- `no`（默认）

生成不含 Armbian APT 软件包仓库的镜像，只保留基础 Debian 或 Ubuntu 仓库。可用于开发尚未有对应仓库的新版本，或制作不能从 Armbian 仓库取包的镜像。

#### ARMBIAN_ZSH_SOURCE

`string` · 默认：`https://github.com/ohmyzsh/ohmyzsh`

`armbian-zsh` 软件包获取 oh-my-zsh 的 Git 仓库。可覆盖为派生仓库或本地镜像，以适应受限网络或使用特定修订。

#### EXTRA_ROOTFS_NAME

`string` · 默认：空

为已缓存的根文件系统名称增加后缀，使自定义构建有独立的缓存条目。若 userpatches 修改了根文件系统，而原有缓存键不会反映这种变化，可用此项避免复用或覆盖标准缓存。

#### INCLUDE_HOME_DIR

`string`

- `yes`
- `no`（默认）

将构建树中 `/home` 下的文件带入成品镜像，可预置用户资料或配置文件。默认关闭，因此新镜像的 `/home` 为空。

#### NETWORKING_STACK

`string`

- `network-manager`
- `systemd-networkd`
- `none`（不添加网络扩展）

选择安装的网络后端。未设置时，精简镜像（`BUILD_MINIMAL=yes`）使用 `systemd-networkd`，其他镜像使用 `network-manager`。同时会相应选择时间同步工具。选用 NetworkManager 时安装 chrony，选用 systemd-networkd 时采用 systemd-timesyncd。两种方式均通过 **Netplan** 管理网络配置。

```sh
./compile.sh NETWORKING_STACK="network-manager"
```

#### NTP_SERVER

`string` · 默认：`pool.ntp.org`

准备构建环境时，`ntpdate` 用这个 NTP 服务器同步**构建主机**的时间。此项不影响成品镜像的时间源。网络无法访问 `pool.ntp.org` 时可指定内部时间服务器。

#### CONSOLE_AUTOLOGIN

`string`

- `yes`（默认）
- `no`

首次启动时在本地串口或 HDMI 控制台自动以 root 登录，省去键盘输入和密码步骤。如果你的安全要求需要物理控制台显示登录提示，请设为 `no`。

#### ROOTPWD

`string` · 默认：`1234`

设置写入镜像的 root 账户密码。默认的 `1234` 是占位密码，首次登录流程会要求修改。自动化或自助终端部署可预设自定义值。应按机密信息管理此值，因为它会成为镜像的一部分。优先通过受控的构建配置或 CI Secret 传递，避免直接写在命令行上。

#### OPENSSHD_REGENERATE_HOST_KEYS

`boolean`

- `true`（默认）：armbian-firstrun 删除镜像随附的 OpenSSH 主机密钥并重新生成。
- `false`：保留随附的密钥。

默认在首次启动时重新生成 OpenSSH 主机密钥，使每台设备使用独立的主机密钥。若 cloud-init 或其他初始化工具负责设置主机密钥，可以设为 `false` 让此阶段不改动密钥。

```sh
./compile.sh OPENSSHD_REGENERATE_HOST_KEYS=false
```

#### KEEP_ORIGINAL_OS_RELEASE

`string` · 默认：`no`

保留基础发行版的 `/etc/os-release`。默认会写入 Armbian 的标识。若软件或工具按上游 Debian 或 Ubuntu 的发行版标识判断行为，可设为 `yes`。

#### ENABLE_EXTENSIONS

以逗号分隔的列表

[扩展](/build-framework/extensions/)为构建提供额外镜像格式、驱动及工具等可选功能。可使用由逗号分隔的扩展名称（即 `extensions/` 下的文件名），为本次构建启用所需扩展。

```sh
./compile.sh \
build \
BOARD=uefi-x86 \
BRANCH=current \
BUILD_DESKTOP=no \
BUILD_MINIMAL=no \
KERNEL_CONFIGURE=no \
RELEASE=noble \
ENABLE_EXTENSIONS=mesa-vpu,nvidia \
```
