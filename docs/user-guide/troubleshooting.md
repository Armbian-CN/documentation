---
seo_title: "Armbian 故障排除：启动、电源和 SD 卡问题"
description: "面向 Armbian 单板计算机的硬件故障排查指南，涵盖电源或 SD 卡导致的启动失败、卡死、崩溃和 USB 问题。"
---

# 硬件故障排查指南 { #hardware-troubleshooting-guide }

快速排查视频：
<iframe width="560" height="315" src="https://www.youtube.com/embed/UpVMO7gbnYM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>

如果遇到以下任一问题：

- 开发板无法启动
- 开发板随机卡死、崩溃或重启，或在接入 USB 设备时出现这些问题
- 无法识别接入的 USB 设备，`lsusb` 输出中没有列出该设备
- 首次启动时修改 root 密码失败，提示 `Authentication token manipulation error`
- 文件系统只读，导致软件包无法安装或更新

如果使用的是 Armbian 稳定版镜像，应优先排查两类常见故障：**供电问题**和 **SD 卡问题**。

排查时请注意：

- 「电源没问题」「昨天还能用」「接其他设备能用」都不足以排除供电故障。
- 「SD 卡没问题」「昨天还能用」「换一台设备就能用」都不足以排除存储故障。
- 欠压也会引起文件系统损坏和数据丢失等看似与 SD 卡有关的问题，因此应先检查供电。


## 供电注意事项 { #powering-notes }

- 大多数开发板即使装有 PMIC（电源管理集成电路），也没有能在欠压时避免运行不稳定的保护措施。
- 应关注实际到达板载稳压器的电压。线缆和连接器会使它低于电源的输出电压。
- 即使未接 USB 等外设，不同开发板的峰值电流也可能相差很大，例如 H3 版 Orange Pi PC 在 5 V 下约为 0.9 A，RK3288 版 Tinkerboard 在 5 V 下约为 1.7 A。
- 根据欧姆定律，线缆和连接器电阻造成的压降与电流成正比，因此问题常出现在 CPU 负载上升或外设启动的电流峰值期间，例如硬盘开始转动时。


### 电源 { #power-supply }

- 廉价手机充电器可能无法达到标称电流，尤其是在长时间运行时。
- 有些廉价充电器缺少良好的反馈稳压，输出电压可能随负载变化。
- 电源会随时间老化，全天候运行时尤其明显。
- 输出滤波电容老化等问题可能产生非线性电压波形，即使用万用表也不一定能诊断出来。


### 线缆 { #cable }

- 线缆越长、导线越细，电阻就越大，带负载时的压降也越大。
- 外观粗壮的线缆内部也可能使用细导线，判断时不能只看外径。


### 连接器 { #connector }

- MicroUSB 连接器的额定最大电流为 1.8 A，但实际使用中未必能达到。即使短时超过这一电流，也可能使电压降到 USB 规范允许的范围以下。
- 多数开发板也可以通过 GPIO 引脚供电，绕过 MicroUSB 接口以改善稳定性。


## SD 卡 { #sd-card }

- SD 卡内置控制器，负责读、擦除、写入、磨损均衡，以及检测错误和损坏，但通常不提供 S.M.A.R.T. 一类的诊断协议。
- SD 卡会随时间老化，最终故障可能表现为部分或全部只读，也可能表现为无提示的数据损坏。


### SD 卡品牌 { #sd-card-brand }

- 根据价格和 Armbian 用户的性能测试，原文推荐 Samsung Evo、Samsung Evo Plus 和 SanDisk Ultra。
- 今后可能会补充其他可选型号。


### SD 卡容量和速度等级 { #sd-card-size-and-speed-class }

- 容量和速度等级不会直接决定可靠性。即使只用到卡的 10% 至 20%，较大的容量通常也意味着寿命内可写入更多数据。


### 测试 SD 卡 { #sd-card-testing }

- 市面上存在许多假卡，尤其应留意 eBay 和 Amazon Marketplace，信誉较好的零售商也可能受骗。
- 常见手法是修改低容量卡，使它显示为更大的容量。超出实际容量写入的文件会丢失或损坏。
- 建议对每张新卡都[使用 f3 测试实际容量](https://fight-flash-fraud.readthedocs.io/en/latest/usage.html)。


### 将镜像写入 SD 卡 { #writing-images-to-the-sd-card }

- 写入工具报告完成后，数据仍可能有错误。
- 每次写入后都应校验镜像。当前推荐使用写入后自动校验的 [Armbian Imager](../getting-started/writing-the-image.md#flash-to-sd-card)。英文原文在此以 balenaEtcher 为例，关于该工具的当前建议请参阅[写入镜像](../getting-started/writing-the-image.md#flash-to-sd-card)。
- 部分工具提供的「检查坏块」功能对 SD 卡通常帮助不大。
- _balenaEtcher_ 仅校验未扩容的初始镜像占用的 1 至 2 GB，不会检查整张 SD 卡。


## 网络 { #network }


### MAC 地址冲突 { #mac-address-conflicts }

如果遇到异常网络问题，特别是多台使用同一操作系统的开发板同时运行时，原因可能是没有实际的硬件 MAC 地址。操作系统通常尝试根据 CPUid 生成 MAC 地址，但有些 SoC 连 CPUid 也没有。

这时需要手动设置 MAC 地址。请根据系统和网络管理方式选择下列方法：

- 优先编辑 `/boot/armbianEnv.txt`，添加以下一行：

        ethaddr=XX:XX:XX:XX:XX:XX

该文件由 U-Boot 在早期启动阶段读取，但部分 U-Boot 版本不支持这个文件。

- 如果系统使用 **ifupdown**，可以编辑 `/etc/network/interfaces`，添加以下配置：

        auto eth0
        iface eth0 inet dhcp
            hwaddress ether XX:XX:XX:XX:XX:XX

- 如果以上方法无效，系统可能使用 **NetworkManager**。在默认目录 `/etc/NetworkManager/system-connections/` 中找到该有线连接对应的配置文件（例如 `Wired connection 1.nmconnection`），修改 `[ethernet]` 段的 `cloned-mac-address`。目录名区分大小写，参见 [NetworkManager 的 keyfile 文档](https://networkmanager.dev/docs/api/latest/nm-settings-keyfile.html)。

        [connection]
        id=Wired connection 1
        type=ethernet

        [ethernet]
        cloned-mac-address=XX:XX:XX:XX:XX:XX


## 视频输出 { #video }


### 4K 分辨率下无画面 { #no-screen-on-4k-resolution }

某些开发板与内核版本的组合不支持 4K，连接 4K 显示设备时可能黑屏。可以在不更换内核的情况下强制使用 1080p。在 `/boot/armbianEnv.txt` 中加入以下配置，然后重启：

    extraargs=video=HDMI-A-1:1920x1080@60

 - 某些应用（例如 _Retroarch_）仍可能尝试使用 4K。此时还需要在应用中将分辨率设为 1080p。

 - 无画面时，可以通过 SSH 登录开发板编辑文件，或在其他设备上挂载 SD 卡。


## 开发板配置 { #board-configuration }

- 某些开发板需要正确的设备树文件才能启动。具体要求请查看该板型的文档。


## 恢复 { #recovery }

上游文档估计，约 95% 的此类故障来自损坏或造假的 [SD 卡](#sd-card)，或者[供电不足](#power-supply)。尝试恢复之前，请先完成前面的检查。

以下方法大致按操作难度排列，请按顺序尝试。示例采用旧版开发板和系统环境，恢复前请核对板型、内核、分区及软件包版本。


### 进入 U-Boot 命令行 { #u-boot-shell-access }

系统损坏后，可以尝试使用串口适配器，或连接显示器和 USB 键盘，进入 U-Boot 命令行。

- 注意：部分 H3 开发板的 U-Boot 未启用 USB 支持。

上电或重启后，在 U-Boot 加载期间按键盘上的任意键，或从串口终端发送按键，以中断自动启动并进入命令提示符：

``` console
U-Boot SPL 2015.07-dirty (Oct 01 2015 - 15:05:21)
...
Hit any key to stop autoboot:  0
sunxi#
```

输入以下命令，必要时替换根设备路径。

- 注意：以下命令用于启动主线内核。如需启动旧版内核，请参阅设备的 `boot.cmd`。

使用串口时：

``` console
sunxi# setenv bootargs init=/bin/bash root=/dev/mmcblk0p1 rootwait console=ttyS0,115200
```

使用显示器时：

``` console
sunxi# setenv bootargs init=/bin/bash root=/dev/mmcblk0p1 rootwait console=tty1
```

然后运行：

``` console
sunxi# ext4load mmc 0 0x49000000 /boot/dtb/${fdtfile}
sunxi# ext4load mmc 0 0x46000000 /boot/zImage
sunxi# env set fdt_high ffffffff
sunxi# bootz 0x46000000 - 0x49000000
```

系统最终应进入 Bash：

``` console
root@host:/#
```

现在可以尝试修复系统。


### 替换 `/boot` { #replacing-boot }

如果系统无法启动，且不能通过上述方式进入 U-Boot，可将故障 SD 卡挂载到另一台基于 Debian 的 Linux 机器上。以下流程会重新安装内核和硬件配置，多数情况下可以使开发板恢复启动。

建议在挂载前先检查文件系统。将示例中的 `X` 和 `Y` 替换为实际设备和分区编号。如果不是闪存设备，设备路径也可能类似 `/dev/sdXY`。

``` console
/ # fsck /dev/mmcblkXpY -f
```
	
挂载 SD 卡：

``` console
/ # cd /mnt
/mnt # mkdir sdcard
/mnt # mount /dev/mmcblkXpY /mnt/sdcard
```

在其他位置创建临时目录（示例为 `~/tmp/recovery`），然后下载与开发板和当前系统匹配的 Linux 根文件系统、内核、固件和设备树软件包。

- 注意：以下示例仅适用于运行 **Ubuntu Focal**、**current** 主线内核和 **Armbian 20.08.13** 固件的 **Nanopi Neo 2**。请根据开发板名称、SoC 系列、内核和固件版本调整软件包名。

``` console
/mnt $ cd
~ $ mkdir -p tmp/recovery
~ $ cd tmp/recovery

(Root file system):
~/tmp/recovery $ wget https://apt.armbian.com/pool/main/l/linux-focal-root-current-nanopineo2/linux-focal-root-current-nanopineo2_20.08.13_arm64.deb

(Kernel):
~/tmp/recovery $ wget https://apt.armbian.com/pool/main/l/linux-5.8.16-sunxi64/linux-image-current-sunxi64_20.08.13_arm64.deb

(Firmware):
~/tmp/recovery $ wget https://apt.armbian.com/pool/main/a/armbian-firmware/armbian-firmware_20.08.13_all.deb

(Device Tree Binary (DTB)):
~/tmp/recovery $ wget https://apt.armbian.com/pool/main/l/linux-5.8.16-sunxi64/linux-dtb-current-sunxi64_20.08.13_arm64.deb
```

将所有 Debian 软件包（`.deb` 文件）解包到已挂载的 SD 卡：

``` console
~/tmp/recovery # for f in *.deb; do dpkg -x $f /mnt/sdcard; done
```

进入 `/mnt/sdcard/boot` 并创建符号链接：

``` console
~/tmp/recovery # cd /mnt/sdcard/boot
/mnt/sdcard/boot # ln -s vmlinuz-5.8.16-sunxi64 zImage
/mnt/sdcard/boot # ln -s uInitrd-5.8.16-sunxi64 uInitrd
/mnt/sdcard/boot # ln -s dtb-5.8.16 dtb
```

如果从很早的版本升级，可能还需要更新启动脚本。

- 注意：以下示例适用于 Allwinner 开发板。

- 注意：宿主机需要安装 `u-boot-tools` 软件包。

``` console
/mnt/sdcard/boot # wget https://raw.githubusercontent.com/armbian/build/master/config/bootscripts/boot-sunxi.cmd
/mnt/sdcard/boot # mv boot-sunxi.cmd boot.cmd
/mnt/sdcard/boot # mkimage -C none -A arm -T script -d boot.cmd boot.scr
```

卸载 SD 卡：

``` console
/mnt/sdcard/boot # cd /
/ # umount /mnt/sdcard
```

将 SD 卡装回开发板并上电。如果问题仍然存在，请查看串口输出。


### 写入引导加载程序 { #flashing-boot-loader }

有时需要在另一台 Linux 机器上写入引导加载程序。将装有 SD 卡的读卡器连接到这台机器，再执行以下操作：

``` console
/mnt $ cd
~ $ mkdir -p tmp/recovery
~ $ cd tmp/recovery
~ $ wget https://imola.armbian.com/apt/pool/main/l/linux-u-boot-nanopineo2-current/linux-u-boot-current-nanopineo2_20.08.13_arm64.deb
~ $ dpkg-deb -x linux-u-boot-current-nanopineo2_20.08.13_arm64.deb pack
~ $ source pack/usr/lib/u-boot/platform_install.sh
~ $ write_uboot_platform pack/usr/lib/linux-u-boot-nanopineo2-current /dev/XXX # replace XXX with the actual device /dev/sdb
```

将 SD 卡装回开发板并上电。如果问题仍然存在，请查看串口输出。
