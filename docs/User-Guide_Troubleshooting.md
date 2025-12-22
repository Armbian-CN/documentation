# 硬件故障排除指南

急救视频指南：
<iframe width="560" height="315" src="https://www.youtube.com/embed/UpVMO7gbnYM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>

如果您遇到以下至少一个问题：

- 开发板无法启动
- 开发板随机冻结、崩溃或重启，或在连接 USB 设备时
- 插入的 USB 设备未被检测到（未在 `lsusb` 输出中列出）
- 首次启动时更改 root 密码出错（身份验证令牌操作错误）
- 由于只读文件系统导致安装或更新软件包出错

并且您使用的是稳定的 Armbian 镜像，那么您很可能遇到两个常见问题之一 - **电源问题**或 **SD 卡问题**。

请注意

- _"我知道我的电源是好的"、"昨天还能用"、"它在其他设备上能用"_ 等**不是客观理由**来跳过电源相关诊断
- _"我知道我的 SD 卡是好的"、"昨天还能用"、"它在其他设备上能用"_ 等**不是客观理由**来跳过存储相关诊断
- 欠压可能导致与 SD 卡问题相关的症状，如文件系统损坏和数据丢失，因此必须首先检查电源


## 电源说明

- 大多数开发板，即使是配备 PMIC（电源管理集成电路）的开发板，也没有任何措施来应对可能导致不稳定的欠压
- 您的电源输出什么电压并不重要，重要的是到达板载电压调节器的电压
- 流行开发板的峰值功耗可能从 5V 时的 0.9A（基于 H3 的 Orange Pi PC）到 5V 时的 1.7A（基于 RK3288 的 Tinkerboard），两者都没有连接任何外围设备（如 USB 设备）
- 由于欧姆定律，由于电缆和连接器电阻导致的电压降将与电流成正比，因此在大多数情况下，问题会在由 CPU 负载或外围设备（如启动 HDD）引起的电流尖峰时出现


### 电源

- 便宜的手机充电器可能无法提供标签上列出的电流，尤其是在长时间使用的情况下
- 一些便宜的手机充电器没有基于反馈的稳定功能，因此输出电压可能会根据负载而变化
- 电源会随着时间的推移而退化（尤其是在 24/7 工作时）
- 由于非线性电压形式，即使使用万用表也无法诊断某些问题（如退化的输出滤波电容器）


### 电缆

- 电缆越长越细 - 其电阻越高 - 负载下的电压降越大
- 即使看起来粗的电缆内部也可能有细线，所以不要相信外部电缆直径


### 连接器

- MicroUSB 连接器的额定最大电流为 1.8A，但即使这个数字也无法保证。尝试通过更大的电流（即使是瞬间）可能导致电压降至 USB 规范以下
- 大多数开发板也可以通过 GPIO 引脚供电。这可用于绕过 microUSB 连接器，从而提高稳定性


## SD 卡

- SD 卡是一个复杂的存储设备，具有嵌入式控制器，可处理读取、擦除和写入操作、磨损均衡、错误和损坏检测，但它不提供任何诊断协议（如 S.M.A.R.T.）
- SD 卡会随着时间的推移而退化，并可能以不同方式最终失效 - 完全或部分变为只读，或导致静默数据损坏


### SD 卡品牌

- 根据当前价格和 Armbian 用户进行的性能测试，推荐使用 Samsung Evo、Samsung Evo Plus 和 Sandisk Ultra 卡
- 未来可能会在此页面上添加其他好的替代品


### SD 卡大小和速度等级

- SD 卡速度等级和大小不会直接影响可靠性，但更大的大小意味着写入的寿命数据量更大，即使您只使用卡空间的 10-20%


### SD 卡测试

- 周围有很多假冒 SD 卡。eBay 和 Amazon Marketplace 以销售假货而闻名，但有时即使是信誉良好的零售商也会被骗。
- 最常见的是，低容量卡会被重新编程以显示为更大的容量，但写入超出真实容量的任何文件都将丢失或损坏。
- 我们建议始终[使用 f3 测试每张新 SD 卡的容量](https://fight-flash-fraud.readthedocs.io/en/latest/usage.html)。


### 将镜像写入 SD 卡

- 如果您将镜像写入卡，并不意味着它已成功写入且没有任何错误
- 因此，始终在写入后使用某些工具（如 _balenaEtcher_）验证镜像，这是目前唯一流行的跨平台工具，在写入时进行强制验证（未来可能会在此页面上添加更轻量级的替代品）
- 某些工具中可用的"检查坏块"功能在处理 SD 卡时大多无用
- 请注意，_balenaEtcher_ 仅验证由初始未调整大小的镜像占用的 1-2GB，它不验证整个 SD 卡


## 网络


### MAC 地址冲突

如果您遇到奇怪的网络问题，特别是如果您运行多个具有相同操作系统的这些 SOC 开发板，那么问题可能源于没有真实的硬件 MAC 地址。操作系统尝试从 CPUid 生成硬件 MAC 地址，但如果该 SOC 也没有 CPUid 怎么办？

那么您必须手动完成。根据系统和网络安装，有几种可能性：

- 首选方法：更改 `/boot/armbianEnv.txt` 并添加一行：

        ethaddr=XX:XX:XX:XX:XX:XX

但该文件由 u-boot 解释，这在启动过程的早期发生，但并非每个 u-boot 都能读取该文件。

- 设置 mac 地址的下一个可能性是更改网络配置。在具有 **ifupdown** 的系统上，您可以通过更改 `/etc/network/interfaces` 来完成。添加这些行：

        auto eth0
        iface eth0 inet dhcp
            hwaddress ether XX:XX:XX:XX:XX:XX

- 如果上述方法不起作用，那么您的网络可能由 **Network-manager** 控制。在目录 `/etc/Networkmanager/system-connections` 中有一个文件 `Wired connection 1.nmconnection`。更改组 **[ethernet]** 的条目 _cloned-mac-address_：

        [connection]
        id=Wired connection 1
        type=ethernet

        [ethernet]
        cloned-mac-address=XX:XX:XX:XX:XX:XX


## 视频


### 4k 分辨率无屏幕

某些开发板/内核版本组合不支持 4k 分辨率。这可能导致在将开发板连接到 4k 分辨率设备时出现黑屏。在不更改内核的情况下解决此问题的变通方法是将视频模式强制为 1080p。将此指令添加到 `/boot/armbianEnv.txt` 并重启系统：

    extraargs=video=HDMI-A-1:1920x1080@60

 - 尽管有此配置，某些应用程序可能仍会尝试使用 4k 分辨率，例如：_Retroarch_。在这种情况下，您必须更改应用程序配置以使用 1080p 分辨率。

 - 要在没有视频的情况下编辑文件，您可以使用 ssh 连接到开发板。另一个选项是在另一个设备中挂载 sd 卡。


## 开发板配置

- 某些开发板需要设置正确的设备树文件，否则它们将无法启动。请查看开发板特定文档以获取详细信息。


## 恢复

在 95% 的情况下，要么是故障/欺诈/假冒的 [SD 卡](#sd-card)，要么是[电源不足](#power-supply)导致各种_无法工作_的问题！因此，请确保在继续之前检查了上述部分。

以下选项按（或多或少）递增的绝望级别呈现。但请保持信心！ :) 并按顺序进行。


### U-Boot Shell 访问

如果您破坏了系统，可以尝试通过这种方式进入。您必须到达 u-boot 命令提示符，使用串口适配器或显示器和 USB 键盘。

- 注意：u-boot 中的 USB 支持目前未在所有 H3 开发板上启用。

打开电源或重启后，当 u-boot 加载时，按键盘上的某个键（或通过终端发送一些按键）以中止默认启动序列并到达命令提示符：

``` console
U-Boot SPL 2015.07-dirty (Oct 01 2015 - 15:05:21)
...
Hit any key to stop autoboot:  0
sunxi#
```

输入以下命令，必要时替换根设备路径。

- 注意：这些用于使用主线内核启动；检查您设备的 `boot.cmd` 以获取与旧内核相关的命令。

对于串口：

``` console
sunxi# setenv bootargs init=/bin/bash root=/dev/mmcblk0p1 rootwait console=ttyS0,115200
```

对于显示器：

``` console
sunxi# setenv bootargs init=/bin/bash root=/dev/mmcblk0p1 rootwait console=tty1
```

然后：

``` console
sunxi# ext4load mmc 0 0x49000000 /boot/dtb/${fdtfile}
sunxi# ext4load mmc 0 0x46000000 /boot/zImage
sunxi# env set fdt_high ffffffff
sunxi# bootz 0x46000000 - 0x49000000
```

系统最终应启动到 bash shell：

``` console
root@host:/#
```

现在您可以尝试修复损坏的系统。


### 替换 /boot

当出现严重错误且您无法启动系统（并且无法通过上面概述的 u-boot 获得访问权限）时，这是继续的方法。您需要一些基于 Debian 的 Linux 机器，可以在其中挂载失败的 SD 卡。通过此过程，您将重新安装内核和硬件设置。在大多数情况下，这应该足以解除开发板的砖化。

建议在挂载之前进行文件系统检查。将下面的 `X` 和 `Y` 替换为您的设备和分区（如果不是基于闪存的设备，甚至可能是 `/dev/sdXY` 等）。

``` console
/ # fsck /dev/mmcblkXpY -f
```
	
挂载 SD 卡。

``` console
/ # cd /mnt
/mnt # mkdir sdcard
/mnt # mount /dev/mmcblkXpY /mnt/sdcard
```

在其他地方创建另一个临时目录（在我们的示例中为 `~/tmp/recovery`）并下载您开发板和当前使用的 OS 的 Linux root、内核、固件和 dtb 包。

- 注意：此示例仅适用于 **Nanopi Neo 2**，使用 **Ubuntu Focal**、**current** 内核（主线）和 **Armbian 20.08.13** 固件。根据您的设备名称、SOC 系列、内核和固件版本更改包名称！

``` console
/mnt $ cd
~ $ mkdir -p tmp/recovery
~ $ cd tmp/recovery

(根文件系统):
~/tmp/recovery $ wget https://apt.armbian.com/pool/main/l/linux-focal-root-current-nanopineo2/linux-focal-root-current-nanopineo2_20.08.13_arm64.deb

(内核):
~/tmp/recovery $ wget https://apt.armbian.com/pool/main/l/linux-5.8.16-sunxi64/linux-image-current-sunxi64_20.08.13_arm64.deb

(固件):
~/tmp/recovery $ wget https://apt.armbian.com/pool/main/a/armbian-firmware/armbian-firmware_20.08.13_all.deb

(设备树二进制文件 (DTB)):
~/tmp/recovery $ wget https://apt.armbian.com/pool/main/l/linux-5.8.16-sunxi64/linux-dtb-current-sunxi64_20.08.13_arm64.deb
```

将所有 Debian 包（`.deb` 文件）解压到挂载的 sd 卡。

``` console
~/tmp/recovery # for f in *.deb; do dpkg -x $f /mnt/sdcard; done
```

导航到 `/mnt/sdcard/boot` 并创建符号链接：

``` console
~/tmp/recovery # cd /mnt/sdcard/boot
/mnt/sdcard/boot # ln -s vmlinuz-5.8.16-sunxi64 zImage
/mnt/sdcard/boot # ln -s uInitrd-5.8.16-sunxi64 uInitrd
/mnt/sdcard/boot # ln -s dtb-5.8.16 dtb
```

如果您从某些非常旧的构建升级，您可能需要更新启动脚本。

- 注意：以下示例适用于 Allwinner 开发板。

- 注意：您需要在主机系统上安装 `u-boot-tools` 包。

``` console
/mnt/sdcard/boot # wget https://raw.githubusercontent.com/armbian/build/master/config/bootscripts/boot-sunxi.cmd
/mnt/sdcard/boot # mv boot-sunxi.cmd boot.cmd
/mnt/sdcard/boot # mkimage -C none -A arm -T script -d boot.cmd boot.scr
```

卸载 SD 卡。

``` console
/mnt/sdcard/boot # cd /
/ # umount /mnt/sdcard
```

将其移动到开发板并通电。如果问题仍然存在，请检查串口输出是否有错误。


### 烧录引导加载程序

有时我们需要从其他 Linux 系统烧录引导加载程序。连接带有 SD 卡的 SD 卡读卡器并按以下方式进行：

``` console
/mnt $ cd
~ $ mkdir -p tmp/recovery
~ $ cd tmp/recovery
~ $ wget https://imola.armbian.com/apt/pool/main/l/linux-u-boot-nanopineo2-current/linux-u-boot-current-nanopineo2_20.08.13_arm64.deb
~ $ dpkg-deb -x linux-u-boot-current-nanopineo2_20.08.13_arm64.deb pack
~ $ source pack/usr/lib/u-boot/platform_install.sh
~ $ write_uboot_platform pack/usr/lib/linux-u-boot-nanopineo2-current /dev/XXX # 将 XXX 替换为实际设备 /dev/sdb
```

将其移动到开发板并通电。如果问题仍然存在，请检查串口输出是否有错误。
