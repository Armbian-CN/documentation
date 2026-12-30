---
seo_title: "Armbian 高级配置：键盘、区域设置和语言"
description: "通过 armbian-config 或 Debian、Ubuntu 的系统工具，更改 Armbian 单板计算机的键盘布局、系统语言与区域设置。"
---

# 高级配置与操作 { #advanced-features-and-tasks }

建议优先使用所有 Armbian 镜像都提供的交互式 [`armbian-config`](../config/index.md) 更改常用设置。它还可以安装[预配置的应用和高级服务](../software/index.md)。本页也介绍如何直接使用底层系统工具。

以下命令通常需要管理员权限。除非另有说明，请以 root 身份执行或在命令前加 `sudo`。


## 键盘布局 { #keyboard-layout }

通常通过 [`armbian-config`](../config/localisation.md#change-keyboard-layout) 设置。特殊情况下，也可运行：

```sh
dpkg-reconfigure keyboard-configuration
```

如果上一条命令没有提供所需的标准，可能还要设置控制台键盘映射。

```sh
# Check the actual keymap config
localectl status | grep -i keymap

# Set the desired keymap config. In the example below it is set to 'br-abnt2'
localectl set-keymap br-abnt2
```


## 系统语言 { #system-language }

通常通过 [`armbian-config`](../config/localisation.md#change-locales-reconfigure-the-language-and-character-set) 设置。如需使用系统工具，在 [Debian](https://wiki.debian.org/ChangeLanguage) 上运行：

```sh
dpkg-reconfigure locales
```

对于 [Ubuntu](https://help.ubuntu.com/community/Locale)，运行：

```sh
update-locale LANG=[options] && dpkg-reconfigure locales
```


## 控制台字体与代码页 { #console-font-and-codepage }

```sh
dpkg-reconfigure console-setup
```


## 时区 { #time-zone }

通常通过 [`armbian-config`](../config/localisation.md#change-global-timezone) 设置。如有需要，也可直接运行：

```sh
dpkg-reconfigure tzdata
```


## 默认音频输出 { #default-sound-output }

!!! note

    较新的 Debian 和 Ubuntu 版本已用 `pipewire` 取代 `pulseaudio`。以下操作用于 PulseAudio，在已切换到 PipeWire 的环境中不一定适用。

在 PulseAudio 下，运行以下命令查看可用音频输出（sink）：

```sh
pacmd list-sinks | less
```

默认输出会用星号（\*）标记。按 <kbd>q</kbd> 退出。

要设置新的默认音频输出：

```sh
pacmd set-default-sink <NAME-OF-DESIRED-OPTION>
```

HDMI 音频输出名称可能因设备而异。如果希望避免逐个匹配设备名称，可以运行：

```sh
pacmd set-default-sink $(pactl list short sinks | grep -i 'hdmi' | awk '{print $2}')
```

直接执行设置默认输出的命令不会永久生效。要在 Bash 会话中自动应用，可以把它加入 `~/.bashrc`。


## 修正 SunXi 或全志 SoC 的 HDMI 分辨率 { #fix-hdmi-screen-resolution-for-sunxiallwinner-soc }

少数 SunXi 或全志开发板过去可能无法识别 HDMI 的全高清模式，启动时只使用 720p。此问题通常已修复。以下仅供仍遇到该问题的用户参考。
!!! tip "旧版本"

    用编辑器（如 `nano`）打开 `/boot/boot.cmd`，在内核命令行添加或修改 [`disp.screen0_output_mode`](https://linux-sunxi.org/Display#HDMI)。若要固定为 1280×720、60 Hz，请设置为：

    ```sh
    disp.screen0_output_mode=1280x720p60
    ```

    然后运行：

    ```sh
    mkimage -C none -A arm -T script -d /boot/boot.cmd /boot/boot.scr
    ```


## 在 X.Org 中启用自定义分辨率 { #enable-a-custom-screen-resolution-within-xorg }

如果系统没有列出所需的分辨率，可以按下文添加自定义模式并写入 X.Org 配置。步骤基于 @maxlinux2000 的[论坛帖子](https://forum.armbian.com/topic/10403-add-undetected-hdmi-resolution-to-x11xorg/)。**请在当前用户的图形会话中执行 `xrandr` 和 `cvt`，不要以 root 身份运行。**

先找出对应的 HDMI 输出。需要安装 `x11-xserver-utils` 软件包：

```sh
xrandr --listmonitors
```

再计算 VESA CVT 模式行。以下以 1440×900 为例：

```sh
cvt 1440 900
```

命令会输出新的模式行，例如：

```
# 1440x900 59.89 Hz (CVT 1.30MA) hsync: 55.93 kHz; pclk: 106.50 MHz
Modeline "1440x900_60.00"  106.50  1440 1528 1672 1904  900 903 909 934 -hsync +vsync )
```

可以用这条模式行创建并添加新的显示模式，再启用它。下面的命令以输出设备 `HDMI-1` 为例。

```sh
xrandr --newmode "1440x900_60.00" 106.50 1440 1528 1672 1904 900 903 909 934 -hsync +vsync
xrandr --addmode HDMI-1 1440x900_60.00
xrandr --output HDMI-1 --mode 1440x900_60.00
```

测试正常后，可将新模式写入 `/etc/X11/xorg.conf.d/` 下的配置文件，让图形会话启动时自动启用。以下示例可写入 `/etc/X11/xorg.conf.d/40-monitor.conf`，文件不存在时可新建。如果没有写入配置，每次重启后都需要重新运行命令：

```
Section "Monitor"
	Identifier "HDMI-1"
	Modeline "1440x900_60.00" 106.50 1440 1528 1672 1904 900 903 909 934 -hsync +vsync
	Option "PreferredMode" "1440x900"
EndSection
```

重启后，图形会话应自动使用选定的分辨率。


## 调整 CPU 频率 { #alter-the-cpu-frequency }

<!--TODO: new boards? -->

!!! tip "旧版本"

    部分开发板可通过修改 `/etc/default/cpufrequtils` 中的 **min_speed** 或 **max_speed** 来调整 CPU 频率。修改后需重启 `cpufrequtils.service`：

    ```sh
    systemctl restart cpufrequtils.service
    ```


## 交换空间高级设置 { #swap-for-experts }

Armbian 默认使用 ZRAM，把交换页面压缩后留在内存，不写入磁盘。如果设备经常发生内存不足（OOM），并配有可靠连接的 NVMe 或 SATA SSD，可以考虑改用 zswap。

先检查内核是否提供 zswap。运行：

```sh
dmesg | grep zswap
```

如果命令有输出，按常规方法创建交换文件或交换分区，再修改 `/etc/default/armbian-zram-config`，设为 `SWAP=false`。重启后检查交换配置是否生效。

相比同时使用独立的 ZRAM 交换设备和磁盘交换，zswap 可把压缩内存用作磁盘交换的缓存。


## 切换或降级内核 { #switch-or-downgrade-kernels }

通常通过 [`armbian-config`](../config/kernel.md#alternative-kernels) 操作。

```bash
armbian-config --cmd KER001
```

少数情况下需要降级内核软件包，例如回退到之前正常工作的版本。

!!! danger

    降级软件包时，版本依赖可能发生严重冲突。强制安装有可能造成系统无法恢复。执行前请仔细核对依赖，并确认有可靠的备份和恢复方式。

```sh
apt install linux-image-current-rockchip64=25.5
```


## 构建无线网卡驱动 { #build-a-wireless-driver }

Armbian 内核通常提供常见网卡和 USB 无线适配器所需的驱动、模块和固件。确实需要自行构建并加载内核模块时，可参考下例。大多数模块的构建流程类似，但很少需要安装这样的树外模块；示例中的模块也已受当前内核支持。

构建模块前，需要安装与运行中内核相匹配的头文件：

```sh
armbian-config --cmd HEAD01
```

然后下载驱动源代码。很多驱动以 Git 仓库发布，例如：

```sh
git clone https://github.com/morrownr/8821au-20210708.git
cd 8821au-20210708
```

构建与安装说明通常在驱动主页或源码中的 `README.md` 中，请先阅读。下列命令是示例，输出见后：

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
      [ goes on for a while ]
      ...
      LD [M]  /root/8821au-20210708/8821au.o
      MODPOST /root/8821au-20210708/Module.symvers
      CC [M]  /root/8821au-20210708/8821au.mod.o
      LD [M]  /root/8821au-20210708/8821au.ko
    make[1]: Leaving directory '/usr/src/linux-headers-6.6.62-current-sunxi64'
    ```

如果构建成功，尝试加载驱动并查看 `dmesg` 输出。

```sh
insmod 8821au.ko
usbcore: registered new interface driver rtl8821au
```

正常后，插入 USB 无线适配器并继续[配置网络](networking.md)。


## 切换启动输出 { #toggle-boot-output }

[内核启动参数](http://redsymbol.net/linux-kernel-boot-parameters/)可以在 `/boot/boot.cmd` 中直接编辑（不推荐），也可通过 `/boot/armbianEnv.txt` 的变量设置：

```diff
- console=both
+ console=serial
```

如需完全关闭控制台，可以设为 `console=none`。此设置仅作示例，通常不建议关闭。

如果改动了 `boot.cmd`，请重新编译生成 `boot.scr`：

```sh
mkimage -C none -A arm -T script -d /boot/boot.cmd /boot/boot.scr
```

然后重新启动。

i.MX6 开发板的串口控制台为 `ttymxc0`（Hummingboard、Cubox-i）或 `ttymxc1`（Udoo）。


## 调整启动日志详细程度 { #toggle-boot-verbosity }

<!-- TODO: Isn't this better suited for Troubleshooting; at least cross-link from there here -->

修改 `/boot/armbianEnv.txt` 的 `verbosity=` 设置。数值越低，信息越少，默认值为 `1`，最大值为 `7`。

!!! tip "旧版本"

    在 Armbian 5.05 至 5.20 中，通过创建或删除 `/boot/.force-verbose` 调整启动日志详细程度。


## 收集启动日志 { #enable-boot-logs-for-inspection }

单板计算机运行异常时，先按[故障排除与恢复](troubleshooting.md)检查供电和启动介质，再运行：

```sh
armbianmonitor -c "$HOME"
```

然后查看内核日志。Armbian 也提供收集信息并上传到在线粘贴服务的工具。先按上一节将详细程度提升到 `verbosity=7`，重启后运行：

```sh
sudo armbianmonitor -u
```

复制日志链接并通过[论坛、邮件等渠道](../index.md#where-to-find-additional-help)提供。


## 选择 APT 镜像站 { #apt-mirror-selection }

Armbian 的 APT 软件包仓库为 `http://apt.armbian.com`，并设有多个镜像站。默认域名会轮询这些镜像站。如果更新出错或速度过慢，可以改用某个镜像站。

首先确认系统已安装 `jq`：

```sh
apt install -y jq
```

要从 `https://apt.armbian.com/mirrors` 获取 JSON 格式的可用镜像站列表，请运行：

```bash
curl -s http://apt.armbian.com/mirrors | jq
```

下面是缩短后的示例输出，镜像站按地区列出：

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

选好镜像站后，编辑 `/etc/apt/sources.list.d/armbian.sources`，将 `http(s)://apt.armbian.com` 替换为选定的地址。


## 安装 Docker { #install-docker }

可以安装精简软件包：

```bash
armbian-config --CON001
```

也可以安装功能完整的软件包：

```bash
armbian-config --CON002
```

用下列命令测试 Docker 是否正常工作：

<!-- TODO: Will the above have added the current user to the docker group? -->

```bash
docker run hello-world
```

如果输出类似下面的内容，表示 Docker 已成功安装：

```bash
Hello from Docker!
This message shows that your installation appears to be working correctly.
```
