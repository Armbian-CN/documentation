# 高级功能和任务

虽然底层操作系统提供了进行自定义的工具和过程，但更改大多数设置的**首选方法**是使用随所有 Armbian 镜像一起提供的交互式 [_armbian-config_](User-Guide_Armbian-Config.md) 工具。它还提供了安装[预配置应用程序和高级服务](User-Guide_Armbian-Software.md)的方法。

通常，以下所有命令都需要提升权限，必须以 root 身份运行或使用 _sudo_ 命令作为前缀。


## 键盘布局

这通常由 [_armbian-config_](User-Guide_Armbian-Config/Localisation.md#change-keyboard-layout) 处理。对于某些特殊情况，也可以使用以下方式更改键盘布局：

```sh
dpkg-reconfigure keyboard-configuration
```

如果使用上一个命令无法获得所选标准，您可能还需要设置键映射配置。

```sh
# 检查实际的键映射配置
localectl status | grep -i keymap

# 设置所需的键映射配置。在下面的示例中，它被设置为 'br-abnt2'
localectl set-keymap br-abnt2
```


## 系统语言

这通常由 [_armbian-config_](User-Guide_Armbian-Config/Localisation.md#change-locales-reconfigure-the-language-and-character-set) 处理。如有必要，要使用系统工具处理，对于 [Debian](https://wiki.debian.org/ChangeLanguage) 运行：

```sh
dpkg-reconfigure locales
```

对于 [Ubuntu](https://help.ubuntu.com/community/Locale)

```sh
update-locale LANG=[options] && dpkg-reconfigure locales
```


## 控制台字体和代码页

```sh
dpkg-reconfigure console-setup
```


## 时区

这通常由 [_armbian-config_](User-Guide_Armbian-Config/Localisation.md#change-global-timezone) 处理。如有必要，也可以运行：

```sh
dpkg-reconfigure tzdata
```


## 默认音频输出

!!! note

    在 Debian 和 Ubuntu 的最新版本中，`pulseaudio` 已被 `pipewire` 取代。在这种情况下，以下建议将不起作用。

要使用 pulseaudio 检查可用的音频输出选项（"sinks"）：

```sh
pacmd list-sinks | less
```

默认 sink 将用星号 "\*" 标记。按 <kbd>q</kbd> 退出。

要定义新的默认音频输出：

```sh
pacmd set-default-sink <NAME-OF-DESIRED-OPTION>
```

HDMI 音频输出设备的名称可能会根据设备而变化。如果您不想处理不同的名称，可以运行：

```sh
pacmd set-default-sink $(pactl list short sinks | grep -i 'hdmi' | awk '{print $2}')
```

定义默认 sink 的命令不是持久的。要使其持久化，请将其添加到文件 `~/.bashrc` 中。


## 修复 SunXi/Allwinner SoC 的 HDMI 屏幕分辨率

在极少数情况下，某些 SunXi/Allwinner 开发板无法检测到 HDMI 的 Full-HD 支持，只能以 720p 启动。此问题现在应该已解决，以下步骤仅供参考，以防它仍然发生。
!!! tip "旧版本"

    使用您选择的编辑器（例如 `nano`）打开 `/boot/boot.cmd` 文件，并在内核命令行中添加或更改 [`disp.screen0_output_mode`](https://linux-sunxi.org/Display#HDMI) 选项。对于固定模式（例如 60 Hz 的 1280x720），将其设置为：

    ```sh
    disp.screen0_output_mode=1280x720p60
    ```

    然后运行

    ```sh
    mkimage -C none -A arm -T script -d /boot/boot.cmd /boot/boot.scr
    ```


## 在 X.Org 中启用自定义屏幕分辨率

有时，并非所有所需的分辨率都开箱即用。以下简短教程展示了如何启用自定义分辨率并将其添加到 X.Org 配置中。它基于用户 @maxlinux2000 的[此论坛帖子](https://forum.armbian.com/topic/10403-add-undetected-hdmi-resolution-to-x11xorg/)（谢谢！）。`xrandr` 和 `cvt` 命令必须在图形会话中作为当前用户执行，**不能**由 root 用户执行！

首先，找到匹配的 HDMI 输出（必须安装 `x11-xserver-utils` 软件包）：

```sh
xrandr --listmonitors
```

然后，计算 VESA CVT 模式行。以下命令为 1440x900 的自定义分辨率执行此操作。

```sh
cvt 1440 900
```

该命令将输出新的模式行。对于我们的示例，它可能如下所示：

```
# 1440x900 59.89 Hz (CVT 1.30MA) hsync: 55.93 kHz; pclk: 106.50 MHz
Modeline "1440x900_60.00"  106.50  1440 1528 1672 1904  900 903 909 934 -hsync +vsync )
```

然后可以直接使用新的模式行来创建和添加新模式，并启用它。以下命令将为输出设备 _HDMI-1_ 执行此操作。

```sh
xrandr --newmode "1440x900_60.00" 106.50 1440 1528 1672 1904 900 903 909 934 -hsync +vsync
xrandr --addmode HDMI-1 1440x900_60.00
xrandr --output HDMI-1 --mode 1440x900_60.00
```

如果运行良好，也可以将新模式添加到 `/etc/X11/xorg.conf.d/` 中的 X.Org 配置中，以使其永久可用/激活。否则，这些命令必须在每次重启后执行。要在启动设备后自动加载此分辨率，请将以下部分添加到例如 `/etc/X11/xorg.conf.d/40-monitor.conf`（如果文件不存在则创建）：

```
Section "Monitor"
	Identifier "HDMI-1"
	Modeline "1440x900_60.00" 106.50 1440 1528 1672 1904 900 903 909 934 -hsync +vsync
	Option "PreferredMode" "1440x900"
EndSection
```

重启后，图形会话应自动以所选分辨率显示。


## 更改 CPU 频率

<!--TODO: new boards? -->

!!! tip "旧版本"

    某些开发板允许通过编辑文件 `/etc/default/cpufrequtils` 并更改 **min_speed** 和/或 **max_speed** 变量来调整 CPU 速度。更改这些值需要重启 `cpufrequtils.service` 以激活新设置：

    ```sh
    systemctl restart cpufrequtils.service
    ```


## 专家级 Swap

默认情况下，Armbian 实现 ZRAM（不向"磁盘"写入任何内容，但在 RAM 中压缩内存页）。如果您经常遇到内存不足（OOM）错误，并且您的设备具有一些有能力的存储（例如安全连接的 NVMe 或 SATA SSD），您可能希望改用 ZSWAP。

检查您的内核是否启用了 zswap。如果是，以下命令

```sh
dmesg | grep zswap
```

应该返回一些输出。如果是这种情况，请以传统方式创建交换文件或交换分区：编辑 `/etc/default/armbian-zram-config`，使其读取 `SWAP=false`。重启，就完成了。

Zswap 的性能比并行使用 ZRAM 和"磁盘交换"的组合要好得多。


## 切换或降级内核

这通常由 [_armbian-config_](User-Guide_Armbian-Config/System.md#alternative-kernels) 处理。

```bash
armbian-config --cmd KER001
```

在极少数情况下，可能需要降级内核包，例如回退到以前的版本。

!!! danger

    软件包之间的版本依赖关系在尝试降级软件包时可能会产生严重冲突。如果您在这里强制任何操作，您可能会轻易破坏系统，使其无法修复。不要轻易使用该命令，最好询问两次。

```sh
apt install linux-image-current-rockchip64=25.5
```


## 构建无线驱动程序

项目提供的内核应包含驱动程序、模块和固件，以支持最常用的网络设备/适配器。如果您遇到必须构建自己的模块并加载它的情况，以下示例显示了通用过程，因为大多数模块遵循相同的结构和设置。但是，很少需要构建和加载所谓的"树外"内核模块，如本示例所示。即使我们在此处用作示例的模块也已被当前内核支持。

首先，构建模块始终需要安装内核头文件。可以使用以下命令安装正确版本：

```sh
armbian-config --cmd HEAD01
```

然后下载驱动程序的源代码。大多数驱动程序可能可以在 Git 仓库中找到，如我们的示例中所示。

```sh
git clone https://github.com/morrownr/8821au-20210708.git
cd 8821au-20210708
```

构建和安装说明通常可以在驱动程序的主页上或源代码中名为 `README.md` 的文件中找到。仔细阅读这些说明。通常，以下命令就足够了，并会产生如下所示的输出。

```sh
make
make install
```

??? "构建日志"

    ```text
    make ARCH=arm64 CROSS_COMPILE= -C /lib/modules/6.6.62-current-sunxi64/build M=/root/8821au-20210708  modules
    make[1]: Entering directory '/usr/src/linux-headers-6.6.62-current-sunxi64'
      CC [M]  /root/8821au-20210708/core/rtw_cmd.o
      CC [M]  /root/8821au-20210708/core/rtw_security.o
      CC [M]  /root/8821au-20210708/core/rtw_debug.o
      CC [M]  /root/8821au-20210708/core/rtw_io.o
      CC [M]  /root/8821au-20210708/core/rtw_ioctl_query.o
      CC [M]  /root/8821au-20210708/core/rtw_ioctl_set.o
      CC [M]  /root/8821au-20210708/core/rtw_ieee80211.o
      CC [M]  /root/8821au-20210708/core/rtw_mlme.o
      CC [M]  /root/8821au-20210708/core/rtw_mlme_ext.o
      ...
      [ 继续一段时间 ]
      ...
      LD [M]  /root/8821au-20210708/8821au.o
      MODPOST /root/8821au-20210708/Module.symvers
      CC [M]  /root/8821au-20210708/8821au.mod.o
      LD [M]  /root/8821au-20210708/8821au.ko
    make[1]: Leaving directory '/usr/src/linux-headers-6.6.62-current-sunxi64'
    ```

如果 make 成功，尝试加载驱动程序并检查 `dmesg` 输出。

```sh
insmod 8821au.ko
usbcore: registered new interface driver rtl8821au
```

如果一切成功，请插入 USB 无线适配器并继续进行[网络配置](User-Guide_Networking.md)。


## 切换启动输出

[启动参数](http://redsymbol.net/linux-kernel-boot-parameters/)直接在 `/boot/boot.cmd` 中编辑或更改（**不推荐**）或通过 `/boot/armbianEnv.txt` 中的变量：

```diff
- console=both
+ console=serial
```

要完全禁用控制台（也**不推荐**，仅作为示例），可以设置 `console=none`。

如果更改了 `boot.cmd`，要将其重新编译为 `boot.scr`：

```sh
mkimage -C none -A arm -T script -d /boot/boot.cmd /boot/boot.scr
```

然后重启。

imx6 开发板上的串口控制台是 `ttymxc0`（Hummingboard、Cubox-i）或 `ttymxc1`（Udoo）。


## 切换启动详细程度

<!-- TODO: Isn't this better suited for Troubleshooting; at least cross-link from there here -->

要更改启动详细程度，请修改 `/boot/armbianEnv.txt` 中的 `verbosity=` 行。值越低，详细程度越低。默认值为 `1`，最大值为 `7`。

!!! tip "旧版本"

    使用 Armbian 5.05 到 5.20 版本，您必须 touch 或删除 `/boot/.force-verbose` 以增加启动详细程度。


## 启用启动日志以供检查

如果您的 SBC 行为异常，第一步是检查电源和启动介质的完整性，如 [_故障排除_](User-Guide_Troubleshooting.md) 部分所述。另外，运行

```sh
armbianmonitor -c "$HOME"
```

然后查看您的内核日志。Armbian 还提供了一个工具，可以获取一些信息并将其粘贴到在线粘贴板服务。请将启动详细程度增加到最大级别（`verbosity=7`），如上所示，重启然后运行：

```sh
sudo armbianmonitor -u
```

然后将日志的 URL 复制并粘贴到[论坛、邮件等](index.md#where-to-find-additional-help)。


## APT 镜像选择

Armbian 有自己的 APT 仓库 `http://apt.armbian.com` 和用于 armbian 特定软件包的镜像。默认域是所有镜像的轮询。如果您在更新时遇到问题或速度较慢，您可能希望选择特定镜像。

首先，确保您已安装 `jq` 软件包：

```sh
apt install -y jq
```

要从我们的 `https://apt.armbian.com/mirrors` 端点以 JSON 格式获取可用镜像列表，请运行：

```bash
curl -s http://apt.armbian.com/mirrors | jq
```

您将看到类似于此的结果集（已缩短），按区域列出镜像：

```json
{
  "AS": [
    "http://mirror.twds.com.tw/armbian-apt/",
    "http://mirror.albony.in/armbian/",
    "http://jp.mirrors.naho.moe/armbian/",
    ...
  ],
  "EU": [
    "http://netcup-02.armbian.com/apt/",
    "http://fi.mirror.armbian.de/apt/",
    "http://armbian.nardol.ovh/apt/",
    ...
  ],
  "NA": [
    "http://mirrors.jevincanders.net/armbian/apt/"
  ],
  "OC": [
    "http://au.sbcmirror.org/armbian/apt/"
  ],
  "default": [
    "http://mirrors.jevincanders.net/armbian/apt/",
    "http://netcup-02.armbian.com/apt/",
    "http://fi.mirror.armbian.de/apt/",
    ...
  ]
}
```

选择一个镜像，编辑 `/etc/apt/sources.list.d/armbian.sources`，并将 URL `http(s)://apt.armbian.com` 替换为您首选的镜像。


## 安装 Docker

安装最小包...

```bash
armbian-config --CON001
```

...或功能完整的包。

```bash
armbian-config --CON002
```

要测试 Docker 是否正常工作：

<!-- TODO: Will the above have added the current user to the docker group? -->

```bash
docker run hello-world
```

如果您得到这种输出，则 Docker 安装成功：

```bash
Hello from Docker!
This message shows that your installation appears to be working correctly.
```
