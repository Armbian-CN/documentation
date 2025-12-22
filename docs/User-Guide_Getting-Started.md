# Armbian 入门指南

在开始之前，请确保您拥有：

- 根据开发板制造商要求的合适电源 <!-- TODO: link to power issues -->
- 可靠的 SD 卡（强烈建议至少为 'Class 10' 和 'A1' 等级）

您还需要一个现有的操作系统和 SD 卡写入工具。我们建议使用 [USBImager](https://gitlab.com/bztsrc/usbimager)，因为它可以验证写入的数据，**避免 SD 卡内容损坏**。


!!! warning

    请确保您使用**优质、可靠且快速**的 SD 卡。如果您遇到启动或稳定性问题，在超过 95% 的情况下，这些问题要么是由**电源不足**引起的，要么与 SD 卡有关。这可能是由于卡质量差、读卡器故障、烧录镜像时出错、卡启动速度太慢等原因。Armbian 无法在不可靠的硬件上运行。

    如果您遇到问题，必须使用 [F3](https://fight-flash-fraud.readthedocs.io/en/stable/) 或 [H2testw](https://www.heise.de/download/product/h2testw-50539) 检查您的 SD 卡。由于[假冒 SD 卡](https://www.happybison.com/reviews/how-to-check-and-spot-fake-micro-sd-card-8/)仍然是一个问题，我们也强烈建议在购买后立即使用这些工具检查您的卡。

    大多数 SD 卡仅针对顺序读写进行了优化，这在数码相机中很常见。这就是*速度等级*的含义。SD 协会定义了[*应用性能等级*](https://www.sdcard.org/developers/overview/application/index.html)作为随机 IO 性能的标准。

    |应用性能等级|图标|最小随机读取|最小随机写入|最小持续（顺序写入）|
    |---|---|---|---|---|
    |Class 1 (A1)|![a1-logo](https://raw.githubusercontent.com/armbian/documentation/master/docs/images/a1-logo.png)|1500 4k IOPS|500 4k IOPS|10MBytes/sec|
    |Class 2 (A2)|![a2-logo](https://raw.githubusercontent.com/armbian/documentation/master/docs/images/a2-logo.png)|4000 4k IOPS|2000 4k IOPS|10MBytes/sec|

    我们建议使用至少为 A1 等级且至少满足速度等级 C10 或更高（U1/U3 等）的 SD 卡。例如：

    ![a1-16gb-card](https://raw.githubusercontent.com/armbian/documentation/master/docs/images/sandisk-ultra-a1.png) ![a1-32gb-card](https://raw.githubusercontent.com/armbian/documentation/master/docs/images/sandisk-extremepro-a1.png) ![a2-64gb-card](https://raw.githubusercontent.com/armbian/documentation/master/docs/images/sandisk-extreme-a2.png)

    如果您选择了之前使用过的 SD 卡，请考虑在将 Armbian 烧录到卡上之前，使用 [SD Formatter](https://www.sdcard.org/downloads/formatter/) 将其重置为"出厂默认"性能（[论坛说明](https://forum.armbian.com/topic/3776-the-partition-is-not-resized-to-full-sd-card-size/&do=findComment&comment=27413)）。有关['出厂默认' SD 卡性能](https://forum.armbian.com/topic/954-sd-card-performance/page/3/&tab=comments#comment-49811)的详细信息。


!!! tip "新用户"

    一些用户可能会发现跟随这个视频教程更容易。

    <iframe width="607" height="342" src="https://www.youtube.com/embed/hFrdyLc4g50" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

    不过，有一些建议。该视频是几年前创建的。因此，您可能会发现该视频与我们当前网站之间的差异。因此，如有疑问，在观看视频时也请遵循下面的章节。


## 下载镜像

如果您的硬件[受支持](index.md#which-hardware-is-supported)，您必须为您的开发板下载镜像。我们所有的系统镜像都可以在 <https://www.armbian.com/download/> 或我们的[多个镜像站点](Mirrors.md)之一找到。您会发现有不同类型的镜像，使用 Debian GNU/Linux 或 Ubuntu 作为其基础操作系统。

<!-- TODO: add some information about using the user interface on the site -->


### Debian 或 Ubuntu

如果您没有特殊偏好或要求，我们建议使用基于 Ubuntu 的 Armbian 镜像。


### Minimal、Server 或 Desktop

对于每个开发板，我们通常提供以下类型的镜像：

- **Minimal** - 轻量级 CLI，仅包含最少的包，无图形用户环境
- **Server** - 服务器变体，预装标准实用程序，无图形用户环境
- **Desktop** - 功能完整的桌面镜像

由于硬件限制，某些开发板我们仅提供 minimal 镜像。


### Vendor、Current、Edge 或 Legacy

在某些情况下，我们提供具有不同固件的镜像。它们在硬件支持级别上有所不同，可以分类如下：

- **vendor** 包含供应商提供的内核，通常具有最佳的硬件支持，但软件包版本可能过时，包含较少的通用修复 <!-- TODO: phrasing -->
- **current** 遵循最新的 [Linux 主线 LTS 内核](https://www.kernel.org/category/releases.html)，在大多数情况下是_最佳选择_。

仅在提供以下镜像时，或如果您想参与测试时使用：

- **edge** 顾名思义，是最前沿的新版本/开发版/最新稳定版。它仅经过自动测试，可能随时出现问题，仅推荐给有经验的用户使用。
- **legacy** 是旧的稳定 current 内核。如果 _current_ 不可用或某些功能无法正常工作，请使用它。

但是，内核支持级别始终取决于开发板系列。如果在您的特定情况下某些功能无法正常工作，您可以随时尝试包含另一个内核的镜像，或使用 [armbian-config](User-Guide_Armbian-Config.md) 更改内核。


### 滚动发布

<!-- TODO: this might be too much here; explanation could go into development docs, or appendix maybe?? -->

滚动发布适合想要最新软件包并具有修复错误更新可能造成的损害技能的 Linux 爱好者。如果您在生产环境中需要稳定性或作为新手用户希望减少麻烦，请跳过滚动发布。它们不适合作为支持质量级别！

``` mermaid
graph LR
  A[Hardware] --> B{Armbian kernel};
  B -->|legacy| C["rolling release"];
  B -->|vendor| C["rolling release"];
  B -->|current| C["rolling release"];
  B -->|edge| C["rolling release"];
  B -->|legacy| X["point release"];
  B -->|vendor| X["point release"];
  B -->|current| X["point release"];
  B -->|edge| X["point release"];


  C ---->|minimal| E[Debian or Ubuntu];
  C ---->|server| F[Debian or Ubuntu];
  C ---->|desktop| G[Debian or Ubuntu];

  X ---->|minimal| E[Debian or Ubuntu];
  X ---->|server| F[Debian or Ubuntu];
  X ---->|desktop| G[Debian or Ubuntu];
```

!!! danger

    **不要在生产环境中使用**滚动发布或 edge 镜像。它们的目的是测试并向开发者提供建设性的[反馈](https://forum.armbian.com/forum/4-development/)。


### 下载和验证

确定所需的镜像后，每个镜像的下载包含三个单独的文件：

- **.xz** 压缩镜像文件
- **.sha 文件**用于下载验证（可选）
- **.asc 文件**用于镜像认证（可选）

下载这些文件后，我们建议检查压缩镜像文件的完整性和真实性。

!!! question "如何检查下载完整性？"

    由于下载可能会损坏，我们为每个镜像发布了校验和/哈希值。您可以将镜像的 SHA-256 哈希值与 `.sha` 文件中包含的哈希值进行比较。

    在 Windows 上，您可以下载并使用 [QuickHash GUI](https://www.quickhash-gui.org/download/quickhash-v3-1-0-windows/) 并按照 GUI 中的说明操作。Linux 和 macOS 用户可以在包含压缩镜像和校验和文件的目录中简单地执行：

    ```sh
    sha256sum -c Armbian_25.2.1_Bananapicm4io_bookworm_current_6.12.13_minimal.img.xz.sha
    ```

    如果输出如下所示，则完整性已验证：

    ```sh
    Armbian_25.2.1_Bananapicm4io_bookworm_current_6.12.13_minimal.img.xz: OK
    ```

!!! question "如何检查下载真实性？"

    我们所有的镜像都经过数字签名。因此可以检查它们的真实性。Linux 和 macOS 用户可能需要先安装所需的工具：对于 Debian/Ubuntu，可以通过 `sudo apt-get install gnupg ` 完成，对于 macOS 使用 `brew install gnupg `。Windows 用户可以[从此处安装 GnuPG](https://gnupg.org/download/)。要检查真实性，您需要用于签名镜像的公钥。可以从密钥服务器或 Debian/Ubuntu 软件包仓库检索此密钥（此步骤只需执行一次）：

    ```sh
    # 从密钥服务器下载公钥
    gpg --keyserver hkp://keyserver.ubuntu.com --recv-key DF00FAF1C577104B50BF1D0093D6889F9F0E78D5
    gpg --keyserver hkp://keyserver.ubuntu.com --recv-key 8CFA83D13EB2181EEF5843E41EB30FAF236099FE
    # 或从仓库服务器
    wget -O- https://apt.armbian.com/armbian.key | gpg --import -
    ```

    要执行验证，请运行下面显示的命令。

    ```sh
    gpg --verify Armbian_25.2.1_Bananapicm4io_bookworm_current_6.12.13_minimal.img.xz.asc
    ```

    虽然输出可能因 GnuPG 版本而异，但应该产生类似于下面的响应。可以安全地忽略消息 `WARNING: This key is not certified with a trusted signature!`。

    ```sh
    gpg: Signature made Thu Feb 13 11:53:18 2025 CET
    gpg:                using RSA key DF00FAF1C577104B50BF1D0093D6889F9F0E78D5
    gpg: Good signature from "Igor Pecovnik <igor@++++++++++++.com>" [unknown]
    gpg:                 aka "Igor Pecovnik (Ljubljana, Slovenia) <igor.++++++++++++@gmail.com>" [unknown]
    gpg: WARNING: This key is not certified with a trusted signature!
    gpg:          There is no indication that the signature belongs to the owner.
    Primary key fingerprint: DF00 FAF1 C577 104B 50BF  1D00 93D6 889F 9F0E 78D5
    ```

    如果出现问题，输出将如下所示：

    ```sh
    gpg: Signature made Thu Feb 13 11:53:18 2025 CET
    gpg:                using RSA key DF00FAF1C577104B50BF1D0093D6889F9F0E78D5
    gpg: BAD signature from "Igor Pecovnik <igor@++++++++++++>" [unknown]
    ```


## 部署镜像

有多种方法可以将镜像部署到您的开发板。最简单和最常见的选项是将 Armbian 镜像写入您的 SD 卡。

### 烧录到 SD 卡

使用 [USBImager](https://gitlab.com/bztsrc/usbimager) 等工具将 **.xz 压缩镜像**写入您的** micro-SD 卡**或** USB 驱动器**（如果支持从它启动）。与其他工具不同，它可以验证写入的数据，**避免 SD 卡内容损坏**。

!!! warning "其他工具"

    我们知道有许多程序可用于此步骤。**但是**，它们通常无法验证写入的数据以捕获坏卡、故障读卡器、写入镜像时的问题等。此类问题已导致太多错误报告。因此，请遵循我们的建议，不要使用其他工具，特别是如果您是新手用户。

    由于已知问题，[balenaEtcher](https://www.balena.io/etcher/) 目前不再推荐作为替代方案。


### 烧录到内部存储器

烧录到内部存储器允许您直接将 Armbian 镜像写入设备的内置存储。此过程完全替换现有系统并擦除目标驱动器上的所有当前数据。请谨慎使用，因为一旦开始，操作无法撤销。

#### Rockchip

当 Rockchip 设备进入 **Maskrom 模式**时，您可以使用 `rkdeveloptool` 通过 USB 直接将镜像烧录到其内部存储（**eMMC**、**UFS** 或 **SPI**）。

=== "Debian"

    安装 `rkdeveloptool` 的要求

    ``` bash
    sudo apt-get update
    sudo apt-get install -y build-essential git wget
    sudo apt-get install -y libudev-dev libusb-1.0-0-dev dh-autoreconf pkg-config libusb-1.0
    ```

    下载并编译 `rkdeveloptool`

    ``` bash
    git clone https://github.com/rockchip-linux/rkdeveloptool
    cd rkdeveloptool
    autoreconf -i
    ./configure
    make -j $(nproc)
    ```

    可选：系统范围内安装 `rkdeveloptool`：

    ``` bash
    sudo cp rkdeveloptool /usr/local/sbin/
    ```

=== "MacOS"

    首先确保您已安装 [brew](https://brew.sh)。然后您可以运行以下命令来安装 rkdeveloptool：

    安装要求

    ``` bash
    brew install automake autoconf libusb pkg-config git wget
    ```

    下载并编译 `rkdeveloptool`

    ``` bash
    git clone https://github.com/rockchip-linux/rkdeveloptool
    cd rkdeveloptool
    autoreconf -i
    ./configure
    make -j $(nproc)
    ```

    可选：系统范围内安装 `rkdeveloptool`：

    ``` bash
    cp rkdeveloptool /opt/homebrew/bin/
    ```

1. 连接开发板并将其启动到 Maskrom 模式。通常在启动时有一个按钮需要按住 5 秒，否则请查看制造商网站。
2. 运行 `rkdeveloptool ld` 列出所有连接的设备
3. 解压您的镜像 `unxz Armbian-YourBoard.img.xz`
4. 通过 `rkdeveloptool db RK3XXX_loader.bin` 烧录 RK3XXX_loader.bin（检查您的 SoC），db 代表下载引导
5. 通过 `rkdeveloptool ef` 擦除当前存储介质（通常是 EMMC），ef 代表擦除闪存
6. 现在您可以使用 `sudo rkdeveloptool wl 0 Armbian-YourBoard.img` 烧录解压的镜像（确保文件以 **.img** 结尾）
7. 使用 `sudo rkdeveloptool rd` 重启您的开发板，rd 代表（电源）重置设备

## 首次启动

如果您使用了 SD 卡，请将其插入插槽并为开发板通电。对于最便宜的开发板，使用 class 10 SD 卡时，首次启动（使用 DHCP）可能需要长达两分钟。


## 首次登录

如果您通过 HDMI 连接了显示器或连接到串口控制台，首次启动将自动登录。对于 SSH，您需要以 **root** 身份登录并使用密码 **1234**。如果您需要查找开发板的 IP 地址，可以使用[此工具](https://angryip.org/)。

登录后，系统将提示您更改默认密码。然后系统会要求您创建一个具有 sudo 权限的普通用户帐户。请注意，在此阶段，键盘使用 QWERTY 布局。如果您没有有线网络连接且检测到无线适配器，系统将提示您连接。

    欢迎使用 Armbian！

    文档：https://docs.armbian.com/ | 社区支持：https://forum.armbian.com/

    IP 地址：网络连接超时！

    创建 root 密码：********
    重复 root 密码：********

    Shell: BASH

    正在创建新用户帐户。按 <Ctrl-C> 中止

    请提供用户名（例如您的名字）：jane
    创建用户 (Jane) 密码：********
    重复用户 (Jane) 密码：********

    请提供您的真实姓名：Jane

    亲爱的 Jane，您的帐户 jane 已创建并已启用 sudo。
    请从现在开始使用此帐户进行日常工作。

    未检测到互联网连接。

    通过无线连接？[Y/n] y

    检测到多个无线适配器。选择主要适配器：

    1        wlx00e032cxxx94
    2        wlx60fb00yyyc4a

    输入无线适配器编号：1

    检测到的无线网络：

    1        NETWORK
    2        MY-WIFI
    3        Caatsanddogs

    输入 SSID 编号：3

    输入 MY-WIFI 的密码：password

    探测互联网连接 (9)

    检测到的时区：Europe/Ljubljana

    根据您的位置设置用户语言？[Y/n] y

    生成语言环境：sl_SI.UTF-8
    root@bananapim2pro:~#

???+ tip "自动配置"
    这些设置可以预加载，请参阅 [自动配置](User-Guide_Autoconfig.md)

<!-- TODO: it must be made clear that this just preps the SD card -->


## 初始步骤

您可以在将 Armbian Linux 安装到设备硬盘之前或之后对其进行自定义。在许多情况下，您可能希望应用一些基本自定义，例如调整键盘布局、时区等，以便在必要时可以再次使用同一张 SD 卡。或者您想要调整[系统或硬件配置](User-Guide_Armbian-Config.md)或[安装预配置的应用程序和高级服务](User-Guide_Armbian-Software.md)。

请注意，所有任务的典型工具是 [_armbian-config_](User-Guide_Armbian-Config.md)。[_高级配置_](User-Guide_Advanced-Configuration.md) 部分包含需要更深入理解操作系统的任务选择。


### 配置

典型任务包括例如：

-  设置默认语言和键盘布局
-  禁用或启用 root 登录和/或 SSH
-  处理和配置系统和固件升级
-  配置网络


### 软件标题

您也可以快速轻松地安装流行软件！它已准备就绪并针对 Armbian 进行了优化。以下是一些亮点：

-  桌面 - 安装桌面环境
-  Netconfig - 网络工具
-  DevTools - 开发工具
-  Benchy - 系统基准测试和诊断
-  容器 - 容器化和虚拟机
-  媒体 - 媒体服务器和编辑器
-  管理 - 远程管理工具


<!-- TODO:
      * first customize: armbian-config, install software -> show some examples
      * ...
      * then deploy to one or all systems to get the same installation with armbian-install (reboot and check if everything works)
      * how to test if everything is working well?
-->


## 安装

在此阶段，尚未将任何内容安装到开发板的内部驱动器上。使用安装程序，现在可以决定在哪里安装引导加载程序和系统的其余部分。安装程序支持各种组合，具体取决于板载 eMMC 和/或连接的 SATA、NVME 或 USB 存储的可用性。

!!! tip "Armbian 安装程序支持以下存储场景："

    * 从 SD 启动，系统在 SATA / USB 上
    * 从 eMMC / NAND 启动，系统在 eMMC/NAND 上
    * 从 eMMC / NAND 启动，系统在 SATA / USB / NVME 上
    * 从 SPI 启动 - 系统在 SATA、USB 或 NVMe 上
    * 在 SD/eMMC 上安装/更新引导加载程序
    * 在特殊 eMMC 分区上安装/更新引导加载程序
    * 在 SPI Flash 上安装/更新引导加载程序
    * 将系统安装到 UEFI 磁盘

<!-- TODO: give the user a sensible default -->

启动安装脚本，做出选择，然后按照说明操作：

    armbian-install

![Installer](https://www.armbian.com/wp-content/uploads/2016/12/nandsata.png)

决定选项后，您可以在以下文件系统之间进行选择：<!-- TODO: only for system? -->

* ext2,3,4
* btrfs

对于新手用户，合理的默认值是 `ext4`。

恭喜。您已成功将 Armbian 安装到您的开发板上！


## 更新系统

操作系统由两个必须单独更新的部分组成。


### 更新 Armbian OS

对于基础操作系统，使用 APT 包管理器保持软件包最新。

    apt update
    apt upgrade

**如果您使用旧的或便宜的 SD 卡和/或遇到重负载，更新过程可能需要相当长的时间。**

使用桌面的用户将找到允许在不使用命令行的情况下更新系统软件包的图形工具。

Armbian 提供固件包冻结功能，使您可以升级所有软件包**但**固件除外。这可以防止内核升级可能带来的功能回归的意外。要启用或禁用此功能，请在 [armbian-config](User-Guide_Armbian-Config.md) 中查找

    Enable Armbian kernel/firmware upgrades / Disable Armbian kernel upgrades

如果在此过程中升级了内核，系统将在下次登录时提示您重启。

<!-- TODO: maybe move this to advanced? Definitely not for novice users -->

!!! danger "升级 Armbian OS"

    当 Debian 或 Ubuntu 的新主要版本发布时，我们建议从全新镜像开始。虽然可以执行所谓的 _"dist-upgrade"_，但该过程主要属于底层 Debian 或 Ubuntu 用户空间领域。我们仅为 [armbian-config](User-Guide_Armbian-Config.md) 提供实验性的 `Distribution upgrades` 功能。

    用户空间发行版升级既未经过测试也不受支持。因此，如果出现问题，Armbian 无法提供任何支持。


### 更新引导加载程序

可以更新的第二部分是引导加载程序。

首先，按照上一节中的说明更新所有软件包。然后运行：

```bash
sudo armbian-install
```

并选择：

    在 SD/eMMC 上安装/更新引导加载程序


## 故障排除

如果您在本节提到的任何步骤中遇到问题，请首先查看我们的 [_故障排除和恢复_](User-Guide_Troubleshooting.md) 指南。

<!--
      * armbianmonitor
      * community / search forum || how to get help
      * FAQ (maybe feature is not developed)
-->

### 如何报告错误

如果您确定发现了错误，请填写我们的[错误报告表单](https://armbian.com/bugs/)并按照其说明收集必要的信息以及如何/在哪里提供这些信息，具体取决于问题类型。请理解，缺少这些基本诊断信息的报告可能会被忽略。
