---
title: 将镜像写入存储介质
seo_title: "将 Armbian 写入 SD 卡或 USB 存储设备"
description: "使用 Armbian Imager 将镜像写入 SD 卡，或通过 USB 将镜像直接写入开发板内置的 eMMC、UFS 或 SPI 存储。"
---
# 将镜像写入存储介质 { #writing-the-image-to-your-media }

有多种方式可以在开发板上部署 Armbian 镜像。最简单也最常见的是将镜像写入 SD 卡。

## 写入 SD 卡 { #flash-to-sd-card }

使用 **[Armbian Imager](https://imager.armbian.com/)** 写入镜像。

Armbian Imager 支持以下功能：

- 下载官方 Armbian 镜像
- 写入已下载的 **`.img`、`.img.xz` 或自定义镜像**
- 自动校验写入的数据
- 防止误覆盖系统磁盘

操作步骤：

1. 安装并打开 **Armbian Imager**。
2. 选择开发板，或选择本地镜像或自定义镜像。
3. 选择 SD 卡或 USB 存储设备。
4. 写入镜像并等待校验完成。

!!! warning "使用其他工具"

    有多种工具可以写入镜像。缺少可靠的写入校验和目标选择保护时，可能无法发现 SD 卡损坏、读卡器故障、写入不完整或选错驱动器等问题。这些问题已导致许多本可避免的错误报告。

    因此，**推荐使用 Armbian Imager**。

    由于有人报告 [balenaEtcher](https://www.balena.io/etcher/) 的解压问题会导致镜像损坏，因此不建议使用它。

## 写入内置存储 { #flash-to-internal-memory }

可以将 Armbian 镜像直接写入设备的内置存储。此操作会完全替换现有系统，并清除目标存储中的全部数据。一旦开始就无法撤销，请谨慎操作。

### 瑞芯微（Rockchip） { #rockchip }

将瑞芯微（Rockchip）开发板切换到 **Maskrom 模式**后，可以通过 USB 使用 `rkdeveloptool` 将镜像写入内置的 **eMMC**、**UFS** 或 **SPI** 存储。

=== "Debian"

    安装 `rkdeveloptool` 的依赖：

    ``` bash
    sudo apt-get update
    sudo apt-get install -y build-essential git wget
    sudo apt-get install -y libudev-dev libusb-1.0-0-dev dh-autoreconf pkg-config libusb-1.0
    ```

    下载并编译 `rkdeveloptool`：

    ``` bash
    git clone https://github.com/rockchip-linux/rkdeveloptool
    cd rkdeveloptool
    autoreconf -i
    ./configure
    make -j $(nproc)
    ```

    如需在系统范围内安装 `rkdeveloptool`：

    ``` bash
    sudo cp rkdeveloptool /usr/local/sbin/
    ```

=== "macOS"

    先确认已安装 [brew](https://brew.sh)，然后运行以下命令安装 `rkdeveloptool`。

    安装依赖：

    ``` bash
    brew install automake autoconf libusb pkg-config git wget
    ```

    下载并编译 `rkdeveloptool`：

    ``` bash
    git clone https://github.com/rockchip-linux/rkdeveloptool
    cd rkdeveloptool
    autoreconf -i
    ./configure
    make -j $(nproc)
    ```

    如需在系统范围内安装 `rkdeveloptool`：

    ``` bash
    cp rkdeveloptool /opt/homebrew/bin/
    ```

1. 连接开发板并启动进入 Maskrom 模式。通常需要在启动时按住相应按键 5 秒，具体方法请查阅厂商说明。
2. 运行 `rkdeveloptool ld`，列出所有已连接的设备。
3. 使用 `unxz Armbian-YourBoard.img.xz` 解压镜像。
4. 用 `rkdeveloptool db RK3XXX_loader.bin` 下载引导程序。请使用与 SoC 匹配的 `RK3XXX_loader.bin`。
5. 用 `rkdeveloptool ef` 擦除当前存储介质，通常是 eMMC。
6. 用 `sudo rkdeveloptool wl 0 Armbian-YourBoard.img` 写入解压后的镜像。确认文件后缀为 **.img**。
7. 用 `sudo rkdeveloptool rd` 复位并重启开发板。

### 高通（Qualcomm） { #qualcomm }

高通（Qualcomm）开发板通过 **EDL**（紧急下载模式）使用 **[Armbian Imager](https://imager.armbian.com/)** 写入镜像，无需额外工具。Imager 会根据板型将镜像直接写入内置 **eMMC** 或 **UFS**。

支持的板型、目标存储和进入 EDL 的方法均来自 Armbian 开发板登记表，因此增加板型时无需更新 Imager。已支持的板型包括 **Arduino UNO Q**（QRB2210，eMMC），以及 **Radxa Dragon** 系列的 **Q6A**（QCS6490，UFS）和 **Q8B**（SC8280XP，UFS）。

操作步骤：

1. 让开发板进入 **EDL 模式**。Imager 会提示该板型的操作方式，可能是在 **JCTL** 引脚上安装跳线，也可能是在上电时按住 **EDL** 按钮。
2. 使用 USB 线将开发板连接到电脑。
3. 打开 **Armbian Imager**，选择开发板和镜像。
4. 开始写入。Imager 会上传固件加载程序，再写入各分区。

!!! warning "UFS 镜像需要单独下载"

    需要写入 UFS 的开发板必须使用为 UFS 构建的镜像，文件名带有 `-ufs` 标记。普通 SD 卡镜像无法从 UFS 启动。

!!! question "Linux: `USB access denied`"

    EDL 设备的 USB ID 为 `05c6:9008`，内核自带的 `qcserial` 驱动也会绑定这个 ID。可以按以下方式为当前用户授权，并阻止 `qcserial` 占用设备：

    ``` bash
    echo 'SUBSYSTEM=="usb", ATTR{idVendor}=="05c6", ATTR{idProduct}=="9008", MODE="0660", GROUP="plugdev", TAG+="uaccess"' | sudo tee /etc/udev/rules.d/51-qdl.rules
    echo 'blacklist qcserial' | sudo tee /etc/modprobe.d/blacklist-qcserial.conf
    sudo udevadm control --reload-rules
    ```

    在本机登录时，`uaccess` 会授予访问权限。通过 SSH 操作时，请用 `sudo usermod -aG plugdev $USER` 将当前用户加入 `plugdev`，然后重新登录。

    黑名单仅阻止后续加载 `qcserial`。如果它已经占用开发板，请先拔下开发板，卸载模块，再重新插入：

    ``` bash
    sudo modprobe -r qcserial
    ```

    如果无法卸载，请重启。这个黑名单会持续生效，也会阻止 `qcserial` 驱动其他 Qualcomm 串口设备，例如 USB 调制解调器。要撤销设置，请删除 `/etc/modprobe.d/blacklist-qcserial.conf`。

!!! tip "`No EDL device found`"

    先确认开发板已按步骤 1 进入 EDL 模式，再按该板型的说明检查接口和线缆。请使用支持数据传输的 USB 线；如果仍未识别，请更换线缆或接口后重试。以 Radxa Dragon Q6A 为例，请参阅[厂商的 EDL 连接说明](https://docs.radxa.com/en/dragon/q6a/low-level-dev/edl-mode)。

### SpacemiT

**Firefly AIBOX-K3** 等 SpacemiT 开发板将引导加载程序保存在 SPI NOR 闪存中。厂商提供的 U-Boot 可能无法识别可移动介质，因此需要通过 USB 使用 SpacemiT 的 **TitanTools / TitanFlasher**，直接将镜像写入开发板的 **UFS** 存储。该套件支持 Windows，Linux 版以 AppImage 提供。

1. 下载 Armbian 镜像。如果镜像经过压缩，请先解压，例如使用 `unxz`。

2. 从镜像中提取两个分区。AIBOX-K3 的分区布局由厂商固件固定：`bootfs` 从 12 MiB 处开始，大小为 256 MiB，`rootfs` 从 268 MiB 处开始，占用镜像的其余空间。

    从镜像读取扇区大小和各分区的扇区数。AIBOX-K3 镜像使用 4 KiB 扇区，因此需要向 `fdisk` 指定扇区大小，否则它只会显示保护性 MBR：

    ``` bash
    fdisk --sector-size 4096 -l Armbian-...-aibox-k3-....img
    ```

    仅复制分区覆盖的范围。镜像末尾有一份分区表备份，如果省略 `count`，会将该备份一并写入 `rootfs.ext4`：

    ``` bash
    dd if=Armbian-...-aibox-k3-....img of=bootfs.img  bs=4096 skip=<start> count=<sectors>
    dd if=Armbian-...-aibox-k3-....img of=rootfs.ext4 bs=4096 skip=<start> count=<sectors>
    ```

3. 下载并解压厂商提供的固件包。该包包含分区布局和引导加载程序镜像。

4. 将电脑连接到开发板的 **Type-C USB 3.0** 接口。请避开 USB 串口。按住 **Boot** 按钮，接通 12 V 电源，等待 2 至 3 秒后松开。

    顺序不正确时，TitanFlasher 可能无法识别开发板。

5. 打开 TitanFlasher，依次进入 **Dev Tools** 和 **USB Download**。点击 **Scan Devices**，选择识别为 DFU 设备的开发板。用 **Local Dir** 选择已解压的厂商固件目录，或用 **Local File** 选择压缩包。如果未显示分区列表，请启用 **Configure Partition File**，然后选择 `partition_universal.json`（UFS 布局）。

    ![TitanFlasher 的 USB Download 界面](../images/titanflasher-usb-download.png)

6. TitanFlasher 会列出布局中的所有分区。在 `bootfs` 和 `rootfs` 旁点击 **Replace**，选择步骤 2 提取的文件。其余分区保持原样。

7. 点击 **Start Flashing**，等待工具报告写入完成。如果启用了 **Reboot After Flashing**，开发板会自动重启。否则请在工具完成后断电再上电。

    写入时请勿拔线或断电。中途中断可能导致 UFS 无法启动。

!!! note "更换引导加载程序"

    只有 `bootfs` 和 `rootfs` 属于 Armbian。只有在还需要将厂商引导加载程序恢复到 SPI NOR 时，才保留其他分区的选中状态。此时需开启 **Configure Partition File**，并同时选中 `partition_4M.json`（NOR）和 `partition_universal.json`（UFS）。

![选择分区文件](../images/titanflasher-partition-file.png)

!!! note "扇区大小"

    这些开发板的 Armbian 镜像使用 4 KiB 扇区，因为 UFS 报告的逻辑扇区大小为 4096 字节。使用 512 字节扇区的镜像无法在这类存储上挂载启动分区。

!!! tip "厂商手册"

    界面的完整说明请参阅 [SpacemiT 刷机工具手册](https://www.spacemit.com/community/document/info?lang=en&nodepath=tools%2Fuser_guide%2Fflasher_user_guide.md)和 [Firefly AIBOX-K3 固件升级指南](https://community.t-firefly.com/en/docs/products/computers/AIBOX-K3/upgrade-firmware)。

---

**上一篇：**[选择 Armbian 镜像](choosing-an-image.md)

**下一篇：**[首次启动与登录](first-boot-and-login.md)

返回[入门指南](index.md)概览。
