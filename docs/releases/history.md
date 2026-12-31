---
title: Armbian 发布历史
description: "归档自原版 Armbian 变更日志，覆盖 25.x 以前的版本，从 2013 年的 v1.0 到 v24.11.1。"
---

# Armbian 发布历史 { #armbian-release-history }

这里收录 Armbian 25.x 之前的发布说明，归档自原版变更日志。25.x 及更新版本有各自的页面，可从[发布说明索引](index.md)访问。

提示：即使发布了新的小版本，也不一定会给所有开发板更新版本号。此类修复通常只涉及特定开发板或开发板系列。

## v24.11.1 (2024-11-28)

* `6.1-rkr3`:同步 FriendlyElec 来自供应商的 DT(常见,R6S,R6C,T6,CM3588)+添加 T6-LTS DT。 · 作者 @rpardini · https://github.com/armbian/linux-rockchip/pull/209
* Retro*CM5 设备的修补和新驱动程序集 · 作者 @ginkage · https://github.com/armbian/linux-rockchip/pull/267
* 添加标签“ not armbian-config ” bug · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/245
* 当工具运行过时的 BSP 包时添加警告 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/254
* 添加 BananaPi `BPI-M4-Zero` 更新、固定和 rev2 支持 · 作者 @pyavitz · https://github.com/armbian/build/pull/7317
* 新增 mekotronics r57 rk3576 开发板。 · 作者 @monkaBlyat · https://github.com/armbian/linux-rockchip/pull/257
* 添加 Cyber Aib RK3588 的社区支持 · 作者 @chainsx · https://github.com/armbian/build/pull/7404
* 添加 Rock5B+ 的社区支持 · 作者 @HeyMeco · https://github.com/armbian/build/pull/7445
* 在 About 应用程序中添加贡献信息并在退出时显示 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/189
* 添加专用的 CONTRIBUTION.md 并调整 README.md · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/220
* 为 armsom-sige7 开发板添加设备树覆盖文件，涉及两个 OV13850 c…（上游标题在此处截断）。 · 作者 @itlhd · https://github.com/armbian/linux-rockchip/pull/244
* 添加对 core3566 的支持。 · 作者 @btbxbob · https://github.com/armbian/build/pull/7018
* 为 xiaomi-elish 添加 hexagonrpc 服务。 · 作者 @amazingfate · https://github.com/armbian/build/pull/7394
* 添加 NanoPC T6 和 LTS 缺少的 udev 音频规则 · 作者 @SuperKali · https://github.com/armbian/build/pull/7323
* 添加 OVERLAYDIR 变量到散列计算机制 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7256
* 在 Youyeetoo R1 v3 上添加 USB 端口 · 作者 @SuperKali · https://github.com/armbian/linux-rockchip/pull/227
* 为 current 和 edge 内核添加 Youyeetoo R1 v3。 · 作者 @SuperKali · https://github.com/armbian/build/pull/7173
* 为 hdmirx 添加 itc 类型。 · 作者 @benhoff · https://github.com/armbian/linux-rockchip/pull/262
* 补充 MOTD 界面的细节修复。 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7306
* 在文件生成中添加 JSON 生成 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/194
* 在添加新功能时添加链接 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/257
* 在当前内核上添加缺失的 youyeetoo r1 节点 · 作者 @SuperKali · https://github.com/armbian/build/pull/7472
* 新增 armsom-cm5-io 开发板。 · 作者 @amazingfate · https://github.com/armbian/build/pull/7211
* 新增 armsom-cm5-rpi-cm4-io 开发板。 · 作者 @amazingfate · https://github.com/armbian/build/pull/7436
* 新增 armsom-sige3 开发板。 · 作者 @amazingfate · https://github.com/armbian/build/pull/7196
* 添加新开发板 orangepi5 最大值 · 作者 @amazingfate · https://github.com/armbian/build/pull/7262
* 添加新设备 OnePlus 8T · 作者 @amazingfate · https://github.com/armbian/build/pull/7386
* 添加 ok3568-c。 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/273
* 添加 Radxa E20C 板块 · 作者 @mattx433 · https://github.com/armbian/build/pull/7157
* 添加 Radxa Rock5B+ 设备树 · 作者 @HeyMeco · https://github.com/armbian/linux-rockchip/pull/277
* 在 Debian 包中添加仓库列表 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/261
* 在 Youyeetoo R1 v3 上为 hdmirx 控制器添加预留的默默尔节点 · 作者 @SuperKali · https://github.com/armbian/linux-rockchip/pull/241
* 添加软件包: Pi-hole DNS 阻断器 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/238
* 将 `sun50i-h616-light` dt 覆盖到 6.10 · 作者 @JohnTheCoolingFan · https://github.com/armbian/build/pull/7204
* 添加对更改/ 刷新 MAC 地址的支持 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/191
* 为 orangepi zero 和 orangepi zero 3 添加 dln2 支持。 · 作者 @MrSuicideParrot · https://github.com/armbian/build/pull/7336
* 添加对 NanoPi M6 的支持 · 作者 @efectn · https://github.com/armbian/build/pull/7341
* 在 RPi CM4 IO 上添加支持 Radxa CM5 · 作者 @AaronDewes · https://github.com/armbian/build/pull/7470
* 添加对 Retro Lite CM5 设备的支持 · 作者 @ginkage · https://github.com/armbian/linux-rockchip/pull/211
* 添加对 Webp 图像的支持并修正其路径 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/197
* 在 motd 上添加检查 wan 地址的超时 · 作者 @SuperKali · https://github.com/armbian/build/pull/7297
* add：-t"测试"和 -p"生产"选项 json 集合 · 作者 @Tearran · https://github.com/armbian/configng/pull/202
* 添加 TV 盒魔法 参见 C400+ Linux 支持 · 作者 @jomadeto · https://github.com/armbian/build/pull/7469
* 由于内核凸起而调整补丁 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7316
* 为 Youyeetoo R1 板将 KERNEL_TARGET_TEST 从边缘对齐到供应商 · 作者 @SuperKali · https://github.com/armbian/build/pull/7222
* arch：arm64：新增 armsom-sige3 开发板。 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/236
* arch：arm64 板:臂章 sige5 添加显示 10 显示 HD。 · 作者 @itlhd · https://github.com/armbian/linux-rockchip/pull/233
* arch：arm64：dts：添加开发板 orangepi5 最大值 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/240
* arch：arm64：dts：从臂章中删除 ufs 节点 cm5-io · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/278
* arch：arm64：dts：固定武器 sige1 自动卡靴 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/218
* arch：arm64：dts：armsom-sige1 的整齐微缩圆形 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/239
* arch：arm64：dts：armsom-sige7 的重修设备树 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/222
* arch：arm64：rockchip：对 rk3576 的 gpu 使用 panfrost 驱动程序 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/249
* arm64：dts：加入 DTS 网络 Aib RK3588 设备 · 作者 @chainsx · https://github.com/armbian/linux-rockchip/pull/268
* arm64：dts：DTS 用于 LuckfoxCore3566 · 作者 @buldo · https://github.com/armbian/linux-rockchip/pull/254
* arm64：dts：rk3566-orangepi-3b-v2.1：重修 USB 修正 · 作者 @dust-7 · https://github.com/armbian/linux-rockchip/pull/256
* arm64：dts：rk3568-mixtile-edge2：添加混合边缘 2 · 作者 @rpardini · https://github.com/armbian/linux-rockchip/pull/245
* arm64：dts：rk3588-blade3-v101-linux：修补 · 作者 @rpardini · https://github.com/armbian/linux-rockchip/pull/251
* arm64：dts：rock-3a：添加覆盖以启用 m.2 电子密钥插槽上的 sata · 作者 @pykpkg47 · https://github.com/armbian/linux-rockchip/pull/237
* arm64：dts：岩石 3a 添加 spi flash, 禁用 rk809 rtc 并启用 rockchip 加密设备 · 作者 @pykpkg47 · https://github.com/armbian/linux-rockchip/pull/235
* arm64：dts：rockchip：添加 armsom-aim7-io。 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/214
* arm64：dts：rockchip：添加 armsom-cm5-io。 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/215
* arm64：dts：rockchip：添加 armsom-sige5。 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/212
* arm64：dts：rockchip：添加橙派 3B v2.1 · 作者 @dust-7 · https://github.com/armbian/linux-rockchip/pull/234
* arm64：dts：rockchip：添加 radxa-e20c。 · 作者 @mattx433 · https://github.com/armbian/linux-rockchip/pull/231
* arm64：dts：rockchip：添加对 NanoPi M6 的支持 · 作者 @efectn · https://github.com/armbian/linux-rockchip/pull/258
* arm64：dts：rockchip：采用 Felliableec CM3588 NAS 的主线命名 · 作者 @ColorfulRhino · https://github.com/armbian/linux-rockchip/pull/220
* arm64：dts：rockchip：固定 gmac PHY 附加错误 ROCK Pi E · 作者 @RadxaNaoki · https://github.com/armbian/build/pull/7202
* arm64：rockchip：添加 YX35 LCD NanoPi M6 的叠加 · 作者 @efectn · https://github.com/armbian/linux-rockchip/pull/259
* armbian-bsp-cli-deb：修正 shell 检查断裂; 修正 #7303 · 作者 @rpardini · https://github.com/armbian/build/pull/7321
* armbian-firstrun：可选跳过 OpenSSH 主机密钥再生 · 作者 @davidandreoletti · https://github.com/armbian/build/pull/7216
* armbian-led-state：避免二进制参数, 其他小清理 · 作者 @paolosabatino · https://github.com/armbian/build/pull/7337
* armbianmonitor：使用 `--fail` 旗调用 `curl`, 因此服务器 400/500 错误实际上触发重试 · 作者 @rpardini · https://github.com/armbian/build/pull/7487
* 武器 cm5 rpi cm4 io · 作者 @itlhd · https://github.com/armbian/linux-rockchip/pull/281
* armsom-sige5：从最新的 SDK 更新 uboot · 作者 @amazingfate · https://github.com/armbian/build/pull/7132
* armsom-w3：修整 m.2 蓝牙 · 作者 @amazingfate · https://github.com/armbian/build/pull/7274
* avaota-a1：移动到 .csc 支持 · 作者 @chainsx · https://github.com/armbian/build/pull/7395
* BananaPi BPI-M4-Zero：修复 U-Boot 和 Linux 的 DTS/DTSI，并添加 Wi-Fi 与蓝牙设备树覆盖（`Fixup U-Boot and Linux DTS/DTSI and add WiFi / BT overlay`）。 · 作者 @pyavitz · https://github.com/armbian/build/pull/7332
* BananaPi BPI-M4-Zero：改进支持（`Improve support`）。 · 作者 @pyavitz · https://github.com/armbian/build/pull/7355
* BananaPi CM4：提高 SDIO Wi-Fi 速度（`improve SDIO WiFi speeds`）。 · 作者 @pyavitz · https://github.com/armbian/build/pull/7193
* Bananapi M2 Pro: 移动到最近的装靴器 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7491
* 开发板：NanoPC T6 & LTS - 从 2024.07 更新到 2024.10 主线 · 作者 @SuperKali · https://github.com/armbian/build/pull/7393
* 开发板：NanoPi R6C 和 R6S:从 2024.07 到 2024.10 的跳跃式 U-Boot。 · 作者 @ColorfulRhino · https://github.com/armbian/build/pull/7371
* 开发板：orangepi3b：固定 U-Boot `BOOTPATCHDIR` 并更新为 2024.10 · 作者 @ColorfulRhino · https://github.com/armbian/build/pull/7377
* bugie 的 vop2 rbga2101010 能力修补(6.1-rkr3 改编版)。 · 作者 @rpardini · https://github.com/armbian/linux-rockchip/pull/252
* bootscript：sunxi：添加 dtb 文件路径分析器 · 作者 @The-going · https://github.com/armbian/build/pull/7484
* BSP：以可能的升级信息扩展分发状态 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7303
* BSP：存储内核和内核测试目标定义 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7279
* BSP：将覆盖文件夹定义存储到/etc/armbian-release,用于 armbian-config · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7198
* 缺陷修复：从字符操作中添加缺少的字符 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/227
* 缺陷修复：BigTreeTech CB1 补丁和边缘 dts · 作者 @JohnTheCoolingFan · https://github.com/armbian/build/pull/7159
* 缺陷修复：补丁写作风格导致中断 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7417
* 缺陷修复：将仓库列表放入正确的文件夹 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/262
* 缺陷修复：解决 X96-mate 和 Orangepizero2 的装货机编译问题 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7281
* 缺陷修复：sunxi-6.6：固定不适用和再出口补丁,切换到 v6.6.54 · 作者 @The-going · https://github.com/armbian/build/pull/7358
* 缺陷修复：x96q 的 u-boot 更改打破了 Allwinner 的 uboot 编译 中的大部分。 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7280
* 缺陷修复：由于自动化,我们不能完全禁用桌面 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/232
* 缺陷修复：如果这些文件被删除,xradio 无线停止工作。 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7292
* [bug] 至少需要一个启用的子程序 · 作者 @Tearran · https://github.com/armbian/configng/pull/260
* 从 3.8.0 到 3.9.0 在 `lib/tools/shellfmt.sh` 的跳跃 mvdan/sh。 · 作者 @github-actions · https://github.com/armbian/build/pull/7255
* 从 3.9.0 到 3.10.0 在 `lib/tools/shellfmt.sh` 的跳跃 mvdan/sh。 · 作者 @github-actions · https://github.com/armbian/build/pull/7433
* 从 0.5.4 到 0.5.5 的泵式 pascalgn/size-label-action · 作者 @dependabot · https://github.com/armbian/configng/pull/209
* 弹出 Rockchip 32bitedge 内核到 6.11 · 作者 @paolosabatino · https://github.com/armbian/build/pull/7273
* 凸起 rockchip64 edge 内核到 v6.11 · 作者 @paolosabatino · https://github.com/armbian/build/pull/7278
* 将开发寄存器域名更改为 github.armbian.com · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7477
* 将开发寄存器域名更改为 github.armbian.com · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/258
* 更改拉取请求触发器, 以便按顺序恢复权限 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7421
* 更改为 armbian-config , 也出现在单位测试中 CI · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/186
* Cherryba M1:将遗留分支切换为 EDGE,以修复压缩断裂 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7236
* CI：改进拉取请求时的自动标签系统 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7409
* CM3588-NAS：通过采用内核 6.11 和 U-Bootv2024.10 的最新干线变化来完全实现主线。 · 作者 @ColorfulRhino · https://github.com/armbian/build/pull/7082
* compilation：armbian-kernel：更改内核 Qv6.12 的强制未压缩模块选项 · 作者 @ColorfulRhino · https://github.com/armbian/build/pull/7389
* 化妆错误修复 - 我们需要限制 grep 只匹配第一个字符 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7444
* Cosmetic：在错误问题模板中固定链接 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/223
* 界面细节 / UX: 显示 VENDORPRETTYNAME 而不是 VENDOR 。 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7261
* cyber-aib-rk3588：添加 edge 内核支持 · 作者 @chainsx · https://github.com/armbian/build/pull/7446
* Debian 桌面: 禁用 Pidgin 作为其破损。 可以保持这样。 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7384
* debsums：更改默认检查, 因为它在基数文件上会失败 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7301
* 一劳永逸地折旧的 `WIREGUARD` · 作者 @EvilOlaf · https://github.com/armbian/build/pull/7452
* desktop：amd64：移除 nvidia- drivers 强制 ppa (focal ) 吗 ? no thanks ? · 作者 @rpardini · https://github.com/armbian/build/pull/7168
* Desktop：Trixie 缺少两个软件包 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7305
* 禁用桌面,因为我们在构建时没有一致性 side · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/228
* 禁用发行升级, 因为它仍然相当脆弱 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/234
* distro-specific：systemd-resolved：不要强制用户使用 1.0.0.1 DNS 服务器 · 作者 @rpardini · https://github.com/armbian/build/pull/7166
* 文档 CI: 编组部件后再制作 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/211
* drm/panthor：限制 group_create 的高优先级 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/260
* dt_makefile_patcher：在文件名中用点修正 dtbs · 作者 @amazingfate · https://github.com/armbian/build/pull/7194
* dts：fxblox 删除 sd pwr gpio 并正确 bt 唤醒 gpio · 作者 @mahdichi · https://github.com/armbian/linux-rockchip/pull/286
* 动态文档( 软件) Finnal 草稿 · 作者 @Tearran · https://github.com/armbian/configng/pull/188
* 使武器上的 ap6275s bleutooth 能够使用 sige1 和 sige3 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/271
* 启用 edge 内核到 h96-tvbox-3566 TV- box · 作者 @hqnicolas · https://github.com/armbian/build/pull/7310
* 启用 RockPi S 的 hs200 模式, 将 CMA 设置为 16M · 作者 @paolosabatino · https://github.com/armbian/build/pull/7463
* 允许 ksmbd 在所有配置中保持一致 · 作者 @lpapadakos · https://github.com/armbian/build/pull/7171
* 启用 oras 拖动以使用系统代理 · 作者 @IsMrX · https://github.com/armbian/build/pull/7227
* 启用 rk3576 板的泛冻驱动程序 · 作者 @amazingfate · https://github.com/armbian/build/pull/7307
* 启用 bananapim7 的 pd 谈判支持 · 作者 @amazingfate · https://github.com/armbian/build/pull/7483
* 启用 opi3b v1.1 上的 wifi, 并配有 6.11 内核 · 作者 @amazingfate · https://github.com/armbian/build/pull/7406
* 添加软件标题的例子: Portainer · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/210
* 扩展带有页眉、页脚和图像的动态文档生成 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/196
* 第一个登录自动化 - 添加对 SSH 密钥下载的支持 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7396
* 修复并更新用于在 PR 上构建内核的 GitHub 动作工作流程 · 作者 @ColorfulRhino · https://github.com/armbian/linux-rockchip/pull/225
* 固定 : armsom-w3 屏幕和相机加载方法 · 作者 @as-jackson · https://github.com/armbian/linux-rockchip/pull/285
* 修复连接到 SSID 包含空间或逗号的 wifi 网络 · 作者 @viraniac · https://github.com/armbian/build/pull/7293
* NanoPC T6 装入耳机时修补错误 · 作者 @SuperKali · https://github.com/armbian/linux-rockchip/pull/253
* 修复：导出 memblock_free · 作者 @AaronDewes · https://github.com/armbian/linux-rockchip/pull/287
* 修复：将 rk3588-cyber-aib hdmi 修复 · 作者 @chainsx · https://github.com/armbian/linux-rockchip/pull/275
* 修正 HDMI 分辨率 · 作者 @efectn · https://github.com/armbian/linux-rockchip/pull/232
* 固定单元测试执行 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/187
* 修复错误的 ID 用于移植器和很少的界面细节修复 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/216
* 在 JSON 结构中修复缩写数 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/251
* 修复 `MINIMAL` 环境下的 `iostat` 错误。 · 作者 @EvilOlaf · https://github.com/armbian/build/pull/7454
* 修复 7210 问题, 修改扩展名的根设备 · 作者 @rvalle · https://github.com/armbian/build/pull/7217
* 修复降标文档生成 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/215
* 修复：module_option 用于 install_portainer.sh · 作者 @Tearran · https://github.com/armbian/configng/pull/218
* 在 /etc/crypttab 中修复分区根 UUID bug. 新选项: CRYPTROOT_MAPPER。 · 作者 @siis2992 · https://github.com/armbian/build/pull/7443
* 固定 PS4 控制器 LED 位于当前和边缘 rk3588 内核配置 · 作者 @monkaBlyat · https://github.com/armbian/build/pull/7138
* 修复轻微断裂的网络配置 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/249
* 用单位测试解决小问题 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/204
* 修复 `sun50i-h616-light` 设备树覆盖 · 作者 @JohnTheCoolingFan · https://github.com/armbian/build/pull/7183
* 修补类型:目录 QQ 类 · 作者 @dimitry-ishenko · https://github.com/armbian/configng/pull/246
* Framework：还原 ORAS 和设置工具升级 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7213
* fxblox-rk1：更新供应商版本 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7480
* 网关 GZ80x: 通过 pwr 按钮添加 dtsi 并取消支持 · 作者 @pyavitz · https://github.com/armbian/build/pull/7251
* 网关 GZ80x:`update to u-boot-v2024.07` · 作者 @pyavitz · https://github.com/armbian/build/pull/7328
* GHA 条件语法修饰 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7423
* GitHub 动作: 添加日志清除器, 调整名称, 固定批准时的标签。 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7434
* Git 中枢动作: 在重复单位测试中添加监视器一次并发布自动欢迎 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/229
* Giveaway：删除其它没有意义的标签 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7387
* Gnome 桌面: 添加 gvfs- backends 软件包, 仅此处缺失 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7373
* hack：trixie 已经丢失了 software-properties-common 包,所以所有 Debian 的释放都摆脱它 · 作者 @rpardini · https://github.com/armbian/build/pull/7464
* 改进 Armbian 欢迎 MOTD · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7155
* Armbian 用户空间服务的改进和错误修正 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/6840
* Improvement：更新 MOTD 以包含 IPv6 本地地址 · 作者 @SuperKali · https://github.com/armbian/build/pull/7315
* 改进包装工艺并更改名称为 armbian-config · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/182
* 安装 nc 到单元测试环境, 用于端口测试 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/200
* 安装传统网猫而非网猫 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/201
* 内置设备树质 Rockchip ,default-link-up 在 opi5plus 上修复 rtl8125 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/283
* 引入在打包前执行脚本的新参数 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/214
* 引入图灵 RK1 · 作者 @Joshua-Riek · https://github.com/armbian/build/pull/7228
* JetHome：更新 JetHub D2 支持 · 作者 @adeepn · https://github.com/armbian/build/pull/6928
* JSON 单位测试调整的清理 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/207
* KDE 钱包: 载有默认禁用的 KDE distro 的飞船 KDE 钱包 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7302
* 内核凸起: 调整破损的补丁 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7335
* 内核配置主机: 将内核配置重写为 ./compile rewrite-kernel-config · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7249
* kernel-debs：显示内核- dtb 树输出中的 dirs 3 级别, 因此显示复盖 · 作者 @rpardini · https://github.com/armbian/build/pull/7238
* kernel-dtb：复制 Dtb 二进制, 供开发板输出 · 作者 @rpardini · https://github.com/armbian/build/pull/7163
* 内核：mainline：将 v6.12-rc4 升级到 v6.12-rc7。 · 作者 @rpardini · https://github.com/armbian/build/pull/7466
* 让 rk35xx 和 rockchip-rk3588 家族为 legacy/vendor 分支使用相同的启动脚本 · 作者 @amazingfate · https://github.com/armbian/build/pull/7288
* 将默认标签限制为打开、重新打开和同步 PR · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7410
* linux-rk35xx-vendor：启用 `CONFIG_KPROBES`。 · 作者 @rpardini · https://github.com/armbian/build/pull/7162
* linux-rockchip-rk3588-6.11.config：启用 `CONFIG_INPUT_PWM_BEEPER=m`。 · 作者 @rpardini · https://github.com/armbian/build/pull/7167
* main-config：更新中国镜像地址 · 作者 @aiamadeus · https://github.com/armbian/build/pull/7420
* mainline-kernel：从 v6.11-rc4 到 v6.11-rc7 · 作者 @rpardini · https://github.com/armbian/build/pull/7239
* mainline-kernel：更新到 6.12-rc2 · 作者 @rpardini · https://github.com/armbian/build/pull/7366
* mainline-kernel：v6.11 已发布 · 作者 @rpardini · https://github.com/armbian/build/pull/7259
* MBa8MPxL：从 6.6.43 向 6.11.x 倾斜的当前内核 · 作者 @schmiedelm · https://github.com/armbian/build/pull/7400
* MBa8MPxL：更新到 v2.10 · 作者 @schmiedelm · https://github.com/armbian/build/pull/7147
* MBa8MPxL：使用 nxp WLAN/BT 固件, 清理板文件, 离开 WIP · 作者 @schmiedelm · https://github.com/armbian/build/pull/7324
* media：rockchip：hdmirx：添加 VIDIOC_G_PARM。 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/242
* mesa-vpu：不要在最小的图像上安装 mesa-vpu · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7331
* mesa-vpu：当上游发布新 conf 文件时, 固定 dist 升级 · 作者 @amazingfate · https://github.com/armbian/build/pull/7284
* mesa-vpu：支持 CLI 构建以及桌面 · 作者 @rpardini · https://github.com/armbian/build/pull/7318
* mesa-vpu：使用来自 debian 的 mesa bookworm-backports · 作者 @amazingfate · https://github.com/armbian/build/pull/7356
* Mesa-vpu：我们还需要具备安装部分的条件 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7339
* meson64：凸缘到 6.11(目前为 v6.11-rc7) · 作者 @rpardini · https://github.com/armbian/build/pull/7241
* mixtile-edge2：添加 rk3568 板 (current/edge/vendor) · 作者 @rpardini · https://github.com/armbian/build/pull/7285
* 模块组装 · 作者 @Tearran · https://github.com/armbian/configng/pull/203
* 模块模板示例 - 实际使用 Webmin · 作者 @Tearran · https://github.com/armbian/configng/pull/240
* MOTD：解析 motd 命令列表。 一切从 armbian-config 开始。 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7449
* MOTD：如果 AP 运行时显示主机参数 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7353
* MOTD：启用流量信息时修复错误 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7247
* 将开发板 Youyeetoo R1 v3 从 WIP 移动到 CSC · 作者 @SuperKali · https://github.com/armbian/build/pull/7149
* 将 LicheePi-4A 移动到 eos,因为其芯片设计有安全漏洞。 · 作者 @chainsx · https://github.com/armbian/build/pull/7179
* 从 https://github.com/armbian/scripts 移动维护者更新功能 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7407
* 将纳米 pc t6 & lts 的支持从边缘移动到当前 · 作者 @SuperKali · https://github.com/armbian/build/pull/7476
* nanopi-m6：作为默认添加 LCD 重叠 · 作者 @efectn · https://github.com/armbian/build/pull/7344
* nanopi-m6：使它成为标准支持 · 作者 @efectn · https://github.com/armbian/build/pull/7380
* Nanopi R6:调整内核构建目标,以建立正确的图像 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7246
* nanopi-r6s：标记为支持 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7244
* 新软件标题: OpenHab · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/230
* Odroid M1: 解析降低网络速度 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7245
* Odroid XU4 内核: 删除已弃用的补丁 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7349
* Odroid XU4: 删除已弃用的补丁 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7208
* oneplus-kebab：禁用边缘构建 · 作者 @amazingfate · https://github.com/armbian/build/pull/7427
* Op5+/HDMI-RX：将 ITC 类型暴露于血清学 hdmir rx 中的 v4l2 · 作者 @benhoff · https://github.com/armbian/build/pull/7224
* Op5+/HDMI-RX：在插件代码运行时, 固定错误触发 irq 5v · 作者 @benhoff · https://github.com/armbian/build/pull/7212
* opi3b：以厂商内核固定主线 uboot,为 rk35xx 固定 uwe5622 bt · 作者 @amazingfate · https://github.com/armbian/build/pull/7025
* opi5pro：将 dr_mode 更改为主机 · 作者 @EvilOlaf · https://github.com/armbian/linux-rockchip/pull/217
* Orange Pi 3B:边缘:切换到主线 dts · 作者 @dust-7 · https://github.com/armbian/build/pull/7290
* Orange Pi 3B: 更新板配置,支持 v2.1 板 · 作者 @dust-7 · https://github.com/armbian/build/pull/7233
* Orange Pi 3B: 厂商:通过耳机 J 启用音频 · 作者 @dust-7 · https://github.com/armbian/build/pull/7330
* 重叠管理 - 恢复到先前的逻辑 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/256
* 重叠管理:我们拥有 OVERLAY_DIR 的某地和 OVERLAYDIR 的某地。 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7351
* patching：当 `dt` 文件夹中的文件覆盖先前存在的文件时发出警告( DTs that landed 上游) · 作者 @rpardini · https://github.com/armbian/build/pull/7271
* Patch：由于上游变化而重建损坏的补丁 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7190
* Phytiumpi：将图像和测试的默认分支切换到 CURRENT · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7206
* power：supply：为 NanoPi 板添加简单的 ADC 供电驱动程序 · 作者 @efectn · https://github.com/armbian/linux-rockchip/pull/261
* prepare-host：trixie 和 sid 不再携带 python3-distutils。 · 作者 @rpardini · https://github.com/armbian/build/pull/7165
* radxa-aic8800：删除内核版本检查 · 作者 @amazingfate · https://github.com/armbian/build/pull/7283
* Radxa Rock-3a - 边缘 - 添加 GPIO 名称 · 作者 @mr-toolcraft · https://github.com/armbian/build/pull/7403
* Radxa rock-3a - 边缘 - 添加覆盖以禁用调试控制台 · 作者 @mr-toolcraft · https://github.com/armbian/build/pull/7402
* Radxa Rock-3a - 边缘 - 使用主线 uboot · 作者 @mr-toolcraft · https://github.com/armbian/build/pull/7401
* radxa-zero2：更新到 u-boot 2024.07 (来自 2023.10) · 作者 @rpardini · https://github.com/armbian/build/pull/7258
* Radxa 零 3W/E - 边缘 - 切换到主线 uboot 2024.10 · 作者 @mr-toolcraft · https://github.com/armbian/build/pull/7411
* ramlog：删除过期的节点; 修正 #6890 · 作者 @alex3d · https://github.com/armbian/build/pull/7378
* Readme：由于结构变化而修补与文档的断裂链接 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7467
* 从 rk-6.1-rk1 到 rk-6.1-rkr3 的重基承诺 · 作者 @amazingfate · https://github.com/armbian/linux-rockchip/pull/200
* 重构的 see_full_list · 作者 @Tearran · https://github.com/armbian/configng/pull/184
* 恢复 tinker 边缘 r dts · 作者 @Tonymac32 · https://github.com/armbian/build/pull/7311
* 释放准备 MBa8MPxL · 作者 @schmiedelm · https://github.com/armbian/build/pull/7450
* 删除已弃用的补丁 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7425
* 删除 youyeetoo r1 dts 文件上的重复项目 · 作者 @SuperKali · https://github.com/armbian/linux-rockchip/pull/255
* 删除 youyeetoo r1 上的 edge 内核 · 作者 @SuperKali · https://github.com/armbian/build/pull/7475
* 删除冗余的“ 添加小宝娜” 补丁 · 作者 @Tonymac32 · https://github.com/armbian/build/pull/7312
* 从所有用户空间变体中删除对无线工具的依赖性 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7314
* Retroled CM5: 添加缺少的 Makefile 条目 · 作者 @ginkage · https://github.com/armbian/linux-rockchip/pull/280
* RetrOLED CM5:固定 PWM 风扇频率并显示旋转 · 作者 @ginkage · https://github.com/armbian/linux-rockchip/pull/274
* 返回“ 将 Namopc t6 & lts 从边缘移动到当前 ” · 作者 @SuperKali · https://github.com/armbian/build/pull/7481
* 还原"PCI: Rockchip : dw: 从 struct dw_pcie 中去掉 .link_up()钩子。 · 作者 @RadxaStephen · https://github.com/armbian/linux-rockchip/pull/221
* 将“ 更新 odroidxu4-current ” 重置为 6.6.54 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7348
* 将“ 更新 odroidxu4-current ” 重置为 6.6.59 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7438
* 审查和重构 DTS Youyeetoo R1 V3 代码 · 作者 @SuperKali · https://github.com/armbian/linux-rockchip/pull/238
* RFC：初始 Rock 5B+ edge 内核支持 · 作者 @fridtjof · https://github.com/armbian/build/pull/7457
* rk3318-box：启用 uboot 中的 usb3 端口 · 作者 @alex3d · https://github.com/armbian/build/pull/7253
* rk3318-box：将 usb2 功能在 u-boot 中固定, 自更新到 v2024.07 后已损坏 · 作者 @alex3d · https://github.com/armbian/build/pull/7235
* rk3318：启用 u-boot 中的 rng 种子人口 · 作者 @alex3d · https://github.com/armbian/build/pull/7364
* rk3576：使用启动器. scr 而不是 extlinux · 作者 @amazingfate · https://github.com/armbian/build/pull/7426
* RK3588：添加 580 编码 · 作者 @benhoff · https://github.com/armbian/build/pull/7298
* Rk3588：边缘和电流更新到 6.12 · 作者 @amazingfate · https://github.com/armbian/build/pull/7455
* Rock-5c 添加一个 asoud. state 文件以修正 mic 和声音问题 · 作者 @schwar3kat · https://github.com/armbian/build/pull/7361
* rockchip64-6.10：rebase/rewrite 全部补丁对质 v6.10.10 · 作者 @rpardini · https://github.com/armbian/build/pull/7237
* [rockchip64] 添加 tm16xx 引导驱动程序用于显示面板 · 作者 @paolosabatino · https://github.com/armbian/build/pull/7338
* rockchip64-edge：更新到 6.12 · 作者 @amazingfate · https://github.com/armbian/build/pull/7447
* rockchip64：启用 i2c-gpio 位元驱动程序 · 作者 @paolosabatino · https://github.com/armbian/build/pull/7334
* rockchip64：用 tm16xx 驱动程序在急切引导的设置上固定崩溃堆 · 作者 @paolosabatino · https://github.com/armbian/build/pull/7462
* rockchip64：在 VM 中使 rockchip64 可启动 · 作者 @alex3d · https://github.com/armbian/build/pull/7392
* Rockchip64：删除损坏的补丁以中断编译 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7180
* [rockchip64] 从补丁中删除主线洪克 · 作者 @paolosabatino · https://github.com/armbian/build/pull/7333
* rockchip64/uboot：增加 rng- 种子大小, 使其足够用于现代 linux · 作者 @alex3d · https://github.com/armbian/build/pull/7365
* Rockchip armhf: 从已上游的补丁中删除部分代码 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7478
* [火箭芯 提供 dtb 覆盖以启用 rk3288 的 pwm 节点 · 作者 @paolosabatino · https://github.com/armbian/build/pull/7369
* rockchip：删除在 Tinkerboard 上的补丁断开 HDMI7 显示 · 作者 @paolosabatino · https://github.com/armbian/build/pull/7479
* rockchip-rk3588/6.11：后端 port Marcin Juszkiewicz 的"FriendlyELECNanoPC-T6 改进"v6 系列,用于修复非 LTS,并拆分 LTS 版本的 NanoPCT6。 · 作者 @rpardini · https://github.com/armbian/build/pull/7272
* rockchip-rk3588-6.11：更新到 v6.11-rc7; 手动重置 `0001-general-add-overlay-support.patch` · 作者 @rpardini · https://github.com/armbian/build/pull/7240
* rockchip-rk3588：当前边缘: 添加 pwm 风扇控件覆盖 · 作者 @alexl83 · https://github.com/armbian/build/pull/7137
* rockchip-rk3588-current：将内核更新到 6.11 · 作者 @efectn · https://github.com/armbian/build/pull/7326
* rockchip-rk3588：启用 CONFIG_NETKIT 内核选项 · 作者 @mschirrmeister · https://github.com/armbian/build/pull/7385
* rockchip-rk3588：fanctrl 覆盖: 修复设备树的 `<&fan>` 化名 · 作者 @alexl83 · https://github.com/armbian/build/pull/7151
* rockchip-rk3588：固定边缘和电流的 hdmi 显示 armsom-sige7 · 作者 @amazingfate · https://github.com/armbian/build/pull/7243
* rockchip-rk3588 / 遗存: 凸起到 5.10-rkr8(5.10.209) 。 · 作者 @rpardini · https://github.com/armbian/build/pull/7319
* rockchip-rk3588：orangepi5-plus 电流,边缘:u-boot:凸起到主线 2024.10-rc3 · 作者 @alexl83 · https://github.com/armbian/build/pull/7136
* rockchip-rk3588：使用 rkvdec2 从 rockchip64 补丁 · 作者 @amazingfate · https://github.com/armbian/build/pull/7429
* rockchip-rk3588 / 供应商: 添加 CONFIG_RC_CORE 和所有 IR 远程模块 · 作者 @rpardini · https://github.com/armbian/build/pull/7320
* rockchip-rk3588-vendor：启用 CONFIG_NANOPI_ADC_POWER。 · 作者 @efectn · https://github.com/armbian/build/pull/7357
* Rockchip 供应商: 启用 Rockchip 内核中的多个选项 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7300
* Rockpis 家庭 · 作者 @brentr · https://github.com/armbian/build/pull/7382
* rockpro64：将 u-boot 移动到 2024.07; 制作精致配置; 将固定在上游时的大小限制降下 · 作者 @rpardini · https://github.com/armbian/build/pull/7161
* rockpro64：u-boot：补丁 u-boot 的 dtsi 以启用 otg 端口用于 UMS/Gadget 能力 · 作者 @rpardini · https://github.com/armbian/build/pull/7231
* rootfs 缓存: 在更新 github cli 密钥后, 我们需要重建 rootfs 缓存 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7215
* rootfs：在从 GHA 输油管和 CLI 两处建造根叶时,不要使用 Armbian repo;修补 #7123。 · 作者 @rpardini · https://github.com/armbian/build/pull/7313
* rtc：rockchip：dts 禁用检查添加其它变体 · 作者 @pykpkg47 · https://github.com/armbian/linux-rockchip/pull/230
* s4t7：添加泛冻驱动程序 · 作者 @viraniac · https://github.com/armbian/build/pull/7248
* 简化 sudo 检查总是需要它。 · 作者 @Tearran · https://github.com/armbian/configng/pull/183
* sm8250-current：更新到 6.11 · 作者 @amazingfate · https://github.com/armbian/build/pull/7277
* sm8250：由于上游变化而禁用损坏的补丁 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7424
* 软件标题: 添加自备监测工具 Uptime Kuma · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/237
* 再来点 Panthor 修正 · 作者 @ginkage · https://github.com/armbian/linux-rockchip/pull/210
* spacemit：openbi, u-boot, 内核遗产: v1.0.15 的更新 · 作者 @The-going · https://github.com/armbian/build/pull/7350
* 存储已安装的扩展和图像供应商列表到图像而非 BSP · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7182
* 存储两个额外的变量到 /etc/armbian-release · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7156
* sunxi-6.10：添加 armbian 补丁 · 作者 @The-going · https://github.com/armbian/build/pull/7127
* Sunxi-6.11：为 EDGE 修复破碎的软件包 · 作者 @The-going · https://github.com/armbian/build/pull/7474
* sunxi-6.11 切换 EDGE 到 v6.11 · 作者 @The-going · https://github.com/armbian/build/pull/7289
* sunxi 6.11:将内核版本切换到 v6.11.2,再提取补丁 · 作者 @The-going · https://github.com/armbian/build/pull/7352
* sunxi 6.11:切换到 v6.11.6,h616,h618 的除错温度界面。 · 作者 @The-going · https://github.com/armbian/build/pull/7442
* 支持 CherryBa M1 板块 · 作者 @IsMrX · https://github.com/armbian/build/pull/7226
* 对 Luckfox Core3566 的支持 · 作者 @buldo · https://github.com/armbian/build/pull/7354
* 将 drm/panthor 和 drm/sched 同步为 6.12-rc2 · 作者 @ginkage · https://github.com/armbian/linux-rockchip/pull/264
* systemd-networkd：默认为 ipv6 的 DUIDType = link- layer; 通过 networkd.conf.d · 作者 @rpardini · https://github.com/armbian/build/pull/7232
* thinkpad-x13s：从 -rc5 缩到 Jhovold 的 `wip/sc8280xp-6.11`( 最终) · 作者 @rpardini · https://github.com/armbian/build/pull/7260
* thinkpad-x13s：升级到 jhovold 的 wip/sc8280xp-6.11-rc5，并修复用户空间问题。 · 作者 @rpardini · https://github.com/armbian/build/pull/7164
* thinkpad-x13s：撞到 Jhovold 的 wip/sc8280xp-6.12-rc2 · 作者 @rpardini · https://github.com/armbian/build/pull/7367
* thinkpad-x13s：撞到 Jhovold 的 wip/sc8280xp-6.12-rc4 · 作者 @rpardini · https://github.com/armbian/build/pull/7465
* tqma- 当前和 xfce: 修正 · 作者 @schmiedelm · https://github.com/armbian/build/pull/7405
* u-boot-sunxi：固定从 EMMC 装入 bananapim3 板 · 作者 @The-going · https://github.com/armbian/build/pull/7252
* Ubuntu Focal:从 EOS 更改为 CSC,以生成碱性文件。 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7309
* uefi- * / 边缘: 凸起到 6.12; 重修 arm64 物理 stmmac acpi 补丁 · 作者 @rpardini · https://github.com/armbian/build/pull/7368
* 单元测试错误修正 - 如果检查一次测试, 则损坏于 PR · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/199
* 更新 docs.yml 以更正 json 名称 · 作者 @Tearran · https://github.com/armbian/configng/pull/213
* 更新 GitHub CLI GPG 密钥 · 作者 @williammartin · https://github.com/armbian/build/pull/7192
* 更新 linux-uefi-arm64-edge.config。 · 作者 @bmilde · https://github.com/armbian/build/pull/7419
* 将 odroidxu4-current 更新到 6.6.51。 · 作者 @belegdol · https://github.com/armbian/build/pull/7230
* 将 odroidxu4-current 更新到 6.6.54。 · 作者 @belegdol · https://github.com/armbian/build/pull/7340
* 将 odroidxu4-current 更新到 6.6.59。 · 作者 @belegdol · https://github.com/armbian/build/pull/7435
* 更新 radxa 5 上游端点 · 作者 @SuperKali · https://github.com/armbian/linux-rockchip/pull/263
* Userspace：添加关于只读 rootfs 特性的信息 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7218
* Userspace：从服务器包库中删除系统活动报告器( SAR) · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7203
* `Userspace` 切换 armbian-config 到新一代。 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7189
* `Userspace`:UX 在 MOTD 和第一次登录时的更改 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7174
* UX 错误修补: 在第一次运行时, 如果用户空间不支持, 我们显示一些警告。 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7431
* UX：motd 和 armbian-install 的界面细节改进 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7264
* VIM1S：默认使用 panfrost · 作者 @viraniac · https://github.com/armbian/build/pull/7329
* WIP：在驱动器中添加一些修正 · 作者 @SuperKali · https://github.com/armbian/linux-rockchip/pull/248
* WIP：arch：arm64 板: youyeetoo r1 v3 增加重写 dts 代码。 · 作者 @SuperKali · https://github.com/armbian/linux-rockchip/pull/223
* 无线驱动程序:删除适用于旧内核的 8822BS 驱动程序 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7390
* 无线驱动程序: rtw88: 删除补丁中已弃用的路段 · 作者 @igorpecovnik · https://github.com/armbian/build/pull/7219
* X96Q LPDDR3 改进 · 作者 @sicXnull · https://github.com/armbian/build/pull/7276
* xiaomi-elish 的 6.11 修复。 · 作者 @amazingfate · https://github.com/armbian/build/pull/7359
* ZSH：将函数从 JSON 移动到单独的模块 · 作者 @igorpecovnik · https://github.com/armbian/configng/pull/224

## v24.8.4 (2024-10-12)

* Radxa Rock 5C, Nanopi M6 的重现图像

## v24.8.3 (2024-09-13)

* Radxa 岩石 5 ITX, Rockpi E, Odroid M1, Nanopi R6S 的重现图像。

## v24.8.1 (2024-08-31)

* [在 hdmi 输出中添加音频支持( messon) · 作者 @kernelzru](https://github.com/armbian/build/pull/6730)
* [暂时禁用损坏的构建配置 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6733)
* [Odroid XU4：移除已弃用的补丁 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6732)
* [RK3588 edge 内核: 添加支持 Linux 6.10 + 引入稳定的 `current` 分支 (6.8) · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6699)
* [rk3588：添加板 NanoPi R6C · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6738)
* [将一些 Khadas 边缘 2 补丁重新添加到 edge 内核 · 作者 @efectn](https://github.com/armbian/build/pull/6737)
* [更新 JetHome JetHub D2 支持 · 作者 @adeepn](https://github.com/armbian/build/pull/6736)
* [rockchip-rk3588 6.8.y: nanopct6: 添加 NanoPC T6 SPI Flash (v6.8.y 版本)。 · 作者 @rpardini](https://github.com/armbian/build/pull/6735)
* [rockchip64/rk3318-box：将堆栈从基址添加器移动到更大的 uboot 图像 · 作者 @alex3d](https://github.com/armbian/build/pull/6731)
* [RK3588 边: 添加 H. 264 解码器支持 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6734)
* [GH 动作:为“Desktop”类别设置自动标签,并添加“Patches”和“Documentation”类别 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/67)
* [extlinux：添加 DEFAULT_OVERLAYS 支持 · 作者 @efectn](https://github.com/armbian/build/pull/6744)
* [禁用基于 Gnome 的桌面自动悬浮 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6742)
* [工作流：在 actions/labeler 标签中修正打字符. yml · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6745)
* [cli：修正 DEFAULT_OVERLAYS 阵列 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6746)
* [khadas-edge2：重命名音频 · 作者 @efectn](https://github.com/armbian/build/pull/6750)
* [从 uboot 中的 btrfs fs 修补靴 2024.01/2024.04 · 作者 @alex3d](https://github.com/armbian/build/pull/6748)
* [rockchip-rk3588-edge：将 rk3588 的 vepu 固定 · 作者 @amazingfate](https://github.com/armbian/build/pull/6752)
* [开发板：orangepi-5-plus：为 edge 内核添加主线 U-Boot · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6719)
* [khadas-edge2：在图像中添加供应商 uboot · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6754)
* [开发板：nanopi-r6s：将 system-power-controller 添加到 pic · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6755)
* [内核：mainline：弹出 6.10-rc3 到 6.10-rc4 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6753)
* [Sm8250：更新至 6.9 · 作者 @amazingfate](https://github.com/armbian/build/pull/6727)
* [添加基于 rk3399 SBC Leez P710 的支持 · 作者 @andyshrk](https://github.com/armbian/build/pull/6749)
* [Debian buster: 禁用已存在的后端端口寄存器 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6758)
* [packages：启用所有图像的崩溃补全 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6759)
* [station-m2：使用 Raxda u-boot 2024.01 · 作者 @chainsx](https://github.com/armbian/build/pull/6760)
* [工作流：通过检查子目录来修正自动标签 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6764)
* [aic8800：更新固件包 URL · 作者 @RadxaYuntian](https://github.com/armbian/build/pull/6768)
* [将网络管理器位移到扩展名中 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6756)
* [固定 armbian-leds-state-save.sh : · 作者 @alexl83](https://github.com/armbian/build/pull/6765)
* [为 lckfb 泰尚皮 添加社区支持 · 作者 @chainsx](https://github.com/armbian/build/pull/6767)
* [Deboostrap：切换到最后一个已知的工作标签 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6775)
* [i3-wm：删除相冲突的用户空间包 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6776)
* [partitioning：在循环设备分配上固定种族条件 · 作者 @alex3d](https://github.com/armbian/build/pull/6729)
* [rockchip-rk3588：edge：添加 rkvdec2 支持 · 作者 @amazingfate](https://github.com/armbian/build/pull/6777)
* [Rootfs 缓存正在重复生成一次又一次 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6778)
* [将 device-tree-compiler 添加到 bsp- cli debian 依赖性 · 作者 @alexl83](https://github.com/armbian/build/pull/6779)
* [运行 shellfmt 以完成代码 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6782)
* [Networking：设置扩展名的正确勾钩位置 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6780)
* [ext：fs-cryptroot-support：不要滥用 `add_host_dependencies` · 作者 @rpardini](https://github.com/armbian/build/pull/6785)
* [rockchip-rk3588 6.8/610:增加 `i2c8-m2` 叠加 · 作者 @rpardini](https://github.com/armbian/build/pull/6784)
* [rk3588：启用 `current` 内核分支用于一些开发板 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6740)
* [添加 orangepi5-plus UART 叠加 · 作者 @alexl83](https://github.com/armbian/build/pull/6787)
* [networking：main-config：引入 `NETWORKING_STACK` 来控制网络 exts; 允许“ 无”; 固定类型 · 作者 @rpardini](https://github.com/armbian/build/pull/6786)
* [Helios64：移动到支持的段落 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6789)
* [phytium-embedded：添加 bpf_syscall 支持 · 作者 @chainsx](https://github.com/armbian/build/pull/6788)
* [仅使用系统网络的随机 mac( 最小图像) · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6783)
* [Rockchip RK3588: 重命名覆盖后缀以匹配现实 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6791)
* [distro：trixie：将 riscv64 添加到支持的架构 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6793)
* [还原“ distro: trixie: 添加 riscv64 到支持的架构中” · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6794)
* [内核：mainline：弹出 6.10-rc4 到 6.10-rc5 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6792)
* [cli：添加命令“ dts- check” 以验证 dts 文件, 并全面改进开发板和补丁开发( 重新提交) · 作者 @ColorfulRhino](https://github.com/armbian/bu)
* [tools：从 3.6.0 版本更新 shellfmt 到 3.8.0 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6795)
* [工作流：使用“ 全格氏” 而不是“ 任意格氏” 来进行否定的检查 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6796)
* [修复 aml-s9xx-box bsp- cli 软件包升级 · 作者 @SteeManMI](https://github.com/armbian/build/pull/6797)
* [DTS-check：派松利伯里人有麻烦要建,现在解散 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6798)
* [固定 `dts-check` 命令,并将 Pip 用于一些 Python 软件包, 而不是 APT · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6799)
* [bootscript：删除已弃用的“ swapcount = 1” · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6705)
* [Odroid M1: 添加网络规则以重命名默认名称 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6757)
* [为自动标签器添加新的“ BSP” 和“ GitHub ” 标签 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6805)
* [rk3588：凸起默认 blobs (DDR : 1.16, BL31: 1.45 ; 从使用这些版本的开发板中去除特定的开发板。 · 作者 @rpardini](https://github.com/armbian/build/pull/6810)
* [修复分区：宿主机 e2fsprogs 为 1.47 或更高版本时，禁用 ext4 的 `orphan_file`（`FEATURE_C12`） · 作者 @rpardini](https://github.com/armbian/build/pull/6809)
* [aml-s9xx-box：删除 u-boot 并更新生成的 extlinux.conf · 作者 @SteeManMI](https://github.com/armbian/build/pull/6803)
* [GitHub：改进问题模板,并为项目管理增加新的 `Task` 模板 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6813)
* [station-m2：更新 u-boot 补丁 · 作者 @chainsx](https://github.com/armbian/build/pull/6812)
* [kde-neon：使用 Neon 的“ 用户” repo 用于 Jammy , 并返回到 `csc` 状态 · 作者 @rpardini](https://github.com/armbian/build/pull/6808)
* [工作流：labeler：删除 `#` 前缀来固定标签颜色 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6807)
* [将开发板特定配置( Odroid C1) 移离家族配置 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6801)
* [删除以保存空间和资源 · 作者 @alexl83](https://github.com/armbian/build/pull/6781)
* [让用户不要在新取出时发送错误消息 · 作者 @viraniac](https://github.com/armbian/build/pull/6814)
* [BPI-CM4：蓝牙固件版本为 0xb5d66dcb（`fw version 0xb5d66dcb`） · 作者 @pyavitz](https://github.com/armbian/build/pull/6816)
* [更新 odroidxu4-current 到 6.6.36 · 作者 @belegdol](https://github.com/armbian/build/pull/6815)
* [Odroid XU4：移除已弃用的补丁 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6825)
* [将矩阵添加到 README · 作者 @EvilOlaf](https://github.com/armbian/build/pull/6826)
* [extensions/radxa-aic8800：sdio 的固定 aic8800_dkms_file_name · 作者 @andyshrk](https://github.com/armbian/build/pull/6827)
* [用于 RK3528、 RK3566 和 RK3568 并用于 NanoPi R5C 的跳跃默认启动泡 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6822)
* [armbianmonitor `-u`: 将粘贴服务器重试合理化, 使用 ANSI dmesg · 作者 @rpardini](https://github.com/armbian/build/pull/6836)
* [cli：uboot：将 PYTHONPATH 包含在用于编译 U-Boot 的嵌入中 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6819)
* [将 `media` 板板纳入 `rockchip64` 家族 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6834)
* [Cleanup：删除旧种子 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6829)
* [Cleanup：移除原 `BOARDFAMILY` `rk322x` (现已并入 `rockchip` 家族) · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6832)
* [odroidm1/orangepi3b：使用默认( 更新) blobs; 重写补丁; 凸起 - rc u-boot 到 final · 作者 @rpardini](https://github.com/armbian/build/pull/6837)
* [Cleanup：`packages/extras-buildpkgs` 中清除残渣 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6830)
* [Cleanup：删除一些内核补丁文件夹 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6831)
* [radxa-zero3：添加 `edge` 分支 (6.9.y) , 从 linux- Rockchip # for- next 中选择 DT 并使用 Kwiboo 的 24.07 u-boot · 作者 @rpardini](https://github.com/armbian/build/pull/6842)
* [u-boot：添加 HOME env 用于引用以避免 binman/Python 旧的 u-boot 版本出现问题 · 作者 @rpardini](https://github.com/armbian/build/pull/6845)
* [rockchip：固定 rk322x-box 启动启动顺序 · 作者 @paolosabatino](https://github.com/armbian/build/pull/6844)
* [解决 `wireless at firstlogin script` 相关的两个问题 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6823)
* [删除 OrangepiZero2 已严重过时的遗产内核 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6854)
* [v3：添加新的 RISCV 家族"SpacemiT"和开发板 BananaPi F3 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6850)
* [修改 btrfs 和 xfs 大小 · 作者 @Ratio2](https://github.com/armbian/build/pull/6846)
* [aml-s9xx-box：bsp-cli 散列修正 · 作者 @rpardini](https://github.com/armbian/build/pull/6839)
* [弹出 sunxi- 当前和 sunxi64 到最近的标签 · 作者 @EvilOlaf](https://github.com/armbian/build/pull/6861)
* [改进 fs-cryptroot-support.sh · 作者 @alexl83](https://github.com/armbian/build/pull/6858)
* [构建( deps): 从 70.1.1 到 70.2.0 的凸起设置工具 · 作者 @dependabot](https://github.com/armbian/build/pull/6856)
* [nanopi-r5s：UMS/otg/bootorder 的凸起 blobs 和 u-boot 增强 · 作者 @rpardini](https://github.com/armbian/build/pull/6833)
* [更新对复数板的支持 · 作者 @eliasbakken](https://github.com/armbian/build/pull/6859)
* [在 Recore 中修补语法并添加缺少的开发板级别变量 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6863)
* [rootfs：在强制 rootfs 重建中添加注释 · 作者 @rpardini](https://github.com/armbian/build/pull/6864)
* [测试自动化 - 调整内核测试目标。 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6865)
* [修复 Khadas 边缘 2 uboot 构建 · 作者 @efectn](https://github.com/armbian/build/pull/6868)
* [将 Dts 补丁添加到序列. conf 中, 以便应用 · 作者 @eliasbakken](https://github.com/armbian/build/pull/6866)
* [bsp-cli/bsp-desktop：散列修正 · 作者 @rpardini](https://github.com/armbian/build/pull/6838)
* [解决与建筑有关的若干问题 U-Boot · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6867)
* [弹出 rk322x-box 和 rk3318-box 到 u-boot v2024.07-rc5 · 作者 @paolosabatino](https://github.com/armbian/build/pull/6855)
* [修复：firefly-itx-3588j 启动失败, 音频输出 · 作者 @SeeleVolleri](https://github.com/armbian/build/pull/6849)
* [u-boot：使用 `pipetty` 替换 `unbuffer` · 作者 @rpardini](https://github.com/armbian/build/pull/6873)
* [清洗 `s5p6818` 开发板家族 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6869)
* [git：git_ensure_safe_directory (: 使用 env vars 而不是更改配置 · 作者 @rpardini](https://github.com/armbian/build/pull/6870)
* [Spacemit：使用与已知图像相同的内核配置来工作图像 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6875)
* [更新 JetHub 开发板支持 · 作者 @adeepn](https://github.com/armbian/build/pull/6876)
* [下一套 U-Boot 汇编修正 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6877)
* [在橙皮 5/5+上修复 uboot 编译问题 · 作者 @efectn](https://github.com/armbian/build/pull/6878)
* [还原尝试的 git- safe 文件夹问题 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6882)
* [测试自动化 - 优化目标测试 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6883)
* [mixtile-blade3：使用默认的 blobs( tump server u- bot) 到 `next-dev-v2024.03` · 作者 @rpardini](https://github.com/armbian/build/pull/6872)
* [mekotronics：rk3588：u-boot：借用补丁来修复更新的 gcc · 作者 @rpardini](https://github.com/armbian/build/pull/6871)
* [将 OPi5/5B/5 + uboots 移动到 Radxa git 树 · 作者 @efectn](https://github.com/armbian/build/pull/6884)
* [rk35xx：从开发板配置中删除 `legacy` 内核目标 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6881)
* [rockpi-s：删除 `legacy` 内核 4.4 支持 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6879)
* [Armbian-install：添加选项以擦除目标目的地 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6828)
* [允许在 CI 中通过 docker 登录, 但不在 GitHub 动作中 · 作者 @adeepn](https://github.com/armbian/build/pull/6702)
* [调整 Rockpi S 补丁以适应上游变化 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6886)
* [RTW88：6.6：上游无线: `fixups` · 作者 @pyavitz](https://github.com/armbian/build/pull/6888)
* [Allwinner：设置遗留 6.1.y 到最后一个已知的构建标记 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6889)
* [添加新开发板 radxa-e52c · 作者 @amazingfate](https://github.com/armbian/build/pull/6891)
* [Bananapi M5: 弹出 u-boot 至 v2024.07 最终 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6900)
* [u-boot：嵌入 armbian 文物版 装入 CONFIG_LOCALVERSION · 作者 @rpardini](https://github.com/armbian/build/pull/6898)
* [odroidm1：凸起到 u-boot v2024.07; 以钩子替换 def 配置补丁 · 作者 @rpardini](https://github.com/armbian/build/pull/6897)
* [凸起 rk3288 tinkerboard 到 uboot v2024.07 · 作者 @paolosabatino](https://github.com/armbian/build/pull/6895)
* [移动主配置中的 `NETWORKING_STACK` 并添加 armhf 支持到 Trixie · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6911)
* [多个板:从 v2024.07-rcX 到 v2024.07 最终的凸起 u-boot · 作者 @rpardini](https://github.com/armbian/build/pull/6899)
* [Beautify `shellfmt` 并在格式化列表中添加开发板配置 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6910)
* [thinkpad-x13s：凸到 jhovold 的 `wip/sc8280xp-6.10-rc6`; 在 Trixie 中添加 fprint; 修正 · 作者 @rpardini](https://github.com/armbian/build/pull/6913)
* [mixtile-blade3：u-boot：加入 rockchip-rk3588 默认 `u-boot-radxa-rk35xx` 方案 · 作者 @rpardini](https://github.com/armbian/build/pull/6915)
* [nanopi-r6s：使用主线 U-Boot · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6908)
* [mekotronics：u-boot：加入 rockchip-rk3588 默认 `u-boot-radxa-rk35xx` 方案 · 作者 @rpardini](https://github.com/armbian/build/pull/6916)
* [Trixie：删除/ 替换丢失的软件包 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6917)
* [构建( deps): 从 4.3.3 到 4.3.4 的凸起 actions/upload-artifact · 作者 @dependabot](https://github.com/armbian/build/pull/6918)
* [partitioning：将 btrfs 和 ext4 的挂载选项减少 `commit` 至 120 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6919)
* [sunxi-6.1：切换到标签 : v6.1.97, 重新提取更正的标签 · 作者 @The-going](https://github.com/armbian/build/pull/6893)
* [修改 PWM-范氏温度控制政策 fine3399,将风扇速度调整到较低水平 · 作者 @Lemon1151](https://github.com/armbian/build/pull/6843)
* [mt7623：Bump `legacy` 4.19 至 `current` 6.6 内核 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6902)
* [nanopi-r5s：u-boot：pci enum in preboot; 禁用 armbian-led-state · 作者 @rpardini](https://github.com/armbian/build/pull/6896)
* [wifi：rtl8852bs：固定岩芯的构造 · 作者 @amazingfate](https://github.com/armbian/build/pull/6926)
* [Fix armbian-firstrun 服务启动时没有禁用。 · 作者 @adeepn](https://github.com/armbian/build/pull/6930)
* [添加 MKNOD 容器的能力 · 作者 @JohnTheCoolingFan](https://github.com/armbian/build/pull/6927)
* [改进动作 UI, 引入动作运行所有工作流程的名称 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6925)
* [Inovato Quadra: 允许正确 PIN 使 wifi 工作 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6892)
* [Spacemit-k1 / Banananpi F3:调整 u-boot 补丁 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6931)
* [thinkpad-x13s：缓冲到 jhovold 的 `wip/sc8280xp-6.10-rc7` · 作者 @rpardini](https://github.com/armbian/build/pull/6934)
* [mainline-kernel：缓冲到 `6.10-rc7` · 作者 @rpardini](https://github.com/armbian/build/pull/6935)
* [wifi：rtl8852bs：添加家用驱动程序而不是开发板 · 作者 @amazingfate](https://github.com/armbian/build/pull/6932)
* [Desktops：用正确的包替换丢失的包 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6939)
* [firstlogin：如果空格合法, 引用值 · 作者 @jkt628](https://github.com/armbian/build/pull/6942)
* [rockchip-rk35xx-vendor 启用 rtw89_8852be 作为模块 · 作者 @alexl83](https://github.com/armbian/build/pull/6947)
* [sunxi-6.1：反转承诺 75317a0, 修正无法装入内核的真正原因 · 作者 @The-going](https://github.com/armbian/build/pull/6945)
* [BananaPi CM4/M2S：将 U-Boot 升级到 v2024.07（`Bump u-boot to v2024.07`） · 作者 @pyavitz](https://github.com/armbian/build/pull/6943)
* [u-boot：2024.07：从 btrfs 固定启动器 · 作者 @alex3d](https://github.com/armbian/build/pull/6946)
* [将 teres-i 移动到所支持的位置 · 作者 @Kreyren](https://github.com/armbian/build/pull/6948)
* [添加 Libre 计算机高度和孤独度 · 作者 @Tonymac32](https://github.com/armbian/build/pull/6952)
* [SpacemiT：BananaPi F3: U-Boot:使用 TAG 并添加 SCRIPT 支持。 · 作者 @pyavitz](https://github.com/armbian/build/pull/6953)
* [SpacemiT：BananaPi F3：将引导加载程序更新到 v1.0.8（`update to BL v1.0.8`） · 作者 @pyavitz](https://github.com/armbian/build/pull/6954)
* [cli：uboot：将 `uboot_cflags` 变量移动到首次使用前 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6960)
* [工作流：forked-helper：不要逃避多线串 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6961)
* [Trixie：从 Budgie 桌面上删除已存在的软件包 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6959)
* [SpacemiT：Legacy：无线 RTL8852BS: `Fixups` 。 · 作者 @pyavitz](https://github.com/armbian/build/pull/6957)
* [VIM1S/4：跟着 Khadas 的分支进行 u-boot · 作者 @viraniac](https://github.com/armbian/build/pull/6955)
* [添加定制的 GHCR_MIRROR_ADDRESS 支持 · 作者 @amazingfate](https://github.com/armbian/build/pull/6951)
* [工作流：创建工作流程, 通过自动更新 shell 工具 PR · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6922)
* [extensions：与扩展日志建立某种一致性 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6920)
* [rk35xx-vendor：缓冲到最近的 sdk 发布 rkr3 · 作者 @amazingfate](https://github.com/armbian/build/pull/6853)
* [JetHome：更新 bsp: 将 jetzhub- init 固定为支持 /etc/defaults · 作者 @adeepn](https://github.com/armbian/build/pull/6970)
* [将 rk3576 支持添加到 rk35xx 和 armom sige5 · 作者 @amazingfate](https://github.com/armbian/build/pull/6554)
* [为 Retro Lite 启用声音和电池 CM5 · 作者 @ginkage](https://github.com/armbian/build/pull/6971)
* [0.9.0 到 0.10.0 在 `lib/functions/general/shellcheck.sh` 中跳跃 koalaman/shellcheck · 作者 @github-actions](https://github.com/armbian/build/pull/6963)
* [构建( deps): 从 70.2.0 到 70.3.0 的凸起设置工具 · 作者 @dependabot](https://github.com/armbian/build/pull/6950)
* [0.16.0 到 1.2.0 在 `lib/functions/general/oci-oras.sh` 中跳跃 oras-project/oras · 作者 @github-actions](https://github.com/armbian/build/pull/6964)
* [0.23.0 到 0.24.0 在 `lib/functions/general/bat-cat.sh` 中跳跃 sharkdp/bat · 作者 @github-actions](https://github.com/armbian/build/pull/6965)
* [添加 Retro Lite CM5 的开发板配置 · 作者 @ginkage](https://github.com/armbian/build/pull/6972)
* [oci-oras：用于 ORAS > 1.x 的固定,因为它现在要求设置 `HOME` (fixes `download-artifact`) · 作者 @rpardini](https://github.com/armbian/build/pull/6976)
* [mesa-vpu：使用 kisak mesa ppa 而不是 oibaf。 · 作者 @amazingfate](https://github.com/armbian/build/pull/6979)
* [utils-dpkgdeb：由于 https://github.com/armbian/build/pull/6964 (ORAS 变化,所有文物的强制重建 · 作者 @rpardini](https://github.com/armbian/build/pull/6977)
* [临时移动 TI 构建目标到 EOS 因为 Git 无法到达 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6981)
* [urgent：rk3399 靴子的热补丁 · 作者 @paolosabatino](https://github.com/armbian/build/pull/6982)
* [Bump rockchip64 edge 内核为 6.10 · 作者 @paolosabatino](https://github.com/armbian/build/pull/6980)
* [rockchip：凸缘内核为 6.10 · 作者 @paolosabatino](https://github.com/armbian/build/pull/6975)
* [固定 rtl8189fs WiFi 驱动程序 · 作者 @schwar3kat](https://github.com/armbian/build/pull/6984)
* [更新 odroidxu4-current 到 6.6.41 · 作者 @belegdol](https://github.com/armbian/build/pull/6985)
* [构建( deps): 从 70.3.0 到 71.1.0 的凸起设置工具 · 作者 @dependabot](https://github.com/armbian/build/pull/6983)
* [将 HDMI-rx 添加到 6-10 的 linux rk3588 · 作者 @benhoff](https://github.com/armbian/build/pull/6986)
* [SpacemiT：`write_uboot_platform`: eMMC 支持 · 作者 @pyavitz](https://github.com/armbian/build/pull/6958)
* [固定 rk3568-roc-pc · 作者 @chainsx](https://github.com/armbian/build/pull/6992)
* [固定 Tinker-edge-r HDMI 4K 错误 · 作者 @ARC-MX](https://github.com/armbian/build/pull/6991)
* [为 Docker 容器内无网络进行修复 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6990)
* [添加新开发板 armsom-aim7-io · 作者 @amazingfate](https://github.com/armbian/build/pull/6987)
* [回收管理:为提高可靠性和速度进行再工作 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6924)
* [添加新开发板 RK3328 Heltec HT-M2808 · 作者 @sicXnull](https://github.com/armbian/build/pull/6989)
* [mesa-vpu：为 bookworm 冷却器驱动程序安装从 obs 返回导入的 mesa · 作者 @amazingfate](https://github.com/armbian/build/pull/6994)
* [授予定期贡献者- 添加特别 PR 标记 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6997)
* [UEFI x86 和 arm64: 弹出 EDGE 内核为 6.10.y · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6996)
* [Debian：Trixe / Bookworm 上放弃对 Budgie 的支持。 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7001)
* [rockchip64-edge：将 rkvdec2 添加为 rk356x · 作者 @amazingfate](https://github.com/armbian/build/pull/6804)
* [切换 retro lite CM5 回到遗留 U-Boot · 作者 @ginkage](https://github.com/armbian/build/pull/7004)
* [mesa-vpu：安装铬包而不是铬浏览器 · 作者 @efectn](https://github.com/armbian/build/pull/7005)
* [默认将 mesa-vpu 扩展为装入未标记的铬 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/6657)
* [sun55iw3-syterkit：更新内核配置 · 作者 @chainsx](https://github.com/armbian/build/pull/7003)
* [Meson64 边到 6.10 · 作者 @SteeManMI](https://github.com/armbian/build/pull/7000)
* [内核：meson-s4t7：更新配置以匹配最新的 Fenix 变化 · 作者 @viraniac](https://github.com/armbian/build/pull/7013)
* [更新 odroidxu4-current 到 6.6.43 · 作者 @belegdol](https://github.com/armbian/build/pull/7014)
* [thinkpad-x13s：凸起到 jhovold 的 6.10 (从 -rc7 ) · 作者 @rpardini](https://github.com/armbian/build/pull/7016)
* [更新 sunxi-6.6,切换到 v6.6.43 · 作者 @The-going](https://github.com/armbian/build/pull/6887)
* [构建( deps): 从 71.1.0 到 72.1.0 的凸起设置工具 · 作者 @dependabot](https://github.com/armbian/build/pull/7009)
* [构建( deps): 从 2.3.3 到 2.4.0 的凸起 ossf/scorecard-action · 作者 @dependabot](https://github.com/armbian/build/pull/7008)
* [调整断开的补丁或它们找到的上游方法 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7022)
* [更新开发板配置 h96-max 到主线 u-boot · 作者 @hqnicolas](https://github.com/armbian/build/pull/7021)
* [Repo 管理: 基础文件被置于错误的 Repo 密钥下 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7019)
* [config：rk35xx：vendor：启用 CONFIG_NVMEM_ROCKCHIP_OTP · 作者 @amazingfate](https://github.com/armbian/build/pull/7024)
* [综艺修复: 不显示不退出的寄存器密钥 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7023)
* [设定 Nanaopi R6S 系列的固定地址 MAC · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7028)
* [bsp：armbian-install：固定搜索 eMMC 和 SD 卡片设备 · 作者 @The-going](https://github.com/armbian/build/pull/7017)
* [移动 meson 边缘 6.10 · 作者 @SteeManMI](https://github.com/armbian/build/pull/7010)
* [Armsom5 - 切换到供应商分支并添加 BOARD_MAINTAINER 字段以压制警告 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7026)
* [重新启用 KDE Neon Jammy 构建 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7031)
* [Meson 6.10:调整补丁以适应上游变化 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7034)
* [Bump Marvell mvebu EDGE 家族到 6.10.y 。 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7029)
* [将最新的 LinuxMint 版本,弗吉尼亚和威尔玛,添加到支持的主机中。 · 作者 @schwar3kat](https://github.com/armbian/build/pull/7033)
* [MBa8MPxL 修正和更新 · 作者 @tq-schmiedel](https://github.com/armbian/build/pull/7036)
* [构建( deps): 从 4.3.4 到 4.3.5 的凸起 actions/upload-artifact · 作者 @dependabot](https://github.com/armbian/build/pull/7040)
* [Odroid XU4: 凸起 EDGE 内核为 6.10.y · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7039)
* [Udoo & 组合框 : imx6 : 凸起 EDGE 内核为 6.10.y · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7038)
* [RaspberryPi：凸起 EDGE 内核为 6.10.y · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7037)
* [改进分区, 为根文件系统设置正确的分区类型 UUID · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6923)
* [MBa8MPxL：重修 uboot 补丁 · 作者 @tq-schmiedel](https://github.com/armbian/build/pull/7044)
* [输入 givelaw 的澄清标签 - 代码补全, 所有作者计数 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7035)
* [Odroid XU4:删除 CURRENT 分支上的已弃用的补丁 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7050)
* [uboot：rk3576：添加补丁以启用 tf 卡靴 · 作者 @amazingfate](https://github.com/armbian/build/pull/7049)
* [nanopi-r5c：启用 KASLR (当前%%%%s) · 作者 @alexl83](https://github.com/armbian/build/pull/7047)
* [orangepi5-plus：补丁 u-boot 2024.07 支持 KASLR · 作者 @alexl83](https://github.com/armbian/build/pull/7046)
* [orangepi5：固定 SPI 闪光靴 · 作者 @efectn](https://github.com/armbian/build/pull/7053)
* [sunxi-6.9：添加庸俗的补丁并切换 EDGE 到标签 : v6.9.12 · 作者 @The-going](https://github.com/armbian/build/pull/6941)
* [将一般 2024.07 补丁添加到 orangepi5-plus u-boot · 作者 @alexl83](https://github.com/armbian/build/pull/7057)
* [nanopi-r5c：添加一般 u-boot 2024.07 补丁 · 作者 @alexl83](https://github.com/armbian/build/pull/7056)
* [发送 PR 摘要并合并到主聊天 · 作者 @EvilOlaf](https://github.com/armbian/build/pull/7060)
* [将 BigTreeTech CB1 支持提交上游 · 作者 @JohnTheCoolingFan](https://github.com/armbian/build/pull/6656)
* [禁用最近内核中产生的无效导线的保存状态 · 作者 @alexl83](https://github.com/armbian/build/pull/7062)
* [修复 armbian-firmware-full 包件构建。 · 作者 @h-s-c](https://github.com/armbian/build/pull/7045)
* [BigTreeTech CB1: 当前: 启用 IR 接收器 · 作者 @JohnTheCoolingFan](https://github.com/armbian/build/pull/7066)
* [Allwinner 遗存和当前 - 折叠到最新版本 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7027)
* [固定 tinker-edgr-r 开发板 GPU 错误, 驱动程序: 调节器 : fan53555: 添加新设备芯片 id · 作者 @ARC-MX](https://github.com/armbian/build/pull/6998)
* [与实际业务挂钩,而不是不提及承诺 · 作者 @EvilOlaf](https://github.com/armbian/build/pull/7067)
* [Discord：修饰 Pr 正在多次宣布 · 作者 @EvilOlaf](https://github.com/armbian/build/pull/7070)
* [RaspberryPi：重写遗产和当前内核配置 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7068)
* [UEFI 内核: 重写内核配置用于遗产 - 当前 - 边缘 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7069)
* [添加 Rock aic8800 驱动程序 3C 变体 · 作者 @Zokhoi](https://github.com/armbian/build/pull/6672)
* [防止以叉子运行宣布脚本 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7073)
* [固定 firefly itx3588j 未应用的 u-boot 补丁 · 作者 @SeeleVolleri](https://github.com/armbian/build/pull/7063)
* [aic8800 DKMS 驱动程序:在使用扩展时固定逻辑 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7074)
* [构建( deps): 从 4.3.5 到 4.3.6 的凸起 actions/upload-artifact · 作者 @dependabot](https://github.com/armbian/build/pull/7072)
* [构建( deps): 从 6.0.1 到 6.0.2 凸起 pyyaml · 作者 @dependabot](https://github.com/armbian/build/pull/7071)
* [尝试为所有贡献者修正 Pr 宣布 · 作者 @EvilOlaf](https://github.com/armbian/build/pull/7081)
* [添加板 Alfred Smart Gateway GZ80X 。 · 作者 @pyavitz](https://github.com/armbian/build/pull/7058)
* [JetHome：在开发板配置中插入模块黑名单 · 作者 @adeepn](https://github.com/armbian/build/pull/7076)
* [网关 GZ80X: `use actual u-boot.bin` · 作者 @pyavitz](https://github.com/armbian/build/pull/7085)
* [JetHome：固定 JetHub D2 的 uboot 补丁集 · 作者 @adeepn](https://github.com/armbian/build/pull/7084)
* [meson64：刷新 `drv-spi-spidev-remove-warnings.patch` · 作者 @alexl83](https://github.com/armbian/build/pull/7089)
* [JetHome：更新 JetHub D2 dts · 作者 @adeepn](https://github.com/armbian/build/pull/7092)
* [rockchip64：刷新 `drv-spi-spidev-remove-warnings.patch` · 作者 @alexl83](https://github.com/armbian/build/pull/7088)
* [支持内核编译为 Clang/LLVM · 作者 @Randl](https://github.com/armbian/build/pull/7086)
* [rockchip64：启用 `CONFIG_SECURITY_DMESG_RESTRICT` 内核选项 · 作者 @alexl83](https://github.com/armbian/build/pull/7080)
* [JetHome：更新 JetHub 设备的预安装软件包列表 · 作者 @adeepn](https://github.com/armbian/build/pull/7093)
* [RFC：向 u-boot v2024.07 提供 KASLR 支持 · 作者 @alexl83](https://github.com/armbian/build/pull/7078)
* [将内核构建的 KBUILD 更改为 `build@armbian` · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/6909)
* [rootfs：在强制 rootfs 重建中添加注释 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7097)
* [Mesa 扩展: 调整 KDE 与软件包降级相关的问题 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7098)
* [sunxi 6.10: 添加恶意补丁 · 作者 @The-going](https://github.com/armbian/build/pull/7095)
* [rockchip-rk3588：从 6.10 到 6.11-rc 和 `current` 从 6.8 到 6.10 的双核 `edge`。 · 作者 @efectn](https://github.com/armbian/build/pull/7015)
* [将 ps4 控件和复制器固定在 rk3588 供应商和遗留内核上 · 作者 @monkaBlyat](https://github.com/armbian/build/pull/7096)
* [工作流：forked-helper：只在设置秘密并简化工作流程时运行 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/7094)
* [在容器发射前没有循环设备时将循环设备搜索固定在嵌入器中 · 作者 @JohnTheCoolingFan](https://github.com/armbian/build/pull/7090)
* [build-framework：切换到下一个 VERSION 并更新主 README · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7083)
* [rockchip-rk3588：启用 `CONFIG_SECURITY_DMESG_RESTRICT` 内核选项 · 作者 @alexl83](https://github.com/armbian/build/pull/7079)
* [KDE 霓虹:黑客只能执行在 Ubuntu Noble / Oracular 上。 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7104)
* [将“ 临时移动 TI 构建目标重置到 EOS , 因为 Git 无法到达 ” · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7105)
* [Release：开发板状况检查和调整 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7103)
* [添加板 X96Q TV 框 LPDDR3 H313 · 作者 @sicXnull](https://github.com/armbian/build/pull/7101)
* [Discoord 公告: 仅在标签“ 需要审查 ” 设置时才按 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7075)
* [WIP：添加对 Youyeetoo R1 V3 的初始支持 · 作者 @SuperKali](https://github.com/armbian/build/pull/7108)
* [构建自动化:更新许多板的内核测试目标 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7116)
* [构建自动化:调整剩余板的测试目标 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7117)
* [cli：packages：使用 iputils- ping 而不是 intutils- ping · 作者 @amazingfate](https://github.com/armbian/build/pull/7118)
* [rockchip-rk3588：current：将 `rfkill-bt` 设备节点添加到 Radxa Rock-5B · 作者 @alexl83](https://github.com/armbian/build/pull/7114)
* [BananaPi M2S：移除风扇控制（`remove fan control`） · 作者 @pyavitz](https://github.com/armbian/build/pull/7119)
* [网关 AM-GZ80x: `Re-brand as Amper & update u-boot to v2024.04` · 作者 @pyavitz](https://github.com/armbian/build/pull/7113)
* [更新 odroidxu4-current 到 6.6.47 · 作者 @belegdol](https://github.com/armbian/build/pull/7111)
* [rk3588：从 6.11-rc3 向 6.11-rc4 倾斜内核 · 作者 @ColorfulRhino](https://github.com/armbian/build/pull/7109)
* [为 D1 添加 OpenSBI 编译步骤 · 作者 @Randl](https://github.com/armbian/build/pull/7077)
* [Debian Trixie 肉桂:去掉腐烂的包装 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7120)
* [Framework：生成 rootfs 缓存时禁用 armbian 寄存器 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7123)
* [构建( deps): 从 72.1.0 到 72.2.0 的凸起设置工具 · 作者 @dependabot](https://github.com/armbian/build/pull/7107)
* [Framework：以自定义参数扩展软件包安装功能 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7124)
* [将 MESA 扩展修补到 Jammy 用户空间 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7125)
* [Framework：翻过时的 tumpfs 大小 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7126)
* [Mesa 修正仅适用于 arnhf 和 arm64。 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7128)
* [仓库管理: 添加配置驱动 BSP 软件包修改 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7129)
* [局面配置 ayn-odin2 暂时禁用断块构建 · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7134)
* [改进冻结机制和 README · 作者 @igorpecovnik](https://github.com/armbian/build/pull/7133)

## v24.5.5 (2024-25-7)

* 重排 Bananapi M7, Khadas 边缘 2, Orangepi 5, Orangepi 5 +
* 发送 rk35xx-vendor(6.1.75)和 rk35xx-edge(6.10.y)内核到稳定寄存器中

## v24.5.4 (2024-21-7)

* 缩写为 Radxa ROCK5 ITX 图像
* 破损的奥利姆克斯·特里斯的图像
* 将 sunxi64-current 内核发送到稳定仓库
* 将 rk35xx-vendor 内核发送到稳定仓库

## v24.5.3 (2024-01-7)

* 重新调整的 Helios64,因为开发板被移动到支持下
* 将 rockchip64-current 内核发送到稳定仓库

## v24.5.2 (2024-18-6)

* 由于 3D/视频加速支持不足,6.1.y 重新调整了 [Khadas Edge 2 images](https://www.armbian.com/khadas-edge-2/)。
* 由于缺少对 32GB 变体的支持, 缩写为 Orangepi 5 + 图像
* 重排带有新最小图像的 Odroid M1 图像和 KDE 尼翁 桌面
* 添加 Orangepi 5 Pro 图像

## v24.5.1 (2024-25-5)

### Closed projects

* [AR-1759](https://armbian.atlassian.net/browse/AR-1759) 改进 Khadas 的支持
* [AR-1988](https://armbian.atlassian.net/browse/AR-1988) 解决 Rockchip 补丁维护噩梦
* [AR-2087](https://armbian.atlassian.net/browse/AR-2087) 添加功能以冻结 git 资源
* [AR-2095](https://armbian.atlassian.net/browse/AR-2095) 改进对 Radxa Rock S 0 和测试 USB 和以太网的支持
* [AR-2100](https://armbian.atlassian.net/browse/AR-2100) 将 KDE 尼昂 桌面添加到 Armbian Jammy 中
* [AR-2144](https://armbian.atlassian.net/browse/AR-2144) 添加对橙色 Pi 5 Pro 的支持
* [AR-2145](https://armbian.atlassian.net/browse/AR-2145) 向 6.1 添加主线 Panthor 驱动程序
* [AR-2148](https://armbian.atlassian.net/browse/AR-2148) 在供应商内核 5.10 和 6.1 中添加开发板 BananapiM7
* [AR-2153](https://armbian.atlassian.net/browse/AR-2153) 添加开发板 FriendlyElec CM3588 NAS 开发板
* [AR-2156](https://armbian.atlassian.net/browse/AR-2156) 添加对 Radxa ROCK 5 ITX 的支持。
* [AR-2158](https://armbian.atlassian.net/browse/AR-2158) 添加有覆盖的板 Radxa 零 3
* [AR-2171](https://armbian.atlassian.net/browse/AR-2171) 移除 DEBUG\ _KERNEL/DEBUG\INFO 禁用; 强制 EXPERT=y 并带回 CONFIG GPIO SYSFS=y 用于所有内核
* [AR-2172](https://armbian.atlassian.net/browse/AR-2172) 将网格边缘更新为 6.8 内核
* [AR-2173](https://armbian.atlassian.net/browse/AR-2173) 改变 APT 仓库更新方式
* [AR-2174](https://armbian.atlassian.net/browse/AR-2174) Thinkpad-x13s:移除 stev 的内核,切换到 jhovold 的 wip/sc8280xp-6.9。
* [AR-2178](https://armbian.atlassian.net/browse/AR-2178) Fix u-boot 构建 Odroid C1 QQQQ 固定在 Odroid C1 上的机载 Usb 中枢
* [AR-2179](https://armbian.atlassian.net/browse/AR-2179) Phytium 嵌入式:从 phytium repo 更新内核配置
* [AR-2180](https://armbian.atlassian.net/browse/AR-2180) Rockchip-rk3308-current:樱桃派 rk3308b 增加内核 6.6 和 6.8 支持
* [AR-2185](https://armbian.atlassian.net/browse/AR-2185) 切换 odroidxu4-current 内核到 6.6
* [AR-2186](https://armbian.atlassian.net/browse/AR-2186) VIM1S/VIM4:允许在 arm64 平台上建设。
* [AR-2187](https://armbian.atlassian.net/browse/AR-2187) VIM1S/VIM4: 添加对 emc QQ NVME/USB 启动的支持
* [AR-2196](https://armbian.atlassian.net/browse/AR-2196) CLI: 添加命令"dts- check"以验证 dts 文件并全面改进开发板和补丁开发
* [AR-2197](https://armbian.atlassian.net/browse/AR-2197) 添加对胜方的支持 T527 Avaota-A1
* [AR-2203](https://armbian.atlassian.net/browse/AR-2203) Rockchip-rk3308-current:加入支持樱花派 rk3308b。
* [AR-2208](https://armbian.atlassian.net/browse/AR-2208) 更新 sm8250:内核添加电流和 edge 分支 更新 Odin2:添加内核更新 shook 脚本
* [AR-2212](https://armbian.atlassian.net/browse/AR-2212) H96-TVbox-rk3566 带入板
* [AR-2215](https://armbian.atlassian.net/browse/AR-2215) 启用 Khadas 边上的供应商内核分支 2
* [AR-2216](https://armbian.atlassian.net/browse/AR-2216) arm64:swiotlb:如果没有 ZONE\_DMA 需要弹出,则减少默认大小
* [AR-2218](https://armbian.atlassian.net/browse/AR-2218) FriendlyElec CM3588-NAS:设备树修复和改进
* [AR-2222](https://armbian.atlassian.net/browse/AR-2222) Rock-5b: 移动边缘\(只) 到 mainline/Kwiboo u-boot 2024.04
* [AR-2226](https://armbian.atlassian.net/browse/AR-2226) FriendlyElec CM3588 NAS:增加主线内核支持。
* [AR-2227](https://armbian.atlassian.net/browse/AR-2227) mekotronics:主线 u-boot\(next/Kwiboo rk3xxx-2024.04,generic-rk3588_%defconfig\]
* [AR-2229](https://armbian.atlassian.net/browse/AR-2229) rk3588：厂商分支 vendor-boogie-panthor。
* [AR-2230](https://armbian.atlassian.net/browse/AR-2230) rockchip-rk3588:这是厂商布吉日光盘时间\(实验\)
* 从 6.7 到 6.8 的 [AR-2235](https://armbian.atlassian.net/browse/AR-2235) 弹跳 meson64 边缘。
* [AR-2246](https://armbian.atlassian.net/browse/AR-2246) 添加对 Radxa ZERO 3E/3W 的支持。
* [AR-2250](https://armbian.atlassian.net/browse/AR-2250) Rock 4CQQQ:更新和清理启动配置
* [AR-2265](https://armbian.atlassian.net/browse/AR-2265) cli: 重写- <uboot,kernel> 标尺 : 重写仅需要重基的补丁
* [AR-2267](https://armbian.atlassian.net/browse/AR-2267) 添加 SK-AM68 局面支持
* [AR-2270](https://armbian.atlassian.net/browse/AR-2270) rk35xx/rockchip-rk3588:厂商:切换到 armbian/linux-rockchip#rk-6.1-rkr1。
* [AR-2274](https://armbian.atlassian.net/browse/AR-2274) 添加 tqma8mpxl 板支持
* [AR-2276](https://armbian.atlassian.net/browse/AR-2276) cli:引入 rewrite-uboot-patches cli 命令,工作类似于内核 1
* [AR-2281](https://armbian.atlassian.net/browse/AR-2281) 添加 csc hinlink h6xk 板
* [AR-2282](https://armbian.atlassian.net/browse/AR-2282) 内核:为 rk35xx/rk3588/rockchip64/uefi/wsl 启用 NVMe-over-TCPQQQQQ。
* [AR-2289](https://armbian.atlassian.net/browse/AR-2289) qemu-uefi-x86: 具有串行控制台支持的虚拟化环境新板, 内核启动消息
* [AR-2290](https://armbian.atlassian.net/browse/AR-2290) cli:引入内核- dtb cli 命令,只构建 DTB,输出全部预处理 dts 源
* [AR-2291](https://armbian.atlassian.net/browse/AR-2291) cli:引入目录板 cli 命令,用于希望无痛的和有用的 one-board-per-line CSV 输出
* [AR-2292](https://armbian.atlassian.net/browse/AR-2292) 添加板: FriendlyElec CM3588 NAS。
* [AR-2293](https://armbian.atlassian.net/browse/AR-2293) 为新的 6.1-rkr1BSP 供应商内核添加供应商分支,并为 5.10-rkr6BSP 供应商内核保留遗留
* [AR-2294](https://armbian.atlassian.net/browse/AR-2294) 嵌入式 ium:加入支持 4Gb 键盘 Pi
* [AR-2295](https://armbian.atlassian.net/browse/AR-2295) Rockchip RK3588-edge:重写内核补丁和配置对 v6.8-rc6
* [AR-2297](https://armbian.atlassian.net/browse/AR-2297) 自动重构 armbian-firstlogin
* [AR-2299](https://armbian.atlassian.net/browse/AR-2299) 开发 BananaPi M4 0 板块的构建配置
* [AR-2301](https://armbian.atlassian.net/browse/AR-2301) 开发并添加 Ayn Odin2 构建配置
* [AR-2307](https://armbian.atlassian.net/browse/AR-2307) Thinkpad-x13s: 更新到 steev 的 6.7.y; 启用 noble 用户空间; 更新 alsa-ucm-conf 黑客到主控
* [AR-2308](https://armbian.atlassian.net/browse/AR-2308) Debootstrap: 使用最新的 git 用于 Ubuntu/Debian debootstrap 而不是安装主机
* [AR-2322](https://armbian.atlassian.net/browse/AR-2322) 开发 &( 喷出\) aarch64 铬的 PPA
* [AR-2327](https://armbian.atlassian.net/browse/AR-2327) 添加基于 RK3588 的 Cool PI CM5 EVB 支持

### Closed Tasks

* [AR-2043](https://armbian.atlassian.net/browse/AR-2043) armbian-install 应做 rsync - one-file-system。
* [AR-2057](https://armbian.atlassian.net/browse/AR-2057) 启用 mvebu 内核配置中的 DRBD
* [AR-2077](https://armbian.atlassian.net/browse/AR-2077) Orangepi 5:更新内存 blobs
* [AR-2079](https://armbian.atlassian.net/browse/AR-2079) 启用 ssdm 自动日志并应用主题
* [AR-2092](https://armbian.atlassian.net/browse/AR-2092) 不支持的放行投放寄存器
* 用于 Rockchip 的 [AR-2096](https://armbian.atlassian.net/browse/AR-2096) USB Gadget 模式 32 位
* [AR-2101](https://armbian.atlassian.net/browse/AR-2101) 清理桌面包
* [AR-2102](https://armbian.atlassian.net/browse/AR-2102) 调整文件拖曳请求模板
* [AR-2103](https://armbian.atlassian.net/browse/AR-2103) 禁用 Nvidia 专有驱动程序在 x86 上的自动启用
* [AR-2105](https://armbian.atlassian.net/browse/AR-2105) Rockchip 启动符: `Failed to load '...-fixup.scr'\` 和 `Unknown command 'kaslrseed'\`
* [AR-2110](https://armbian.atlassian.net/browse/AR-2110) 内核 6.8 的修补 rtl8723cs
* [AR-2111](https://armbian.atlassian.net/browse/AR-2111) 堆积岩芯 edge 内核到 6.8
* [AR-2112](https://armbian.atlassian.net/browse/AR-2112) 泵 rockchip64 edge 内核到 6.8
* [AR-2131](https://armbian.atlassian.net/browse/AR-2131) 构建失败的 EOS 分布式\(例如 focal\)
* [AR-2132](https://armbian.atlassian.net/browse/AR-2132) 故障在检查 QQXLOOPXQdevice:设备节点不存在和 `$LOOP=\`
* [AR-2135](https://armbian.atlassian.net/browse/AR-2135) 将 Firefly 车站 M2 移至 RK35xx 家。
* [AR-2136](https://armbian.atlassian.net/browse/AR-2136) 从 Radxa 仓库同步 Rock 5 ITX。
* [AR-2137](https://armbian.atlassian.net/browse/AR-2137) 清理和合并 OPi5 Plus 设备树
* [AR-2138](https://armbian.atlassian.net/browse/AR-2138) 添加对橙色 Pi 5 Pro 到 6.1 的支持。
* [AR-2139](https://armbian.atlassian.net/browse/AR-2139) 向 6.1 添加武器 sige1 支援
* [AR-2140](https://armbian.atlassian.net/browse/AR-2140) 将 Radxa 摇滚 5c 支持 6.1
* [AR-2141](https://armbian.atlassian.net/browse/AR-2141) 在所有核心中添加 dynamic-power-coefficient 属性
* 通过添加缺失的承付,将 [AR-2142](https://armbian.atlassian.net/browse/AR-2142) 同步 Panthor 与 drm-misc-next
* [AR-2146](https://armbian.atlassian.net/browse/AR-2146) 将 RKNPU 驱动程序升级为 0.9.6
* [AR-2147](https://armbian.atlassian.net/browse/AR-2147) 清理 Khadas 边缘 2 设备树
* [AR-2149](https://armbian.atlassian.net/browse/AR-2149) 使用 simple-audio-card 为 HDMI 声音为 rk3528
* [AR-2151](https://armbian.atlassian.net/browse/AR-2151) 迁移 Radxa 3.4 分支中与 CM5 相关的部分提交。
* [AR-2152](https://armbian.atlassian.net/browse/AR-2152) 添加缺失的导引 gpio for hinlink h66k
* [AR-2155](https://armbian.atlassian.net/browse/AR-2155) 为车站添加冷却-映射和 pwm-fan 支持 M3。
* [AR-2159](https://armbian.atlassian.net/browse/AR-2159) 允许 FFmpeg 从 HDMI 输入中抓取
* [AR-2160](https://armbian.atlassian.net/browse/AR-2160) 添加 Ubuntu Noble 支持 Rockchip 多媒体扩展
* [AR-2161](https://armbian.atlassian.net/browse/AR-2161) 切换 CM3588 NAS 到 kwiboo uboot
* [AR-2162](https://armbian.atlassian.net/browse/AR-2162) 宣布 Ubuntu Noble 为支持的构建目标
* [AR-2164](https://armbian.atlassian.net/browse/AR-2164) Rockchip rk3588 边缘:添加汉特罗 G1 VDPU 和 RGA2。
* [AR-2165](https://armbian.atlassian.net/browse/AR-2165) Rockchip RK3588 EDGE:从供应商内核添加通用 pwm 覆盖
* [AR-2166](https://armbian.atlassian.net/browse/AR-2166) rk35xx:删除 vendor-boogie-panthor BRANCH;已并入供应商
* [AR-2167](https://armbian.atlassian.net/browse/AR-2167) 多重板: 修正板文件语法 / 缺少 vars\ (固定 JSON 矩阵准备)
* [AR-2168](https://armbian.atlassian.net/browse/AR-2168) VIM1S/VIM4:初始化视频固件符号链接
* [AR-2169](https://armbian.atlassian.net/browse/AR-2169) 仅在桌面中使用 oibaf 和 v4l2 扩展
* [AR-2170](https://armbian.atlassian.net/browse/AR-2170) 将 sid 和 不稳定 作为 Distro 特异性中的同义词.sh
* [AR-2175](https://armbian.atlassian.net/browse/AR-2175) 添加最新的 Ubuntu 开发分支 Oracular
* [AR-2176](https://armbian.atlassian.net/browse/AR-2176) Armsom rk3588 板:使用 radxa 的新 uboot
* [AR-2177](https://armbian.atlassian.net/browse/AR-2177) 嵌入的 Phytium : 更新 phytium u-boot 二进制
* [AR-2182](https://armbian.atlassian.net/browse/AR-2182) 在 rk3588edge 内核上启用和 roid 绑定器支持和机器人容器,如一个盒子或路德机器人
* [AR-2190](https://armbian.atlassian.net/browse/AR-2190) Rockchip:凸起 rk322x u-boot 到 v2024.01,支持 HDMI。
* [AR-2191](https://armbian.atlassian.net/browse/AR-2191) 切换 Radxa u-boot 到最近分支
* [AR-2192](https://armbian.atlassian.net/browse/AR-2192) Odroidn2:u-boot:固定 eMMC 稳定性
* [AR-2198](https://armbian.atlassian.net/browse/AR-2198) Rockchip64:清理 rk3318-box hdmi 补丁
* [AR-2199](https://armbian.atlassian.net/browse/AR-2199) 添加当前嵌入的内核支持
* [AR-2201](https://armbian.atlassian.net/browse/AR-2201) 板: h96 rk3566 HDMI 声音和音频修补
* [AR-2202](https://armbian.atlassian.net/browse/AR-2202) Odin2 使用自定义的 ABL,从 TF 卡的启动
* [AR-2204](https://armbian.atlassian.net/browse/AR-2204) H96-tvbox-3566 设备树修饰与改进: wifi 修饰, 引导和 IR 启用
* [AR-2206](https://armbian.atlassian.net/browse/AR-2206) rk35xx-vendor: 启用 泛日光 gpu 驱动程序
* [AR-2207](https://armbian.atlassian.net/browse/AR-2207) Rockchip64：将 rk3318-box 的 U-Boot 升级到 v2024.01。
* [AR-2209](https://armbian.atlassian.net/browse/AR-2209) Typo:虽然 Fosstodon 是实例,但 Mastodon 是使用的软件。
* [AR-2210](https://armbian.atlassian.net/browse/AR-2210) Rockchip64-edge:在 orangepi rk3399 中添加 pcie 支持。
* [AR-2214](https://armbian.atlassian.net/browse/AR-2214) Rockchip-rk3588-edge: 加入支持 pcie wifi 的功能 opi5b: 添加支持 pcie wifi 的功能 。
* [AR-2217](https://armbian.atlassian.net/browse/AR-2217) rockchip-rk3588-edge: opi5:固定类型 c 并增加支持 GPU。
* [AR-2219](https://armbian.atlassian.net/browse/AR-2219) 解锁代码和来自所有分布的雷鸟
* [AR-2223](https://armbian.atlassian.net/browse/AR-2223) 添加蓝牙支持的蓝魔鬼
* [AR-2231](https://armbian.atlassian.net/browse/AR-2231) Rockchip :重写 dts for rock3c
* [AR-2233](https://armbian.atlassian.net/browse/AR-2233) DE: KDE: 添加包 kscreen
* [AR-2236](https://armbian.atlassian.net/browse/AR-2236) Rockpro64: 凸起 u-boot 到 v2024.04-rc4; 使用 binman 制成的垃圾箱
* [AR-2237](https://armbian.atlassian.net/browse/AR-2237) Fix 为 meson-s4t7 编译内核, 原因是 Khadas 供应商通用 QXQ 驱动器没有启用 DEBUG。
* [AR-2238](https://armbian.atlassian.net/browse/AR-2238) 修复强制内核选项,并让内核配置符合 rewrite-kernel-config
* [AR-2239](https://armbian.atlassian.net/browse/AR-2239) Rockchip RK3588 边缘:为 armsom-sige7,岩石 5a 和 h88k 启用节点。
* [AR-2240](https://armbian.atlassian.net/browse/AR-2240) armsom-sige7:增加 ap6275p wifi 支持。
* [AR-2241](https://armbian.atlassian.net/browse/AR-2241) Rockchip-rk3588-edge:刷新 cpufreq 补丁和 Edge2 的自动风扇控制
* [AR-2242](https://armbian.atlassian.net/browse/AR-2242) GH 动作:将内核变硬化分析
* [AR-2243](https://armbian.atlassian.net/browse/AR-2243) Khadas-vim3l/khadas-vim3: 启用 u-boot 中的网络密件
* [AR-2244](https://armbian.atlassian.net/browse/AR-2244) Rockchip-rk3588-edge: khadas-edge2:增加支持 GPU,并改进显示模式。
* [AR-2245](https://armbian.atlassian.net/browse/AR-2245) 构建脚本: 配置: 检查是否 ROOTFS TYPE 由构建主机支持
* [AR-2247](https://armbian.atlassian.net/browse/AR-2247) 构建内核包时创建 linux-libc-dev
* [AR-2248](https://armbian.atlassian.net/browse/AR-2248) bsp-cli:包括 BOOT \_ SOC 至 /etc/armbian-release 和 bsp-cli hash。
* [AR-2255](https://armbian.atlassian.net/browse/AR-2255) 启用 linux-rk35xx 遗留和供应商的 snd\_aloop 模块
* [AR-2260](https://armbian.atlassian.net/browse/AR-2260) BananaPi M4 零:增加 gpu 和 uart 节点
* [AR-2262](https://armbian.atlassian.net/browse/AR-2262) GH 动作: 内尔硬化分析:不包括 RISC-V 配置
* 扩展 brootfs 图像类型预测大小 [AR-2266](https://armbian.atlassian.net/browse/AR-2266)
* 请求文档时的 [AR-2269](https://armbian.atlassian.net/browse/AR-2269) 扩展 PR 模板
* [AR-2271](https://armbian.atlassian.net/browse/AR-2271) rk35xx-vendor: 添加内核补丁配置
* [AR-2272](https://armbian.atlassian.net/browse/AR-2272) rk35xx-vendor:增加 rk3528 和 lima 驱动支持。
* [AR-2275](https://armbian.atlassian.net/browse/AR-2275) GH 动作:更新 fake-帮助器,并添加一些工作流程中的秘密文件 README.md
* [AR-2277](https://armbian.atlassian.net/browse/AR-2277) u-boot: rewrite/rebase u-boot 补丁为少数板块; 碰碰 odroidm1 和 orangepi3b。
* [AR-2280](https://armbian.atlassian.net/browse/AR-2280) 如果设置了 FORCE USE RAMDISK , 则显示省略 tmpfs 用途的正确理由
* [AR-2286](https://armbian.atlassian.net/browse/AR-2286) BananaPi M4 零:启用 8821cu 和黑名单 rtw88\_8821cu。
* [AR-2287](https://armbian.atlassian.net/browse/AR-2287) lib: 移除旧的启动 QXXLOGO 代码; 保留用于 plymouth 的 png/gif
* [AR-2288](https://armbian.atlassian.net/browse/AR-2288) Rk35xx 供应商内核:添加一些网络驱动程序
* [AR-2296](https://armbian.atlassian.net/browse/AR-2296) meson-6.7:从 6.6 复制补丁。
* [AR-2298](https://armbian.atlassian.net/browse/AR-2298) Prepare-host/host-release: 启用 noble 用于建筑
* [AR-2303](https://armbian.atlassian.net/browse/AR-2303) 内核:用 INSTALL \_ MOD \_ STRIP= 1 调用,所以模块被剥离。
* [AR-2304](https://armbian.atlassian.net/browse/AR-2304) wsl2: arm64: 电流:DRM/FB 的东西,所以 wsl2-arm64 可以用视频和键盘在 HyperV 中使用。
* [AR-2305](https://armbian.atlassian.net/browse/AR-2305) mekotronics 3588:增加 SRC\_CMDLINE,与 u-boot-menu 扩展使用。
* [AR-2306](https://armbian.atlassian.net/browse/AR-2306) khadas-vim3/khadas-vim3l: u-boot v2024.01: 启用更多压缩, kaslr,并通过钩子引导配置选项
* [AR-2324](https://armbian.atlassian.net/browse/AR-2324) 优化 rk3399-firefly 的内核设备树补丁
* [AR-2325](https://armbian.atlassian.net/browse/AR-2325) 给 shellcheck 方向\\(为动态 /dev/null,为静态 \)
* [AR-2328](https://armbian.atlassian.net/browse/AR-2328) 扩展:rk-panthor: mesa-oibaf \+ DEFAULT OVERLAYS="panthor-gpu"
* [AR-2333](https://armbian.atlassian.net/browse/AR-2333) 设置 linux- image 包, 以提供线卫- 模块
* [AR-2335](https://armbian.atlassian.net/browse/AR-2335) 添加铬 v4l2 encoder/decoder udev 规则适用于所有板

### Solved Bugs

* [AR-650](https://armbian.atlassian.net/browse/AR-650) Odroid N2\+ eMMC 上可能的启动问题
* 运行器上的 [AR-1582](https://armbian.atlassian.net/browse/AR-1582) CI 有时会抛出有关环路设备的错误
* [AR-2034](https://armbian.atlassian.net/browse/AR-2034) RockPI-S 在内核上断裂 WiFi > 6.5
* [AR-2045](https://armbian.atlassian.net/browse/AR-2045) 解析扩展 rootfs 加密冲突
* [AR-2070](https://armbian.atlassian.net/browse/AR-2070) VIM1S/VIM4:从 UHS 的闪烁牌只间歇工作。
* [AR-2076](https://armbian.atlassian.net/browse/AR-2076) 固定 MAC 地址在 Orangepi 5 系列
* [AR-2080](https://armbian.atlassian.net/browse/AR-2080) Lightdm 问候器没有壁纸 - 黑色背景
* [AR-2086](https://armbian.atlassian.net/browse/AR-2086) 受监督的家庭助理未能安装在 Khadas VIM1S 上
* [AR-2090](https://armbian.atlassian.net/browse/AR-2090) Debootstrap 又太老了, 不适合最新发布
* [AR-2094](https://armbian.atlassian.net/browse/AR-2094) Build 在 /dev/loop 设备部分测试过程中失败。
* [AR-2097](https://armbian.atlassian.net/browse/AR-2097) GH 动作 : “ Kernel 硬化分析 \\( pill request\) ” kconfig-hardened-check : 没有这样的文件或目录。
* [AR-2098](https://armbian.atlassian.net/browse/AR-2098) 种子生成失败
* [AR-2121](https://armbian.atlassian.net/browse/AR-2121) RockPi-S WiFi 在内核的 Q6.7 上再次断裂
* [AR-2125](https://armbian.atlassian.net/browse/AR-2125) Deboostrap trixie 在阶段 2 失败
* [AR-2143](https://armbian.atlassian.net/browse/AR-2143) Fix 橙色 Pi 5 + 平均载荷 1
* [AR-2150](https://armbian.atlassian.net/browse/AR-2150) 解决在中断处理时出现的僵局问题
* [AR-2154](https://armbian.atlassian.net/browse/AR-2154) 恢复运行时的 rk356X 固定 CEC
* [AR-2157](https://armbian.atlassian.net/browse/AR-2157) Rock-5a: 调下数据屏幕以修正 emmc 兼容性
* [AR-2163](https://armbian.atlassian.net/browse/AR-2163) 恢复 armbian-config 桌面图标
* [AR-2181](https://armbian.atlassian.net/browse/AR-2181) Rockchip 摇滚 5C:用已禁用的 rkvdec 节点修复 RK3582
* [AR-2183](https://armbian.atlassian.net/browse/AR-2183) 在 v2024.01 u-boot 释放上为 1.5GB 橙色 Pi 零 3 板固定内存大小检测
* [AR-2184](https://armbian.atlassian.net/browse/AR-2184) rockchip64:因主线补丁而重修 Drm Hunk
* [AR-2188](https://armbian.atlassian.net/browse/AR-2188) 使 debian/trixie 重新可以脱落
* [AR-2189](https://armbian.atlassian.net/browse/AR-2189) Fix PCIe 用于 RK35xxQQQFix ROCK5A PCIe 设备树
* [AR-2193](https://armbian.atlassian.net/browse/AR-2193) Noble 脱落和脱落的 pyelftools 的主机修复
* [AR-2200](https://armbian.atlassian.net/browse/AR-2200) 为 H96 tvbox 修复损坏的设备树 3566
* [AR-2205](https://armbian.atlassian.net/browse/AR-2205) 修复未在 Udoo 四边的港口 USB
* [AR-2211](https://armbian.atlassian.net/browse/AR-2211) Ramlog: 硬化 Zram 安装
* [AR-2213](https://armbian.atlassian.net/browse/AR-2213) 恢复 Rock Pi S 上的无线功能
* [AR-2220](https://armbian.atlassian.net/browse/AR-2220) Rockchip:更新 DTS 补丁用于 OrangepiR1+
* [AR-2221](https://armbian.atlassian.net/browse/AR-2221) riscv64: fixes/skips 建(山) Docker\] ON riscv64
* 禁用 [AR-2224](https://armbian.atlassian.net/browse/AR-2224) 在 Armbian Noble 上的 mtd 工具用于 armhf 架构
* [AR-2225](https://armbian.atlassian.net/browse/AR-2225) 修复破损的用户空间包依赖性和小优化性
* [AR-2228](https://armbian.atlassian.net/browse/AR-2228) RTW88:由于上游变化导致的 6.x.y 补丁调整。
* [AR-2232](https://armbian.atlassian.net/browse/AR-2232) Raspberry 5 启用更快的内存访问时, 启动有问题
* [AR-2234](https://armbian.atlassian.net/browse/AR-2234) BananaPi CM4/M2S:单元上的风扇在不断运行,所以让我们设定热出行点
* [AR-2252](https://armbian.atlassian.net/browse/AR-2252) Rockchip RK3588 边缘: 修补错误的 gpu 节点补丁
* [AR-2253](https://armbian.atlassian.net/browse/AR-2253) Rockchip RK3588 边: 改进显示模式支持
* [AR-2273](https://armbian.atlassian.net/browse/AR-2273) Xiaomi elish fix 6.7: 修复破损的 dsi 面板
* [AR-2283](https://armbian.atlassian.net/browse/AR-2283) 从寄存器管理工具中删除硬码默认值
* [AR-2285](https://armbian.atlassian.net/browse/AR-2285) BananaPi的若干小修补 M4 0
* [AR-2300](https://armbian.atlassian.net/browse/AR-2300) Rockchip RK3588 边缘: Orangepi 5 +e:固定 USB3 主机
* [AR-2309](https://armbian.atlassian.net/browse/AR-2309) 解决无线驱动器中的小问题 RTW88: RTL8822/21CU 代码
* [AR-2311](https://armbian.atlassian.net/browse/AR-2311) Meson64: 修复 Libre 计算机 Lafrite 启动失败
* [AR-2323](https://armbian.atlassian.net/browse/AR-2323) 解决 Armbian Noble 与 Rockchip VPU 扩展不兼容
* [AR-2326](https://armbian.atlassian.net/browse/AR-2326) Radxa rock-5c: 将无线接口名称重命名为静态的
* [AR-2329](https://armbian.atlassian.net/browse/AR-2329) 添加新用户以渲染组, 否则非根用户在 RK3399 上没有访问权限 / dev/dri/renderD128
* [AR-2334](https://armbian.atlassian.net/browse/AR-2334) 解决 armbian-config 的依赖问题。

### Closed Sub-task

* [AR-2082](https://armbian.atlassian.net/browse/AR-2082) 使初始设备树能够使大多数部件工作\(USB2,USB3,SD 等)。
* [AR-2083](https://armbian.atlassian.net/browse/AR-2083) 添加 C 类型支持
* [AR-2084](https://armbian.atlassian.net/browse/AR-2084) 使 AP6275P 工作于上游内核
* [AR-2085](https://armbian.atlassian.net/browse/AR-2085) 添加 Khadas Edge2 对上游 Khadas MCU 驱动程序的支持

## v24.2.6 (2024-6-5)

* 为 [Bananapi CM40IO](https://www.armbian.com/bananapicm4io/), [Bananapi M7](https://www.armbian.com/bananapi-m7/) 重新创建的图像

## v24.2.5 (2024-4-2)

* 由于一个 [bug](https://github.com/armbian/build/pull/6461) 而为 [Rpi5](https://www.armbian.com/rpi5b/) 重新创建的图像

## v24.2.4 (2024-3-12)

* 新增 KDE 尼翁 6 桌面镜像,用于通用 UEFI 目标, Orangepi 5 / 5+ (带有新的供应商内核 6.1.y)和 Odroid M1

## v24.2.3 (2024-2-26)

* 为 [Bigtreetech CB1](https://www.armbian.com/bigtreetech-cb1/) 重新创建的图像

## v24.2.1 (2024-02-18)

### Closed projects

* [AR-1657](https://armbian.atlassian.net/browse/AR-1657) 地址 DNS 与 Debian Bookworm 解决
* [AR-1797](https://armbian.atlassian.net/browse/AR-1797) 自动测试: 安装所有定义的内核
* [AR-1888](https://armbian.atlassian.net/browse/AR-1888) 为 vim1s 和 vim4 修复缓冲 hdmi 控制台。
* [AR-1988](https://armbian.atlassian.net/browse/AR-1988) 解决 Rockchip 补丁维护噩梦
* [AR-2061](https://armbian.atlassian.net/browse/AR-2061) 添加 Orangepi Zero3
* [AR-2062](https://armbian.atlassian.net/browse/AR-2062) 混合刀锋 3 重构 / rockchip-rk3588 边缘 6.7
* [AR-2063](https://armbian.atlassian.net/browse/AR-2063) 添加新的 ASUS Tinker-Edge-R 板
* [AR-2064](https://armbian.atlassian.net/browse/AR-2064) Khadas VIM1S & VIM4 - 5.15 内核突起
* [AR-2065](https://armbian.atlassian.net/browse/AR-2065) 添加 Xiaomi Mi10\( umi\) 支持
* [AR-2066](https://armbian.atlassian.net/browse/AR-2066) aml-s9xx-box:将 u-boot-s905x2-s922 更新为 u-boot 版本的 2024.01。

### Closed Tasks
* [AR-1879](https://armbian.atlassian.net/browse/AR-1879) JetHome:更新 u-boot 至 2023.10
* [AR-1985](https://armbian.atlassian.net/browse/AR-1985) 生成显示下载链接的新功能
* [AR-1990](https://armbian.atlassian.net/browse/AR-1990) 移动从 Odroid M1 被遗忘的重叠
* [AR-2033](https://armbian.atlassian.net/browse/AR-2033) 将 JetHub H1/D1 wifi 司机从 rtw88 恢复给供应商
* [AR-1552](https://armbian.atlassian.net/browse/AR-1552) 喷气管设备的重置支持
* [AR-1696](https://armbian.atlassian.net/browse/AR-1696) Khadas Edge\(RK3399\) 名称和图片错误
* [AR-1737](https://armbian.atlassian.net/browse/AR-1737) 将 Odroid M1 合并为 rockchip64 家族
* [AR-1870](https://armbian.atlassian.net/browse/AR-1870) Git 绕行失败
* [AR-1925](https://armbian.atlassian.net/browse/AR-1925) 移动 wifi-4003-uwe5622-adjust-for-rockchip 到无线区域
* [AR-1984](https://armbian.atlassian.net/browse/AR-1984) 移动活的补丁到扩展名
* [AR-2000](https://armbian.atlassian.net/browse/AR-2000) 几个小维护任务
* [AR-2004](https://armbian.atlassian.net/browse/AR-2004) 在构建框架中添加 UbuntuNoble
* [AR-2005](https://armbian.atlassian.net/browse/AR-2005) 将所有当前内核更新到 6.6 LTS。
* [AR-2012](https://armbian.atlassian.net/browse/AR-2012) 请在所有图像中将 dpkg 供应商设置为 Armbian。
* [AR-2016](https://armbian.atlassian.net/browse/AR-2016) 的补丁集用于 Rockchip\(32b\)需要移植到 6.7
* [AR-2017](https://armbian.atlassian.net/browse/AR-2017) Rockchip 64b 的补丁集需要移植到 6.7
* [AR-2021](https://armbian.atlassian.net/browse/AR-2021) 添加主助手扩展
* [AR-2032](https://armbian.atlassian.net/browse/AR-2032) LVM 支持,CRYPTROOT 和当前执行。
* [AR-2035](https://armbian.atlassian.net/browse/AR-2035) 云-Init Supprot 和 Armbian 优先
* [AR-2050](https://armbian.atlassian.net/browse/AR-2050) 添加支持 Radxa Rock S 0

### Solved Bugs

* [AR-1704](https://armbian.atlassian.net/browse/AR-1704) Bookworm Gnome 缺少带有光线的壁纸
* [AR-1735](https://armbian.atlassian.net/browse/AR-1735) 命令点球壳似乎被打破
* [AR-1813](https://armbian.atlassian.net/browse/AR-1813) Orangepi 1 未提出 NIC。
* [AR-1861](https://armbian.atlassian.net/browse/AR-1861) 无线补丁的哈兴似乎不起作用
* 高分辨率显示的 [AR-1908](https://armbian.atlassian.net/browse/AR-1908) Khadas VIM3 问题
* [AR-1915](https://armbian.atlassian.net/browse/AR-1915) Extlinux / Khadas Edge 2 安装到 emMC 失败
* [AR-1933](https://armbian.atlassian.net/browse/AR-1933) 修复 GitHub 标签异常
* [AR-1981](https://armbian.atlassian.net/browse/AR-1981) Edge Kernel\(6.6.x\) 中断 WiFi 和蓝牙支持 RockPI-S
* [AR-1987](https://armbian.atlassian.net/browse/AR-1987) 删除 BSP 包时出错
* [AR-2003](https://armbian.atlassian.net/browse/AR-2003) Raspberry Pi 5 的所有构建都无法进入桌面。
* [AR-2007](https://armbian.atlassian.net/browse/AR-2007) 修正 armbian.list.disabled 存在
* [AR-2009](https://armbian.atlassian.net/browse/AR-2009) 不支持来自 USERPATCHES 的扩展 PATH
* [AR-2010](https://armbian.atlassian.net/browse/AR-2010) 删除断裂的符号链接
* [AR-2020](https://armbian.atlassian.net/browse/AR-2020) RK35xx 正在寻找 rk35xx 配置
* [AR-2027](https://armbian.atlassian.net/browse/AR-2027) 压缩图像上传到 GitHub 发布失败
* [AR-2034](https://armbian.atlassian.net/browse/AR-2034) RockPI-S 在内核上断裂 WiFi > 6.5
* [AR-2038](https://armbian.atlassian.net/browse/AR-2038) KHADAS OOWOW BOARD ID 未设置,不能使用 image-output-oowow。
* [AR-2051](https://armbian.atlassian.net/browse/AR-2051) 所有已安装的系统单元均在第一个启动时强制启用
* [AR-2052](https://armbian.atlassian.net/browse/AR-2052) 肉桂桌面在 vim4 上不起作用
* [AR-2053](https://armbian.atlassian.net/browse/AR-2053) 桌面环境需要很长时间才能加载到 vim4 上
* [AR-2054](https://armbian.atlassian.net/browse/AR-2054) 图像需要很多时间来加载 vim1s/vim4 bookworm 图像

## v23.11.3 (2023-12-20)

* [缺陷修复：Raspberry Pi 5 上的一些桌面镜像没有装入桌面](https://github.com/armbian/build/commit/a82589e683471911cad04f4d4615bb6a3656eb85).

## v23.11.2 (2023-12-18)

* 由于开发板支持状态变化,增加了 Raspberry Pi 5,Odroid N2/N2+,Odroid M1 的标准支持图像。
* 由于多个错误修正(详细请检查承诺日志/通讯),重新创建了 Raspberry Pi 4,Nanopi R4S,Orangepi Zero2 的图像。

## v23.11.1 (2023-11-30)

### Closed projects

* [AR-1702](https://armbian.atlassian.net/browse/AR-1702) 切换默认登录管理器
* [AR-1886](https://armbian.atlassian.net/browse/AR-1886) 应拉取请求启用文物创建
* [AR-1924](https://armbian.atlassian.net/browse/AR-1924) 添加对 Hikey 960 的支持
* [AR-1928](https://armbian.atlassian.net/browse/AR-1928) K3:将 edge 内核更新到 v6.5。
* [AR-1929](https://armbian.atlassian.net/browse/AR-1929) 新 Armbian 壁纸
* [AR-1930](https://armbian.atlassian.net/browse/AR-1930) 添加 orangepi3b 构建配置
* [AR-1940](https://armbian.atlassian.net/browse/AR-1940) 添加 edge 内核支持 NanoPi R6S/R6C
* [AR-1941](https://armbian.atlassian.net/browse/AR-1941) 重修 ac200 补丁和配置,用于当前和 edge 内核。
* [AR-1943](https://armbian.atlassian.net/browse/AR-1943) 添加对 TI SK-TDA4VM 开发板的初始支持
* [AR-1951](https://armbian.atlassian.net/browse/AR-1951) 添加新设备 xiaomi-elish
* [AR-1957](https://armbian.atlassian.net/browse/AR-1957) 改进标签系统 - 重构标签逻辑
* [AR-1958](https://armbian.atlassian.net/browse/AR-1958) rk3588:配置 UEFI \_ EDK2 \_ BOARD \_ ID 所有 UEFI 支持的板
* [AR-1959](https://armbian.atlassian.net/browse/AR-1959) 使用 GHPROXY ADDRESS 定制 ghproxy url

### Closed Tasks

* [AR-1784](https://armbian.atlassian.net/browse/AR-1784) 移除主线中的 FriendlyElec 供应商“ 司机” 补丁
* [AR-1907](https://armbian.atlassian.net/browse/AR-1907) 在 JetHub D1QQQQQQ 中添加用于深层支持的最新补丁
* 无法编译结壳的 [AR-1811](https://armbian.atlassian.net/browse/AR-1811) 丢弃主机 OS- es
* [AR-1882](https://armbian.atlassian.net/browse/AR-1882) 清理剩余遗产 Rockchip 内核
* [AR-1897](https://armbian.atlassian.net/browse/AR-1897) KDE 建筑似乎缺少特性
* [AR-1913](https://armbian.atlassian.net/browse/AR-1913) 删除中流内核
* [AR-1919](https://armbian.atlassian.net/browse/AR-1919) 更改支持状态为多个选择
* [AR-1942](https://armbian.atlassian.net/browse/AR-1942) 为 Tanix 添加开发板配置 TX6 tvbox
* [AR-1944](https://armbian.atlassian.net/browse/AR-1944) 添加对 Inovato Quadra 的支持
* [AR-1945](https://armbian.atlassian.net/browse/AR-1945) hinlink-h28k\[新板\]:支持新的 SoC Rockchip rk3528。
* [AR-1946](https://armbian.atlassian.net/browse/AR-1946) rockchip64/edge 6.6.y:从 rpi 更新覆盖配置补丁
* [AR-1947](https://armbian.atlassian.net/browse/AR-1947) meson-s4t7: 添加选项强制 16x9 显示分辨率
* [AR-1948](https://armbian.atlassian.net/browse/AR-1948) meson-s4t7: 添加系统化服务, 以自动模式启用风扇
* [AR-1949](https://armbian.atlassian.net/browse/AR-1949) mekotronics-r58x-pro.wip: 添加新板 Mekotronics R58X-Pro
* [AR-1950](https://armbian.atlassian.net/browse/AR-1950) mixtile-blade3: 启用 pci3x4 nvme 启动器\(需要 u.2 - > m. 2 适配器 来自 blade3 案件工具包\)
* [AR-1952](https://armbian.atlassian.net/browse/AR-1952) 更新摇滚 CM5 I/O 板配置\(#5866\)
* [AR-1953](https://armbian.atlassian.net/browse/AR-1953) 为 KDE 添加设置和更新器
* [AR-1954](https://armbian.atlassian.net/browse/AR-1954) 添加开发板 ArmSoM-w3; 带有 uboot- patch 和更新的 blobs
* [AR-1956](https://armbian.atlassian.net/browse/AR-1956) Rockchip64:清理所有 EOL 内核的存档
* [AR-1960](https://armbian.atlassian.net/browse/AR-1960) VIM1S/VIM4: 添加蓝牙支持
* [AR-1969](https://armbian.atlassian.net/browse/AR-1969) BPI-CM4:加入支持波浪 cm4-io-base-b。
* [AR-1970](https://armbian.atlassian.net/browse/AR-1970) BPI-CM4: 通过覆盖在波浪基板上启用 usb 支持
* [AR-1971](https://armbian.atlassian.net/browse/AR-1971) BPI-SM1:删除 UARTQQQB 重叠。
* [AR-1972](https://armbian.atlassian.net/browse/AR-1972) BPI-SM1: 添加 UARTQQQA"pin-ctrl: cts rts"
* [AR-1973](https://armbian.atlassian.net/browse/AR-1973) 显示管理器与桌面对齐
* [AR-1974](https://armbian.atlassian.net/browse/AR-1974) 添加 Ubuntu 人文建筑目标
* 用于 Waydroid 和 Redroid 支持的 [AR-1979](https://armbian.atlassian.net/browse/AR-1979) 更新内核配置
* [AR-1980](https://armbian.atlassian.net/browse/AR-1980) Xiaomi-elish: 撞向内核 6.7-rc2
* [AR-1983](https://armbian.atlassian.net/browse/AR-1983) xiaomi-elish:添加类型 c pd 支持

### Solved Bugs

* [AR-1641](https://armbian.atlassian.net/browse/AR-1641) 简单 drm 模块防止马里 G-31 硬件加速
* [AR-1832](https://armbian.atlassian.net/browse/AR-1832) x13s 错误带有 bash: 行 1: add-apt-repository: 命令未找到
* [AR-1866](https://armbian.atlassian.net/browse/AR-1866) UWE5622 驱动器在 6.5.y 上断裂。
* [AR-1876](https://armbian.atlassian.net/browse/AR-1876) 浅色克隆 CI 正在因不活动而禁用
* [AR-1911](https://armbian.atlassian.net/browse/AR-1911) Raspberry Pi, 升级失败
* [AR-1923](https://armbian.atlassian.net/browse/AR-1923) Rockchip 内核编译断开
* [AR-1932](https://armbian.atlassian.net/browse/AR-1932) 更新 Orangepi R1 \+ LTS 的固件。
* [AR-1936](https://armbian.atlassian.net/browse/AR-1936) Khadas Vim1s: 固定显示输出
* [AR-1938](https://armbian.atlassian.net/browse/AR-1938) xradio:为 6.1QQQQ 固定编译
* [AR-1961](https://armbian.atlassian.net/browse/AR-1961) rangepi3lts: 通过系统化服务加载 wifi 模块,否则会崩溃
* [AR-1962](https://armbian.atlassian.net/browse/AR-1962) 恢复每个 ATA 端口的 LED 触发器, 显示磁盘在 mvebu 边缘的活性
* [AR-1963](https://armbian.atlassian.net/browse/AR-1963) 固定断裂的 HDMI 输出在 rk3328 上
* [AR-1964](https://armbian.atlassian.net/browse/AR-1964) 橙色 Pi 3 LTS:一些用户在 6.x 内核上断开的 Fix ethernet
* [AR-1965](https://armbian.atlassian.net/browse/AR-1965) Fix LicheePi 4A 音频问题
* [AR-1966](https://armbian.atlassian.net/browse/AR-1966) Khadas Vim1s: 关闭和再次打开后未检测到的固定显示器
* [AR-1967](https://armbian.atlassian.net/browse/AR-1967) Xiaomi-elish: 更新 6.6 的配置,并修补一个蓝牙配对问题
* [AR-1968](https://armbian.atlassian.net/browse/AR-1968) 启动符: meson-s4t7: 固定在 ubuntu 上的启动符
* [AR-1976](https://armbian.atlassian.net/browse/AR-1976) VIM1S: emmc 23.8.4 安装在使用β仓库运行升级后失败启动
* NetPlan 的 [AR-1977](https://armbian.atlassian.net/browse/AR-1977) 默认渲染器没有设置在 Debian 变体上
* [AR-1982](https://armbian.atlassian.net/browse/AR-1982) rockpi-s 仍然使用 ifconfig 来设置 wlan MAC 地址

## v23.08.5 (2023-10-11)

* 重新生成 Khadas VIM4 的镜像。

### Solved Bugs

* [AR-1887](https://armbian.atlassian.net/browse/AR-1887) 为 VIM4 添加扇形支持(fan.service)。
* [AR-1893](https://armbian.atlassian.net/browse/AR-1893) Fix wifi 不工作于 VIM4N。

## v23.08.4 (2023-10-09)

* Khadas VIM1S, Khadas VIM4 的重现图像

### Solved Bugs

* [AR-1894](https://armbian.atlassian.net/browse/AR-1894) HDMI 不工作在 Armbian 图像上 VIM1S 和 VIM4. 它的固定和工作在目前基于 Debian 的图像上大多数显示器上, Ubuntu 图像也将很快固定。
* [AR-1895](https://armbian.atlassian.net/browse/AR-1895) Fix HDMI 显示器关闭后无法工作,在 VIM1S 上再次运行。

## v23.08.3 (2023-09-20)

* NanoPi Duo, 橘皮零, 橘皮零 2, 橘皮 3 LTS 的再现图像。

### Closed Tasks

* [AR-1506](https://armbian.atlassian.net/browse/AR-1506) 重修了 AC200 支持 Allwinner 电流和 edge 内核

### Solved Bugs

* [AR-1280](https://armbian.atlassian.net/browse/AR-1280) Xradio xr819 无线驱动器在 Allwinner 电流和 edge 内核中不可用
* [AR-1833](https://armbian.atlassian.net/browse/AR-1833) 缓慢的网络速度 由 iperf3 和坚果在 Allwinner 板上报告,配有 Gigabit NIC
* [AR-1866](https://armbian.atlassian.net/browse/AR-1866) Unisoc UWE5622 无线驱动程序 Allwinner 遗留,电流和 edge 内核中没有

## v23.08.2 (2023-09-11)

* Orangepi 5+, Bananapi M1 的重现图像

## v23.08.1 (2023-09-01)

### Closed projects

* [AR-1690](https://armbian.atlassian.net/browse/AR-1690) 在 Allwinner 板上添加结晶以启用电源管理功能
* [AR-1700](https://armbian.atlassian.net/browse/AR-1700) 添加对 BPi 上最近存储芯片的支持 M5
* [AR-1723](https://armbian.atlassian.net/browse/AR-1723) 后港 Bananapi CM4 到内核 6.1 LTS。
* [AR-1744](https://armbian.atlassian.net/browse/AR-1744) 提供正式的 Distro 升级
* [AR-1838](https://armbian.atlassian.net/browse/AR-1838) 添加 armbian-gaming 作为扩展名
* [AR-1841](https://armbian.atlassian.net/browse/AR-1841) 引入 grub-with-dtb 扩展
* [AR-1842](https://armbian.atlassian.net/browse/AR-1842) 添加 Lenovo X13S 作为 WIP 开发板
* [AR-1843](https://armbian.atlassian.net/browse/AR-1843) Khadas VIM3/VIM3L u-boot 23.07-rc4 SPI-NOR/MTD 启动支持
* [AR-1850](https://armbian.atlassian.net/browse/AR-1850) Odroid M1 de-infest Petitboot & 使用 Kwiboo 的 2023.10-rc2 + mac u-boot

### Closed Tasks

* [AR-1647](https://armbian.atlassian.net/browse/AR-1647) 启用 sunxi64 中缺失的模块
* [AR-1718](https://armbian.atlassian.net/browse/AR-1718) 优化图像下载构建列表
* [AR-1719](https://armbian.atlassian.net/browse/AR-1719) 在 Bananapi CM4 上添加和测试 4G PCI 调制解调器
* [AR-1722](https://armbian.atlassian.net/browse/AR-1722) 调整 Bananapi WiKi 页
* [AR-1725](https://armbian.atlassian.net/browse/AR-1725) 更新 CM4 下载页面
* [AR-1726](https://armbian.atlassian.net/browse/AR-1726) 在自动测试设施中添加 CM4
* [AR-1728](https://armbian.atlassian.net/browse/AR-1728) 检查是否正在生成适当的构建目标
* [AR-1730](https://armbian.atlassian.net/browse/AR-1730) 制作一张带有模块的 CM4 的雇用照片。
* [AR-1780](https://armbian.atlassian.net/browse/AR-1780) 调整 u-boot 补丁以正确应用
* [AR-1803](https://armbian.atlassian.net/browse/AR-1803) 在所有内核上启用 MT7921U 无线驱动程序
* [AR-1806](https://armbian.atlassian.net/browse/AR-1806) 生成所有在目标中宣告的图像. yaml 用于单个设备
* [AR-1807](https://armbian.atlassian.net/browse/AR-1807) 测试数据可视化 JSON / PHP / HTML。
* [AR-1824](https://armbian.atlassian.net/browse/AR-1824) 将 Debian riscv64 移出港口,作为其非 1st 类公民
* [AR-1826](https://armbian.atlassian.net/browse/AR-1826) 时区选择因国家状况而过于封闭
* [AR-1834](https://armbian.atlassian.net/browse/AR-1834) 将 gnome 计算器添加到默认的软件包底部
* [AR-1836](https://armbian.atlassian.net/browse/AR-1836) 添加 SPI 启动支持 Rock5A
* [AR-1837](https://armbian.atlassian.net/browse/AR-1837) 添加Orange Pi加法
* [AR-1839](https://armbian.atlassian.net/browse/AR-1839) 引入 PASTE URL 方便更改所用的粘贴服务
* [AR-1840](https://armbian.atlassian.net/browse/AR-1840) 向 Nanopi 添加 pwm-fan 支持 R4S
* [AR-1844](https://armbian.atlassian.net/browse/AR-1844) NanoPi Duo2:启用电源按钮和醚网
* [AR-1845](https://armbian.atlassian.net/browse/AR-1845) 添加蓝牙- hciattach 扩展到橙色 Pi 5
* [AR-1846](https://armbian.atlassian.net/browse/AR-1846) 添加 Collabora rockchip-rk3588 主线分支
* [AR-1847](https://armbian.atlassian.net/browse/AR-1847) 添加 Radxa CM5 与 I/O 板
* [AR-1848](https://armbian.atlassian.net/browse/AR-1848) 固定热监测在 6.1 内核中
* [AR-1849](https://armbian.atlassian.net/browse/AR-1849) NanoPC-T6 Collabora:加入 PCIe 3  。
* [AR-1851](https://armbian.atlassian.net/browse/AR-1851) 添加 Debian Trixie 主机和目标支持

### Solved Bugs

* 网页下载中缺少 [AR-1539](https://armbian.atlassian.net/browse/AR-1539) XFCE 图像 Rpi
* [AR-1570](https://armbian.atlassian.net/browse/AR-1570) /etc/armbian-\(图像\) - 释放中的不完整信息
* [AR-1684](https://armbian.atlassian.net/browse/AR-1684) 突触搜索超慢
* [AR-1707](https://armbian.atlassian.net/browse/AR-1707) 夜行图像不是用β寄存器构建的。
* [AR-1724](https://armbian.atlassian.net/browse/AR-1724) CM4: 机载 WiFi 和蓝牙不工作
* [AR-1729](https://armbian.atlassian.net/browse/AR-1729) 用户 patches 对序列. conf 的支持似乎已中断
* [AR-1764](https://armbian.atlassian.net/browse/AR-1764) 一些 Allwinner 32bit 板挂在启动处
* [AR-1765](https://armbian.atlassian.net/browse/AR-1765) 重现在 23.05 发布中缺失的图像
* 下载页面断开的 [AR-1771](https://armbian.atlassian.net/browse/AR-1771) Rockpi4cQQQQQQ 链接
* [AR-1772](https://armbian.atlassian.net/browse/AR-1772) RockPI-S 串行控制台移除按键
* [AR-1787](https://armbian.atlassian.net/browse/AR-1787) 直接安装 Khadas Vim3 图像到 emMC 失败
* [AR-1798](https://armbian.atlassian.net/browse/AR-1798) Orangepi 3 / LTS 和 Nanopi 黑色 5 不启动
* 图像组装过程中可能存在的错误 [AR-1802](https://armbian.atlassian.net/browse/AR-1802)
* [AR-1814](https://armbian.atlassian.net/browse/AR-1814) 安装 M2PRO 到 EMMC 失败从 EMMC 启动
* [AR-1817](https://armbian.atlassian.net/browse/AR-1817) 在所有内核上启用 MT7915E 无线驱动程序
* [AR-1835](https://armbian.atlassian.net/browse/AR-1835) mkfs.vfat 命令在最小图像中缺失

## v23.05.24 (2023-08-02)

* 重现图像用于:香蕉 M2S,Odroid C2,Khadas VIM3

## v23.05.2 (2023-06-06)

* [AR-1765](https://armbian.atlassian.net/browse/AR-1765) 在 23.05 发行中重现为 broken/missing 的图像

## v23.05.1 (2023-05-31)

## Closed projects

* [AR-1516](https://armbian.atlassian.net/browse/AR-1516) 清洁的基部桌面
* [AR-1536](https://armbian.atlassian.net/browse/AR-1536) 清理 CLI 包列表
* [AR-1543](https://armbian.atlassian.net/browse/AR-1543) 更新 RK35xx 遗产内核到 5.10
* [AR-1546](https://armbian.atlassian.net/browse/AR-1546) 将所有 RK3588 合并在一个内核下
* [AR-1549](https://armbian.atlassian.net/browse/AR-1549) 统一架构定义
* [AR-1557](https://armbian.atlassian.net/browse/AR-1557) 清理和调整 CLI 软件包基础
* [AR-1567](https://armbian.atlassian.net/browse/AR-1567) 生成 JSON 矩阵
* [AR-1625](https://armbian.atlassian.net/browse/AR-1625) 扩展 JSON 生成支持构建矩阵\ (es\)
* [AR-1639](https://armbian.atlassian.net/browse/AR-1639) 启用 armbian-config ORAS 缓存
* [AR-1693](https://armbian.atlassian.net/browse/AR-1693) 测试即将发布的图像 23.05 尽可能多
* [AR-1700](https://armbian.atlassian.net/browse/AR-1700) 添加对 BPi 上最近存储芯片的支持 M5
* [AR-1748](https://armbian.atlassian.net/browse/AR-1748) 生成粘贴话题,并指示如何升级为 Bookworm

## Closed Task

* [AR-241](https://armbian.atlassian.net/browse/AR-241) 从包装中删除 NAND 黑客
* [AR-345](https://armbian.atlassian.net/browse/AR-345) 标签 trigger/workflow 发行给 jira
* [AR-773](https://armbian.atlassian.net/browse/AR-773) 添加支持和错误报告 URL 到 /etc/os-release
* [AR-1512](https://armbian.atlassian.net/browse/AR-1512) 切换 Docker 牵引到 armbian/cache 存储器
* [AR-1526](https://armbian.atlassian.net/browse/AR-1526) UWE5622 驱动程序整合为 rockchip64
* [AR-1542](https://armbian.atlassian.net/browse/AR-1542) 添加分布式的架构属性
* [AR-1573](https://armbian.atlassian.net/browse/AR-1573) 将 UEFI 内核移到 6.2 , 将当前移到遗留。
* [AR-1574](https://armbian.atlassian.net/browse/AR-1574) 将 Rpi 内核移到 6.2 , 将当前移到遗留
* [AR-1575](https://armbian.atlassian.net/browse/AR-1575) 移动 Odroid M1 到 6.2.y
* [AR-1577](https://armbian.atlassian.net/browse/AR-1577) 将 mvebu edge 内核移到 6.2, 当前到 6.1, 当前到遗留
* [AR-1590](https://armbian.atlassian.net/browse/AR-1590) 在最小图像中添加另一个软件包
* [AR-1591](https://armbian.atlassian.net/browse/AR-1591) Armbian buster xfce 图像构建在安装包时失败 numix-icon-theme-circle
* [AR-1593](https://armbian.atlassian.net/browse/AR-1593) 在文件中添加并调整\(c\)
* [AR-1598](https://armbian.atlassian.net/browse/AR-1598) 最小构件缺少 apt- utils 套件
* [AR-1601](https://armbian.atlassian.net/browse/AR-1601) 在最小包中添加 sudo、 wget 和 htop
* [AR-1602](https://armbian.atlassian.net/browse/AR-1602) 为终端 Emoji 支持添加 `fonts-noto-color-emoji\`
* [AR-1620](https://armbian.atlassian.net/browse/AR-1620) 有效删除 Ubuntu PRO 广告
* [AR-1627](https://armbian.atlassian.net/browse/AR-1627) 自动清理嵌入器图像
* 无法创建包含数字的用户名 [AR-1642](https://armbian.atlassian.net/browse/AR-1642)
* [AR-1645](https://armbian.atlassian.net/browse/AR-1645) 安装器应该以同样的方式处理输入
* [AR-1651](https://armbian.atlassian.net/browse/AR-1651) 将 DebianBookworm 改为支持的目标
* [AR-1655](https://armbian.atlassian.net/browse/AR-1655) 在剩余的内核上启用 CONFIG EXFAT FS
* 如果内核配置发生变化, 执行构建列车 [AR-1656](https://armbian.atlassian.net/browse/AR-1656)
* [AR-1660](https://armbian.atlassian.net/browse/AR-1660) 启用 OrangePi 零\(LTS\) TV 输出
* [AR-1663](https://armbian.atlassian.net/browse/AR-1663) 添加 NanoPi R6S/R6C
* [AR-1664](https://armbian.atlassian.net/browse/AR-1664) 为生成正式图像重建板选择
* [AR-1669](https://armbian.atlassian.net/browse/AR-1669) 优化我们使用的 PNG 图像
* [AR-1674](https://armbian.atlassian.net/browse/AR-1674) 弹跳岩芯 32 比特边缘到内核 6.3
* [AR-1679](https://armbian.atlassian.net/browse/AR-1679) 丢弃 kernel-jetson-nano-legacy
* [AR-1680](https://armbian.atlassian.net/browse/AR-1680) 丢弃 kernel-rockchip-legacy
* [AR-1681](https://armbian.atlassian.net/browse/AR-1681) 丢弃 kernel-rk3399-legacy
* [AR-1682](https://armbian.atlassian.net/browse/AR-1682) 丢弃 kernel-rockchip64-legacy
* [AR-1683](https://armbian.atlassian.net/browse/AR-1683) 启用 H616 CPU freq 缩放
* [AR-1695](https://armbian.atlassian.net/browse/AR-1695) 泵式 rockchip64 电流到 6.1.y
* [AR-1697](https://armbian.atlassian.net/browse/AR-1697) 添加对 FriendlyElec NanoPi R4SE 的支持。
* [AR-1698](https://armbian.atlassian.net/browse/AR-1698) 添加 NILFS2 fs 支持
* [AR-1699](https://armbian.atlassian.net/browse/AR-1699) 在 RadxaE25 上改进 SD 卡的兼容性。
* 禁用 [AR-1706](https://armbian.atlassian.net/browse/AR-1706) 从邮递中更新 SKEL 机制
* [AR-1708](https://armbian.atlassian.net/browse/AR-1708) 改进 i3-wm 支助
* [AR-1713](https://armbian.atlassian.net/browse/AR-1713) 引入 armbian-base-files 动画
* 禁用邮箱调试 [AR-1717](https://armbian.atlassian.net/browse/AR-1717)
* [AR-1747](https://armbian.atlassian.net/browse/AR-1747) Orangepi-r1plus-lts 网络 界面逻辑名称已更改和断开网络
* [AR-1760](https://armbian.atlassian.net/browse/AR-1760) 移动 Khadas 边缘 2 到支持的建设目标
* [AR-1586](https://armbian.atlassian.net/browse/AR-1586) 巩固所有家庭的 RTL8723CS 驱动程序

## Solved Bug

* [AR-1443](https://armbian.atlassian.net/browse/AR-1443) NanoPi R4S 补丁覆盖主线基础 DTS 需要重构
* [AR-1474](https://armbian.atlassian.net/browse/AR-1474) 未显示 Emoji
* [AR-1523](https://armbian.atlassian.net/browse/AR-1523) UEFI 安装似乎在一定程度上被打破
* [AR-1528](https://armbian.atlassian.net/browse/AR-1528) Nanopi Neo 被困在启动圈中
* [AR-1537](https://armbian.atlassian.net/browse/AR-1537) 图像中缺少人-db
* [AR-1541](https://armbian.atlassian.net/browse/AR-1541) UEFI 互换问题 缺少 UUID 用于 EFI 分区
* [AR-1545](https://armbian.atlassian.net/browse/AR-1545) 更新喷气管预包装 python 模块,通过 apt 安装
* [AR-1547](https://armbian.atlassian.net/browse/AR-1547) Jetson Nano 遗产失败 构建内核
* [AR-1548](https://armbian.atlassian.net/browse/AR-1548) Odroid XU4 内核编译失败当前/边缘
* [AR-1556](https://armbian.atlassian.net/browse/AR-1556) “ 设备上没有空格 ” , 而 rsync root 文件为图像
* [AR-1569](https://armbian.atlassian.net/browse/AR-1569) APT 缓存需要在关闭图像前清理
* [AR-1578](https://armbian.atlassian.net/browse/AR-1578) Riscv 缺少的块
* [AR-1588](https://armbian.atlassian.net/browse/AR-1588) Linter 检查 shebang 不正确
* [AR-1589](https://armbian.atlassian.net/browse/AR-1589) 内核分析正在检查过多的文件
* [AR-1603](https://armbian.atlassian.net/browse/AR-1603) 断开无线驱动程序 8821cu-20210118
* [AR-1611](https://armbian.atlassian.net/browse/AR-1611) Armbian 安装到 USB 时安装中断
* [AR-1615](https://armbian.atlassian.net/browse/AR-1615) 不良链接 Orangepizero2
* [AR-1621](https://armbian.atlassian.net/browse/AR-1621) Raspberry Pi 不构建
* [AR-1623](https://armbian.atlassian.net/browse/AR-1623) Armbian 安装失败, 无法在最小图像上启动
* [AR-1628](https://armbian.atlassian.net/browse/AR-1628) 橘皮零 2 无效
* [AR-1644](https://armbian.atlassian.net/browse/AR-1644) armbian-audio-config 在最小图像中失败; alsa- utils 缺失
* [AR-1648](https://armbian.atlassian.net/browse/AR-1648) Debian SID 也拆分非自由固件包
* [AR-1650](https://armbian.atlassian.net/browse/AR-1650) 远程桌面对桌面镜像不起作用
* [AR-1653](https://armbian.atlassian.net/browse/AR-1653) 火狐和铬都没有从我们的雷波安装
* [AR-1658](https://armbian.atlassian.net/browse/AR-1658) 错误的手工艺品创建
* [AR-1666](https://armbian.atlassian.net/browse/AR-1666) 带有意外执行权限的文件
* [AR-1667](https://armbian.atlassian.net/browse/AR-1667) RockPI-S 音频支持已消失
* [AR-1671](https://armbian.atlassian.net/browse/AR-1671) 软件包正在被降级到其 repo 版本
* [AR-1673](https://armbian.atlassian.net/browse/AR-1673) uboot v2018.05-sun50iw9 编译错误
* [AR-1675](https://armbian.atlassian.net/browse/AR-1675) 内扎公司有错的制造厂
* [AR-1676](https://armbian.atlassian.net/browse/AR-1676) 无法构建 linux-u-boot-radxa-e25-legacy 和边缘
* [AR-1677](https://armbian.atlassian.net/browse/AR-1677) 带有供应商 4.4 内核的固定建筑 rk322x
* [AR-1678](https://armbian.atlassian.net/browse/AR-1678) 无法建造 Macchiatobin 双射
* [AR-1685](https://armbian.atlassian.net/browse/AR-1685) 摇滚 3A 缺少当前内核 def
* [AR-1692](https://armbian.atlassian.net/browse/AR-1692) 树莓派不启动
* [AR-1705](https://armbian.atlassian.net/browse/AR-1705) Jethome 寄存器缺少月球和 Bookworm 索引
* [AR-1714](https://armbian.atlassian.net/browse/AR-1714) 我们的包 md 散列文件包含时间路径
* 与 GHA 一同建设时的 [AR-1715](https://armbian.atlassian.net/browse/AR-1715) 权限问题
* 由于异常,[AR-1733](https://armbian.atlassian.net/browse/AR-1733) Base 文件对 riscv64 无效
* [AR-1750](https://armbian.atlassian.net/browse/AR-1750) 缺少关于存储和构建 FW 承诺的 BSP 信息
* [AR-1751](https://armbian.atlassian.net/browse/AR-1751) Ubuntu 优点没有被完全删除

## v23.02.1 (2023-02-25)

## Closed projects

* [AR-1281](https://armbian.atlassian.net/browse/AR-1281) Armbian 社区自动化建设
* [AR-1360](https://armbian.atlassian.net/browse/AR-1360) 弹跳 Rockchip64 u-boot 到 2022.07
* [AR-1408](https://armbian.atlassian.net/browse/AR-1408) 启用 EDGE 分支在 RK3588
* [AR-1424](https://armbian.atlassian.net/browse/AR-1424) 重构发布索引生成
* [AR-1432](https://armbian.atlassian.net/browse/AR-1432) 调整 3rd 内核的方驱动 6.1
* [AR-1435](https://armbian.atlassian.net/browse/AR-1435) 在 GitHub 上生成 CODEOWNER
* [AR-1444](https://armbian.atlassian.net/browse/AR-1444) 从构建系统移出 repo 管理
* [AR-1449](https://armbian.atlassian.net/browse/AR-1449) 调整动作脚本以调整逻辑
* [AR-1457](https://armbian.atlassian.net/browse/AR-1457) 创建内核配置安全分析
* [AR-1458](https://armbian.atlassian.net/browse/AR-1458) 在 6.1.y 上启用 AUFS
* 查找默认路由时的 [AR-1460](https://armbian.atlassian.net/browse/AR-1460) 地址角大小写
* [AR-1461](https://armbian.atlassian.net/browse/AR-1461) 从软件包列表中移动主机
* [AR-1470](https://armbian.atlassian.net/browse/AR-1470) 改进新问题/请求处理
* [AR-1484](https://armbian.atlassian.net/browse/AR-1484) 移动 meson64 CURRENT 到 6.1.y
* [AR-1531](https://armbian.atlassian.net/browse/AR-1531) 添加对各种 HID 游戏控制器和 Waydroid 的支持
* [AR-1532](https://armbian.atlassian.net/browse/AR-1532) 拆分 Bananapi M2PRO 从 M5 拆分

## Closed Task

* [AR-1313](https://armbian.atlassian.net/browse/AR-1313) Mvebu EDGE 需要被撞到 6.1.y。
* [AR-1507](https://armbian.atlassian.net/browse/AR-1507) 将 UWE5622 从内核补丁移到 misc
* [AR-1379](https://armbian.atlassian.net/browse/AR-1379) 添加对 CI 中构建的最小图像的支持
* [AR-1412](https://armbian.atlassian.net/browse/AR-1412) 将 btrfs- progs 移动到最小图像
* 从边缘到电流的 [AR-1413](https://armbian.atlassian.net/browse/AR-1413) 端口介质 sm1 emmc 相关补丁
* [AR-1414](https://armbian.atlassian.net/browse/AR-1414) 将 Bananapi M5 移动到上一个 u-boot 版本
* [AR-1417](https://armbian.atlassian.net/browse/AR-1417) 在桌面上添加 gnome-disk-utility
* [AR-1418](https://armbian.atlassian.net/browse/AR-1418) 将 nand-sata-install 替换为 armbian-install 的符号链接
* [AR-1419](https://armbian.atlassian.net/browse/AR-1419) 限制自动互换创建到 16Gb
* [AR-1421](https://armbian.atlassian.net/browse/AR-1421) 添加 nfs- 常见的包件, 最小值除外
* [AR-1429](https://armbian.atlassian.net/browse/AR-1429) 切换到更好的 882xbu 无线驱动程序
* [AR-1431](https://armbian.atlassian.net/browse/AR-1431) 改进音频配置脚本
* [AR-1433](https://armbian.atlassian.net/browse/AR-1433) 编辑脚本时更改错误报告
* [AR-1434](https://armbian.atlassian.net/browse/AR-1434) 泵 EDGE 内核到 6.1.y
* [AR-1448](https://armbian.atlassian.net/browse/AR-1448) 更新 JetHub D1/D1QQQQQQ 的 u-boot 补丁
* [AR-1495](https://armbian.atlassian.net/browse/AR-1495) 将旧的不支持发布改为 EOS
* [AR-1509](https://armbian.atlassian.net/browse/AR-1509) 橙派 R1+ LTS 添加 2 设备树上覆 rk3328 uart1 和 i2C0. Network and LED 的增强。
* [AR-1521](https://armbian.atlassian.net/browse/AR-1521) 添加下一个 Debian Bookworm
* [AR-1533](https://armbian.atlassian.net/browse/AR-1533) 禁用事件调试
* [AR-1534](https://armbian.atlassian.net/browse/AR-1534) 在 bookworm 中添加 wpasuplicant

## Solved Bugs

* [AR-1367](https://armbian.atlassian.net/browse/AR-1367) PCIe 被卡在 Gen1 速度甚至 Tho 覆盖 pcie-gen2 的规格
* [AR-1416](https://armbian.atlassian.net/browse/AR-1416) Bullseye 桌面中缺少字体, 导致结束器中出现奇异字体
* [AR-1437](https://armbian.atlassian.net/browse/AR-1437) 更改为 GitHub 工作流程徽章路线
* [AR-1438](https://armbian.atlassian.net/browse/AR-1438) rockPi-S 补丁覆盖主线设备树
* [AR-1439](https://armbian.atlassian.net/browse/AR-1439) Rockchip64 NanoPi 补丁覆盖主线 DTS。
* [AR-1450](https://armbian.atlassian.net/browse/AR-1450) MOTD 显示一些设备出错
* 在源代码中添加了 [AR-1463](https://armbian.atlassian.net/browse/AR-1463) 删除代码, 在 rk3399-rock-pi-4.dts 中造成混乱
* [AR-1467](https://armbian.atlassian.net/browse/AR-1467) Raspberry Pi 3 是不可启动的,4 启动
* [AR-1476](https://armbian.atlassian.net/browse/AR-1476) Nanopi R2S 上丢失的固件
* [AR-1482](https://armbian.atlassian.net/browse/AR-1482) 不生成更大的 16Gb 交换
* [AR-1522](https://armbian.atlassian.net/browse/AR-1522) Fix SDIO 端口 irq 级别错误在 6.0QQQQ 内核中发现
* [AR-1524](https://armbian.atlassian.net/browse/AR-1524) Cracklib 检查库必须全部存在
* [AR-1527](https://armbian.atlassian.net/browse/AR-1527) 更新补丁,用于 RTL8822CS

## v22.11.4 (2023-01-23)

* [为 Bananapi R2 PRO 添加图像](https://www.armbian.com/bananapi-r2-pro/)
* 内核更新

## v22.11.3 (2022-12-31)

* [新增 Orange Pi 5 镜像](https://www.armbian.com/orangepi-5/)（WIP）。
* [为 Bananapi M5/M2P 更新的图像](https://www.armbian.com/bananapi-m5/)
* [Orangepi 0 2 的更新图像](https://www.armbian.com/orange-pi-zero-2/)

## v22.11.2 (2022-12-09)

* Nanopi Duo 图像的重新添加
* 重生成图像 Rock 5b( 更新内核)

## v22.11.1 (2022-12-03)

## Closed projects
* [AR-1278](https://armbian.atlassian.net/browse/AR-1278) 内核执行 plymouth > 5.19.y
* [AR-1319](https://armbian.atlassian.net/browse/AR-1319) 将 Allwinner 靴装车升级为 2022.08
* [AR-1335](https://armbian.atlassian.net/browse/AR-1335) 添加 gpiod 库到 arnhf 和 arm64 服务器 QQ 桌面镜像
* [AR-1346](https://armbian.atlassian.net/browse/AR-1346) 优化
* [AR-1355](https://armbian.atlassian.net/browse/AR-1355) 将安装 UEFI 的支援添加到 nand-sata-install
* [AR-1362](https://armbian.atlassian.net/browse/AR-1362) 在构建系统中添加 BananapiM5
* [AR-1389](https://armbian.atlassian.net/browse/AR-1389) 重构 u-boot 补丁
* [AR-1390](https://armbian.atlassian.net/browse/AR-1390) 添加 Riscv64 支持
* [AR-1399](https://armbian.atlassian.net/browse/AR-1399) 在拉取请求中对修改过的文件启用 Bash 代码检查。
* [AR-1402](https://armbian.atlassian.net/browse/AR-1402) 在 Radxa 摇滚 Pi 4 上正确启用 ES8316 音频

## Closed Task
* [AR-668](https://armbian.atlassian.net/browse/AR-668) 使用 extlinux.conf 代替 spot.scr QQ 文本文件的遗留集。
* [AR-949](https://armbian.atlassian.net/browse/AR-949) 初始板设置
* [AR-977](https://armbian.atlassian.net/browse/AR-977) 在根文件系统缓存中添加软件包版本号
* [AR-1034](https://armbian.atlassian.net/browse/AR-1034) 添加缺失的 Docker 依赖性
* [AR-1112](https://armbian.atlassian.net/browse/AR-1112) 添加 ZFS 存储器
* [AR-1301](https://armbian.atlassian.net/browse/AR-1301) 添加 Rockpi 4C+
* [AR-1312](https://armbian.atlassian.net/browse/AR-1312) 干净的启动补丁
* [AR-1317](https://armbian.atlassian.net/browse/AR-1317) 从默认安装中删除 nfs-kernel-server
* [AR-1325](https://armbian.atlassian.net/browse/AR-1325) 部署 Chromium repo 和 CLI 图像的密钥
* [AR-1326](https://armbian.atlassian.net/browse/AR-1326) 将 SKEL 分发给所有已存在的用户到邮递脚本
* [AR-1336](https://armbian.atlassian.net/browse/AR-1336) 修复壁纸在虚拟桌面中未显示正确性
* [AR-1337](https://armbian.atlassian.net/browse/AR-1337) 可重现雷鸟电子邮件客户端, 用于 Debian Sid
* [AR-1338](https://armbian.atlassian.net/browse/AR-1338) 将 COdium 添加到 Debian 架构中
* [AR-1342](https://armbian.atlassian.net/browse/AR-1342) 切换 Codium,编码在 x86 上
* [AR-1343](https://armbian.atlassian.net/browse/AR-1343) 更新 UEFI 配置 最新 Ubuntu 桌面 22.04
* [AR-1349](https://armbian.atlassian.net/browse/AR-1349) 在桌面上添加 Intel 声音固件
* [AR-1350](https://armbian.atlassian.net/browse/AR-1350) 弃用 Buster 和 Focal。
* [AR-1351](https://armbian.atlassian.net/browse/AR-1351) 调整桌面支持状态
* [AR-1352](https://armbian.atlassian.net/browse/AR-1352) 添加结束器的初始配置
* [AR-1353](https://armbian.atlassian.net/browse/AR-1353) 定义 Gnome x64 每个 appgroup 的面板快捷键
* [AR-1373](https://armbian.atlassian.net/browse/AR-1373) 端口内核 Rockchip 硬件随机数生成器向边缘前进
* [AR-1376](https://armbian.atlassian.net/browse/AR-1376) 替换 UbuntuPRO 广告
* [AR-1377](https://armbian.atlassian.net/browse/AR-1377) 在底部图像中添加 plymouth 包, 最小值除外
* [AR-1388](https://armbian.atlassian.net/browse/AR-1388) 更改清洗释放动作
* [AR-1404](https://armbian.atlassian.net/browse/AR-1404) 更新的 box86 和 box64

## Solved Bugs
* Rockpi S 上的 [AR-577](https://armbian.atlassian.net/browse/AR-577) 修补 USB 端口
* [AR-1060](https://armbian.atlassian.net/browse/AR-1060) 新鲜的构建镜像在 /etc/armbian-release 中没有 BRANCH 信息
* [AR-1186](https://armbian.atlassian.net/browse/AR-1186) 屏幕节能无效
* [AR-1265](https://armbian.atlassian.net/browse/AR-1265) Rock PI- S 图像不会从内部的 EMMC\(SDNAND\)启动。
* [AR-1268](https://armbian.atlassian.net/browse/AR-1268) RockPI-S WiFi 吞吐量仅 300K bytes/second。
* [AR-1269](https://armbian.atlassian.net/browse/AR-1269) RockPI WiFi 在每个启动上分配不同的 MAC 地址
* [AR-1305](https://armbian.atlassian.net/browse/AR-1305) CI 构建错误的图像
* [AR-1309](https://armbian.atlassian.net/browse/AR-1309) 某些图像不想建,有些则损坏
* [AR-1310](https://armbian.atlassian.net/browse/AR-1310) 更新 JetHub D1\(j100\) u-boot 补丁集
* [AR-1318](https://armbian.atlassian.net/browse/AR-1318) 替换 Github CLI 已过期的 GPG 密钥
* [AR-1330](https://armbian.atlassian.net/browse/AR-1330) CLI 图像可以耗尽空间
* [AR-1332](https://armbian.atlassian.net/browse/AR-1332) 在 Docker 图像中缺少依赖性
* [AR-1334](https://armbian.atlassian.net/browse/AR-1334) Nanopi Neo3 在 EDGE 中没有 DT 文件。
* [AR-1340](https://armbian.atlassian.net/browse/AR-1340) 在 UEFI 上禁用事件调试
* [AR-1341](https://armbian.atlassian.net/browse/AR-1341) 缺少 XFCE 登录屏幕中的壁纸 Armbian Sid
* [AR-1344](https://armbian.atlassian.net/browse/AR-1344) 包件卸载错误位置
* [AR-1345](https://armbian.atlassian.net/browse/AR-1345) 雷鸟 32b 不再存在 重构 - 只为 64b 提供。
* [AR-1348](https://armbian.atlassian.net/browse/AR-1348) Pine64H b 和 NPI R1 不构建 u-boot
* [AR-1363](https://armbian.atlassian.net/browse/AR-1363) armbian-kernel 内核冻结可能不正确
* [AR-1374](https://armbian.atlassian.net/browse/AR-1374) 主机需要绕行
* [AR-1381](https://armbian.atlassian.net/browse/AR-1381) XU4:在新安装上,在将根移动到 f2fs eMMC 后,它未能启动
* [AR-1384](https://armbian.atlassian.net/browse/AR-1384) Fix RTL8822CS 驱动程序。 更新构建配置
* [AR-1385](https://armbian.atlassian.net/browse/AR-1385) 安比安的密码规则很烦人
* [AR-1391](https://armbian.atlassian.net/browse/AR-1391) MOTD 信件显示不正确
* [AR-1392](https://armbian.atlassian.net/browse/AR-1392) 更改 BSP 软件包时触发错误
* 将 [AR-1393](https://armbian.atlassian.net/browse/AR-1393) 转换为 u-boot 失败于 riscv
* [AR-1394](https://armbian.atlassian.net/browse/AR-1394) 更新内核 meson mmc 驱动程序以设置 Dts 的相位时钟
* [AR-1395](https://armbian.atlassian.net/browse/AR-1395) 不要在 CLI 图像中添加 PPA 的图像
* [AR-1398](https://armbian.atlassian.net/browse/AR-1398) nand-sata-install 如果未安装所选 mkfs.xyz , 则必须使用适当的错误消息失败。
* [AR-1400](https://armbian.atlassian.net/browse/AR-1400) Raspberry Pi 无法启动
* 安装时安装错误的 [AR-1403](https://armbian.atlassian.net/browse/AR-1403) 处理
* 当使用 PPA 源头时, 我们需要运行安装 [AR-1405](https://armbian.atlassian.net/browse/AR-1405) 命令

## v22.08.8 (2022-10-29)

* 添加 Odroid M1 的测试图像
* 更新 rockchip64 内核
* 重生成图像用于 Rockpro64,Rock64,Nanopi,M4,Nanopi,M4V2,Bananapi,Bananapi,PRO,Bananapi,M2Plus。

## v22.08.7 (2022-10-20)

* 为 Rockpi S、Bananapi M1、PRO、M2+、M5、M64、UEFI、RPi4、ClockworkPi、Nanopi Neo3、Pinebook PRO、Renegade、Tinkerboard、OrangePi Zero、OrangePi Zero 2 和 OrangePi Zero plus 重新生成镜像。
* [AR-1269](https://armbian.atlassian.net/browse/AR-1269) RockPI WiFi 在每个启动上分配不同的 MAC 地址
* [AR-1268](https://armbian.atlassian.net/browse/AR-1268) RockPI-S WiFi 吞吐量仅 300K bytes/second。
* [AR-1265](https://armbian.atlassian.net/browse/AR-1265) Rock PI-S 图像不会从内部的 EMMC(SDNAND)中启动。

## v22.08.5 (2022-10-14)

* 用改进后的安装器重生成 arm64 和 x86 UEFI 的图像

## v22.08 (2022-08-30)

### Solved Bugs

* [AR-1304](https://armbian.atlassian.net/browse/AR-1304) 飞跃因内核源变化而断裂
* [AR-1299](https://armbian.atlassian.net/browse/AR-1299) Debian 在 1st 登录时丢弃本地垃圾
* [AR-1296](https://armbian.atlassian.net/browse/AR-1296) JetHub D1 u-boot 2022.07QQQQQ 错误
* [AR-1295](https://armbian.atlassian.net/browse/AR-1295) 切换 KDE 等离子体到 Wayland
* [AR-1294](https://armbian.atlassian.net/browse/AR-1294) 从 Debian SID 中删除破损的软件包
* [AR-1291](https://armbian.atlassian.net/browse/AR-1291) 几个无线司机从 5.19.2 开始解体。
* [AR-1287](https://armbian.atlassian.net/browse/AR-1287) Debian SID 套件折旧
* [AR-1285](https://armbian.atlassian.net/browse/AR-1285) 主接口问题
* [AR-1282](https://armbian.atlassian.net/browse/AR-1282) 上游无线驱动器已损坏
* [AR-1270](https://armbian.atlassian.net/browse/AR-1270) RockPi 无法托管桌面, 因为它不输出视频
* [AR-1266](https://armbian.atlassian.net/browse/AR-1266) 介质 EDGE 介质 CURRENT 不编译
* [AR-1263](https://armbian.atlassian.net/browse/AR-1263) Fix armbian-led-state-save.sh 在无 gpio 引导的板上的错误行为。
* [AR-1235](https://armbian.atlassian.net/browse/AR-1235) 修复 NanoPi\(rk3399\) 板在 rk3399-legacy 中缺少正确的设备树文件
* [AR-1224](https://armbian.atlassian.net/browse/AR-1224) AUFS 在 5.15.y 的间断。
* [AR-1206](https://armbian.atlassian.net/browse/AR-1206) Mozilla 队的 Firefox 在 n/a 上 Focal
* [AR-1203](https://armbian.atlassian.net/browse/AR-1203) Rock3a 只有一个推荐的目标
* [AR-1202](https://armbian.atlassian.net/browse/AR-1202) Tinkerboard 下载页面上只有一个推荐的图像
* [AR-1092](https://armbian.atlassian.net/browse/AR-1092) Docker 没有在部分 5.15.y 上工作. / 5.16.y。
* [AR-1037](https://armbian.atlassian.net/browse/AR-1037) 缺少一些寄存器安装选项
* [AR-1025](https://armbian.atlassian.net/browse/AR-1025) Samba 超时并丢出错误
* 在 KDE 等离子体上的 [AR-982](https://armbian.atlassian.net/browse/AR-982) 破损/ 隐形字体
* [AR-932](https://armbian.atlassian.net/browse/AR-932) HDMI 规则可能会在一些板上制造麻烦

### Story

* [AR-1303](https://armbian.atlassian.net/browse/AR-1303) 合并下载目标
* [AR-1288](https://armbian.atlassian.net/browse/AR-1288) 将 DUT ip 地址移至数据库
* [AR-1284](https://armbian.atlassian.net/browse/AR-1284) 改进 GitHub 使用体验。
* [AR-1277](https://armbian.atlassian.net/browse/AR-1277) 重构 rootfs 缓存系统
* [AR-1248](https://armbian.atlassian.net/browse/AR-1248) 在创建缓存时添加月偏移的支持
* [AR-1239](https://armbian.atlassian.net/browse/AR-1239) 第一次登录时错误的开发板状态报告
* [AR-1238](https://armbian.atlassian.net/browse/AR-1238) Github 动作微调
* [AR-1236](https://armbian.atlassian.net/browse/AR-1236) 添加图像完整性检查脚本
* [AR-1230](https://armbian.atlassian.net/browse/AR-1230) 重构 rootfs 缓存系统
* [AR-1229](https://armbian.atlassian.net/browse/AR-1229) 启用代码安全分析
* [AR-1220](https://armbian.atlassian.net/browse/AR-1220) 直接在 Github 上创建夜间图像
* [AR-1130](https://armbian.atlassian.net/browse/AR-1130) 改进拉取请求审查文化和参与
* [AR-1081](https://armbian.atlassian.net/browse/AR-1081) 为内核. org git 设置自己的镜像
* [AR-580](https://armbian.atlassian.net/browse/AR-580) 在构建脚本存储器生成 CONTRIBUTION. md

### Closed Sub-task

* [AR-1231](https://armbian.atlassian.net/browse/AR-1231) 更新 meson64edge 内核到 5.19
* [AR-686](https://armbian.atlassian.net/browse/AR-686) 移动 beta.armiban.com 重定向

### Closed Task

* 支持 PiKVM 的 [AR-1300](https://armbian.atlassian.net/browse/AR-1300) 添加补丁
* [AR-1292](https://armbian.atlassian.net/browse/AR-1292) 行为论坛升级到最新版本
* [AR-1279](https://armbian.atlassian.net/browse/AR-1279) 将 Rockchip\(32 bit\) edge 内核升级为 v5.19
* [AR-1272](https://armbian.atlassian.net/browse/AR-1272) 移动 CSC 不构建的目标到 EOS。
* 当生成 rootfs 缓存时, [AR-1251](https://armbian.atlassian.net/browse/AR-1251) 也存储软件包版本
* [AR-1249](https://armbian.atlassian.net/browse/AR-1249) 启用 Debian Sid Gnome, Budgie 和 Cinnamon 给一些强大的开发板
* [AR-1237](https://armbian.atlassian.net/browse/AR-1237) 添加一个小工具来帮助统一内核配置
* [AR-1232](https://armbian.atlassian.net/browse/AR-1232) JetHome:增加 JetHub D1p 支持 。
* [AR-1223](https://armbian.atlassian.net/browse/AR-1223) 桌面缺少计算器
* [AR-1211](https://armbian.atlassian.net/browse/AR-1211) 添加 rock-3a emmc 支持
* [AR-1210](https://armbian.atlassian.net/browse/AR-1210) 为 rock-3a 添加 spi 启动支持
* [AR-1182](https://armbian.atlassian.net/browse/AR-1182) Orange Pi 4 LTS 支持
* [AR-1132](https://armbian.atlassian.net/browse/AR-1132) 更新 meson64 边缘和当前内核
* [AR-1127](https://armbian.atlassian.net/browse/AR-1127) 更改列车跑车使用我们的跑车
* [AR-1073](https://armbian.atlassian.net/browse/AR-1073) 删除/lib/build-all.sh
* [AR-1042](https://armbian.atlassian.net/browse/AR-1042) 在 CONTRIBUTION.md 中汇总重要信息。
* [AR-1028](https://armbian.atlassian.net/browse/AR-1028) 添加对 rootfs / 工具链绑定挂载的支持
* [AR-984](https://armbian.atlassian.net/browse/AR-984) 综合 Khadas 板的相关修正
* [AR-668](https://armbian.atlassian.net/browse/AR-668) 使用 extlinux.conf 代替 spot.scr QQ 文本文件的遗留集。

## v22.05.4 (2022-07-14)

* 添加了更多桌面风味,用于能用的板(布吉,格诺梅,KDE Plasma,Xfce 和桂花)

## v22.05.3 (2022-06-23)

* 由于某些图像中的腐败,所有板面图像都已经重建
* 固定Orange Pi 3 LTS 蓝牙支持
* [AR-1182](https://armbian.atlassian.net/browse/AR-1182) - 橙色 Pi 添加的板图像 4 LTS
* [AR-1228](https://armbian.atlassian.net/browse/AR-1228) - 为 Rockchip 家族板升级为 22.04 的装车机

## v22.05 (2022-05-28)

### Solved Bugs

* [AR-1204](https://armbian.atlassian.net/browse/AR-1204) - Orangepi R1plus-lts - USB3 以太网失效。
* [AR-1202](https://armbian.atlassian.net/browse/AR-1202) - Tinkerboard 下载页面上只有一个推荐的图像。
* [AR-1199](https://armbian.atlassian.net/browse/AR-1199) - Orangepizero2 遗留图像不启动
* [AR-1197](https://armbian.atlassian.net/browse/AR-1197) - 支持状态显示不支持的甚至 Distro 变体被支持\(随机 Focal 图像\)
* [AR-1196](https://armbian.atlassian.net/browse/AR-1196) - 主线 Kernel 补丁在 5.15QQQQQ 中断裂 spidev
* [AR-1195](https://armbian.atlassian.net/browse/AR-1195) - Odroid N2 遗存内核图像不构建在 Jammy 上
* [AR-1194](https://armbian.atlassian.net/browse/AR-1194) - 遗产内核不想添加到寄存器中
* [AR-1193](https://armbian.atlassian.net/browse/AR-1193) - 没有设备树块的图像无法通过 CI 构建
* [AR-1192](https://armbian.atlassian.net/browse/AR-1192) Allwinner H5 开发板在编译 ATF 时失败。
* [AR-1190](https://armbian.atlassian.net/browse/AR-1190) - Docker 图像创建在 Jammy 主机上失败
* [AR-1189](https://armbian.atlassian.net/browse/AR-1189) - U- boot xt-q8l-v10 遗存在 CI 中无法构建。
* [AR-1185](https://armbian.atlassian.net/browse/AR-1185) - Remmina 缺少 RDP 和 VNC 选项
* [AR-1178](https://armbian.atlassian.net/browse/AR-1178) - Docker 图像创建被打破
* [AR-1173](https://armbian.atlassian.net/browse/AR-1173) - 生成桌面的 Github 动作未启动
* [AR-1172](https://armbian.atlassian.net/browse/AR-1172) - 在 5.15 和 5.17 上的 r8152 驱动器中装入诱导的 RXbug。
* [AR-1171](https://armbian.atlassian.net/browse/AR-1171) - Budgie 桌面无法在 Jammy 上构建
* [AR-1170](https://armbian.atlassian.net/browse/AR-1170) - 在图像中切换到β寄存器有时失败
* [AR-1169](https://armbian.atlassian.net/browse/AR-1169) - Chromium 不安装在 Jammy 桌面上
* [AR-1167](https://armbian.atlassian.net/browse/AR-1167) - 更新配置支持 Linux 5.15.36
* [AR-1160](https://armbian.atlassian.net/browse/AR-1160) - 当寻求更改内核时, 2 总是被标记为更改
* [AR-1151](https://armbian.atlassian.net/browse/AR-1151) - Kernel 5.10.y 需要用于启动喷射的补丁调整
* [AR-1149](https://armbian.atlassian.net/browse/AR-1149) - 当前由于软件包造成的构建失败
* [AR-1148](https://armbian.atlassian.net/browse/AR-1148) - radxa 零 512MB\(没有 EMMC\) 不从 SD 装入 img。
* [AR-1141](https://armbian.atlassian.net/browse/AR-1141) - Ubuntu Budgie on Focal Jammy / Focal 失败
* [AR-1135](https://armbian.atlassian.net/browse/AR-1135) - 修复臂臂拉木不稳定
* [AR-1129](https://armbian.atlassian.net/browse/AR-1129) - Jammy 上的 Gnome 桌面启动失败
* [AR-1115](https://armbian.atlassian.net/browse/AR-1115) - Jammy 中的软件包差异。
* [AR-1102](https://armbian.atlassian.net/browse/AR-1102) - 桌面包中缺少壁纸
* [AR-1097](https://armbian.atlassian.net/browse/AR-1097) - 网:stmmac:dwmac-meson8b:界面有时不会在启动时出现。
* [AR-1091](https://armbian.atlassian.net/browse/AR-1091) - 8822bs 的无线驱动程序与 5.15.y 和上兼容
* [AR-1061](https://armbian.atlassian.net/browse/AR-1061) - udev HDMI 规则引起闪烁
* [AR-1033](https://armbian.atlassian.net/browse/AR-1033) - U-boot 包件不希望与 Docker 组装
* [AR-1015](https://armbian.atlassian.net/browse/AR-1015) - 仅从单一来源下载工具链
* [AR-712](https://armbian.atlassian.net/browse/AR-712) - A20 上断裂帧缓冲器
* [AR-583](https://armbian.atlassian.net/browse/AR-583) - RK3328 DMC 驱动程序需要小\\(希望\) 更新内核 5.10
* [AR-191](https://armbian.atlassian.net/browse/AR-191) - SATA 不出现在香蕉上

### Story

* [AR-988](https://armbian.atlassian.net/browse/AR-988) - 添加运行 x86 QQ64 应用程序的支持
* [AR-775](https://armbian.atlassian.net/browse/AR-775) - 带马维尔 A3700-utils-marvell 和 mv-ddr-marvell.git 跟随主机
* [AR-273](https://armbian.atlassian.net/browse/AR-273) - 改进 CI 自动测试设施

### Closed tasks

* [AR-1180](https://armbian.atlassian.net/browse/AR-1180) - 将 rk35xx-edge 合并为 rockchip64-edge
* [AR-1177](https://armbian.atlassian.net/browse/AR-1177) - 仅更新支持的寄存器
* [AR-1175](https://armbian.atlassian.net/browse/AR-1175) - Jetson 纳米温度监测
* [AR-1166](https://armbian.atlassian.net/browse/AR-1166) - 从 3rd 党的存储器中添加 box86 包
* [AR-1165](https://armbian.atlassian.net/browse/AR-1165) - 更新 JetHub D1 u-boot 补丁
* [AR-1164](https://armbian.atlassian.net/browse/AR-1164) - 将 mvebu64 内核升级为 5.17.y
* [AR-1159](https://armbian.atlassian.net/browse/AR-1159) - 升级 UEFI EDGE 内核到 5.17.y。
* [AR-1150](https://armbian.atlassian.net/browse/AR-1150) - 调整散列计算方法
* [AR-1132](https://armbian.atlassian.net/browse/AR-1132) - 更新 meson64 边缘和当前内核
* [AR-1128](https://armbian.atlassian.net/browse/AR-1128) - 在 x86 桌面镜像中添加 Nvidia 驱动程序
* [AR-1126](https://armbian.atlassian.net/browse/AR-1126) - 在合并请求时启用桌面编译
* [AR-1120](https://armbian.atlassian.net/browse/AR-1120) - 同步 CI 进程中的β寄存器
* [AR-1108](https://armbian.atlassian.net/browse/AR-1108) - 下载部分缺少图像, 用于以下开发板
* [AR-1076](https://armbian.atlassian.net/browse/AR-1076) - 添加对 Orangepi 3 LTS 的支持。
* [AR-1057](https://armbian.atlassian.net/browse/AR-1057) - 下载页面上推荐的广告目标
* [AR-1008](https://armbian.atlassian.net/browse/AR-1008) - 更新 amlogic u-boot 脚本中的 vars 以匹配默认 u-boot vars 的名称
* [AR-959](https://armbian.atlassian.net/browse/AR-959) - 尽可能统一 TAGS - 尽可能普遍化。
* [AR-628](https://armbian.atlassian.net/browse/AR-628) - 弹出 Meson64 u-boot
* [AR-296](https://armbian.atlassian.net/browse/AR-296) - 删除压缩索引是否适合 ?

## v22.02 (2022-02-28)

### Solved Bugs

* [AR-1101](https://armbian.atlassian.net/browse/AR-1101) - DRM 补丁在 Rockchip 上失败
* [AR-1079](https://armbian.atlassian.net/browse/AR-1079) - Ubuntu 存档重定向器没有提供最佳服务。
* [AR-1077](https://armbian.atlassian.net/browse/AR-1077) - Fix RPi4 用户区音频
* [AR-1069](https://armbian.atlassian.net/browse/AR-1069) - 第一次登录无法取回正确的 shell
* [AR-1065](https://armbian.atlassian.net/browse/AR-1065) - 推特论坛注册无效
* [AR-1063](https://armbian.atlassian.net/browse/AR-1063) - X86 桌面镜像无法在 CI 中启用
* [AR-1062](https://armbian.atlassian.net/browse/AR-1062) - 当选择仓库安装 u-boot 时可能不会闪烁
* [AR-1055](https://armbian.atlassian.net/browse/AR-1055) - 适当的存储器似乎已停用
* [AR-1048](https://armbian.atlassian.net/browse/AR-1048) - Rpi 内核图像在升级时不更新
* [AR-1043](https://armbian.atlassian.net/browse/AR-1043) - linux- firdware 仓库分支从"主"改为"主"
* [AR-973](https://armbian.atlassian.net/browse/AR-973) - 启动楼在更新到 2021.10 后失败。
* [AR-871](https://armbian.atlassian.net/browse/AR-871) - Debian SID 破损的壁纸

### Story

* [AR-1074](https://armbian.atlassian.net/browse/AR-1074) - 将所有 CURRENT 切换为 5.15.y,将 EDGE 切换为 5.16.y。
* [AR-1009](https://armbian.atlassian.net/browse/AR-1009) - Armbian 框架扩展和 UEFI 支持

### Closed tasks

* [AR-1100](https://armbian.atlassian.net/browse/AR-1100) - 支持Orange Pi R1+ LTS
* [AR-1084](https://armbian.atlassian.net/browse/AR-1084) Debian 桌面支持 3D。
* [AR-1078](https://armbian.atlassian.net/browse/AR-1078) - 添加额外的论坛插件并调整设置
* [AR-1068](https://armbian.atlassian.net/browse/AR-1068) 为 Focal 和 Jammy 添加 gnome-system-monitor。
* [AR-1049](https://armbian.atlassian.net/browse/AR-1049) - 添加支持内核 5.15.y 的 ZFS
* [AR-1044](https://armbian.atlassian.net/browse/AR-1044) - 改进对 Raspberry Pi 的支持
* [AR-1041](https://armbian.atlassian.net/browse/AR-1041) - JetHome: 修补 brcm\(AP6255\)固件链接
* [AR-1040](https://armbian.atlassian.net/browse/AR-1040) - 重构 armbian-bsp-cli 软件包创建
* [AR-931](https://armbian.atlassian.net/browse/AR-931) - 使用 Docker 图像构建内核
* [AR-893](https://armbian.atlassian.net/browse/AR-893) - 清理 rockchip64 u-boot 假想
* [AR-757](https://armbian.atlassian.net/browse/AR-757) - 添加 Raspberry Pi
* [AR-586](https://armbian.atlassian.net/browse/AR-586) - 执行 Nanopi M4V2 的风扇控制器

## v21.08 (2021-08-31)

### Solved Bugs

* [AR-886](https://armbian.atlassian.net/browse/AR-886) - u-boot 软件包命名
* [AR-885](https://armbian.atlassian.net/browse/AR-885) - Odroid C4 / HC4 启动失败
* [AR-881](https://armbian.atlassian.net/browse/AR-881) - 首次登录显示"已降级"
* [AR-879](https://armbian.atlassian.net/browse/AR-879) - RK3328 5.10 QQ GPU 失败。
* [AR-875](https://armbian.atlassian.net/browse/AR-875) - 主页修正
* [AR-874](https://armbian.atlassian.net/browse/AR-874) - 为 eBin 添加 SATA 固定
* [AR-873](https://armbian.atlassian.net/browse/AR-873) - khadas vim3 无声音
* [AR-872](https://armbian.atlassian.net/browse/AR-872) - 当将 u-boot 恢复到最后已知时, 有些板板被损坏
* [AR-867](https://armbian.atlassian.net/browse/AR-867) - H6 冻结
* [AR-863](https://armbian.atlassian.net/browse/AR-863) - 在基于 H3 的板上也注意到不稳定的 u-boot
* [AR-862](https://armbian.atlassian.net/browse/AR-862) - 规范化的 RK3399 xorg 配置
* [AR-857](https://armbian.atlassian.net/browse/AR-857) - 非目标图像上的 Qemu 自定义钩钩执行
* [AR-854](https://armbian.atlassian.net/browse/AR-854) - 松皮书 PRO 桌面不建于 CI
* [AR-853](https://armbian.atlassian.net/browse/AR-853) - 制作 BSP 文件时缺少文件夹
* [AR-852](https://armbian.atlassian.net/browse/AR-852) - 放置壁纸出错
* [AR-850](https://armbian.atlassian.net/browse/AR-850) - 禁用 XFWM 桌面上的 XFCE4 堆肥器使其运行更平滑
* [AR-844](https://armbian.atlassian.net/browse/AR-844) - CI 取错了内核
* [AR-835](https://armbian.atlassian.net/browse/AR-835) - 模拟 GLX 桌面失败
* [AR-834](https://armbian.atlassian.net/browse/AR-834) - 边缘 v 网络怪异
* [AR-833](https://armbian.atlassian.net/browse/AR-833) - Khadas Edge V 无 HDMI 音频
* [AR-830](https://armbian.atlassian.net/browse/AR-830) - CI 在开始构建新图像之前需要使用 rsync 缓存。
* [AR-829](https://armbian.atlassian.net/browse/AR-829) - CI 管道在签名 rootfs 缓存时找不到一些文件
* [AR-825](https://armbian.atlassian.net/browse/AR-825) - 在 RK3399 上修复与 I2S 相关的错误
* [AR-824](https://armbian.atlassian.net/browse/AR-824) - 车站板和内核 5.12.y 上的断裂 wifi
* [AR-823](https://armbian.atlassian.net/browse/AR-823) - 松木 H64 不启动内核 5.12.y
* [AR-822](https://armbian.atlassian.net/browse/AR-822) - Motd 不支持的虚假报告
* [AR-821](https://armbian.atlassian.net/browse/AR-821) - Docker 创建失败, 无法装入寄存器密钥
* [AR-820](https://armbian.atlassian.net/browse/AR-820) - 损坏的 Odroid C2 音频补丁
* [AR-819](https://armbian.atlassian.net/browse/AR-819) - 线卫重播错误
* [AR-818](https://armbian.atlassian.net/browse/AR-818) - 在通过 CI 构建选中的图像时, 状态更改为用户创建
* [AR-816](https://armbian.atlassian.net/browse/AR-816) - ZRAM 在杰斯顿纳诺遗产中缺失
* [AR-780](https://armbian.atlassian.net/browse/AR-780) - Nanopi R4S USB 断裂。
* [AR-779](https://armbian.atlassian.net/browse/AR-779) - 新的 bsp 包很常见, 每个分支的更改都不再有效
* [AR-777](https://armbian.atlassian.net/browse/AR-777) - Docker 不安装在 Hirsute 主机上
* [AR-776](https://armbian.atlassian.net/browse/AR-776) - Tinkerboard 遗产有一些麻烦启动
* [AR-774](https://armbian.atlassian.net/browse/AR-774) - Orangepi 立特 2 EDGE 失败 :
* [AR-770](https://armbian.atlassian.net/browse/AR-770) - 将内核切换到 EDGE 时 U-boot 失败安装
* [AR-764](https://armbian.atlassian.net/browse/AR-764) - 顶部配置利用/脆弱性
* [AR-749](https://armbian.atlassian.net/browse/AR-749) - Allwinner A20 在 5.12.y/2021.04 上的启动。
* [AR-748](https://armbian.atlassian.net/browse/AR-748) - 信头安装破损
* [AR-747](https://armbian.atlassian.net/browse/AR-747) - 深层桌面不想重启/ 启动
* [AR-744](https://armbian.atlassian.net/browse/AR-744) - Nanopi K2 S905 网络断裂
* [AR-741](https://armbian.atlassian.net/browse/AR-741) - Pinebook pro 桌面缺失调制解调器
* [AR-740](https://armbian.atlassian.net/browse/AR-740) - Vnstat 丢弃垃圾
* [AR-737](https://armbian.atlassian.net/browse/AR-737) - Jetson 纳米在装货机编译中抛出一些错误
* [AR-736](https://armbian.atlassian.net/browse/AR-736) - Rockpi S u-boot 不基于 GCC. -10。
* [AR-713](https://armbian.atlassian.net/browse/AR-713) - 开发板特定桌面事务正在进入普通桌面包
* [AR-593](https://armbian.atlassian.net/browse/AR-593) - Rockpi S 不启动基于主线的内核

### Epic

* [AR-788](https://armbian.atlassian.net/browse/AR-788) - 添加一些 Khadas 设备的官方支持

### Story

* [AR-877](https://armbian.atlassian.net/browse/AR-877) - 构建- 全部需要每个图像的单独日志
* [AR-847](https://armbian.atlassian.net/browse/AR-847) - Tinkerboard 2 支持
* [AR-746](https://armbian.atlassian.net/browse/AR-746) - 将 EDGE 升级为 5.12.y。
* [AR-734](https://armbian.atlassian.net/browse/AR-734) - CSC 对 Avnet MicroZed 的支持
* [AR-214](https://armbian.atlassian.net/browse/AR-214) - CI 改进
* [AR-202](https://armbian.atlassian.net/browse/AR-202) - 丢弃包装补丁并引入自己的包装
* [AR-42](https://armbian.atlassian.net/browse/AR-42) - 合并包装补丁

### Closed tasks

* [AR-892](https://armbian.atlassian.net/browse/AR-892) - 促进 Bullseye 到支持
* [AR-890](https://armbian.atlassian.net/browse/AR-890) - 启用了 3D 的桌面分析
* [AR-887](https://armbian.atlassian.net/browse/AR-887) - 可重新启用 Debian Stretch 寄存器更新
* [AR-882](https://armbian.atlassian.net/browse/AR-882) - 优化图像压缩
* [AR-876](https://armbian.atlassian.net/browse/AR-876) - 将软件包列表成一行
* [AR-869](https://armbian.atlassian.net/browse/AR-869) - 将 Linux 上的 ZFS 升级为 v2.1.0\(Focal / Bionic 只\ )
* [AR-865](https://armbian.atlassian.net/browse/AR-865) - 更新 2.5G NIC 在 Helios64 上的驱动程序
* [AR-864](https://armbian.atlassian.net/browse/AR-864) - 将 EDGE 升级为 K5.13.y
* [AR-859](https://armbian.atlassian.net/browse/AR-859) - 设置 - [apt.armbian.com](http://apt.armbian.com) - 将默认重定向到 http 而不是 https
* [AR-856](https://armbian.atlassian.net/browse/AR-856) - 基本 RC 分支建设支持
* [AR-846](https://armbian.atlassian.net/browse/AR-846) - 添加 Ubuntu 21.10 缩写
* [AR-794](https://armbian.atlassian.net/browse/AR-794) - Khadas 边缘- V 支持
* [AR-793](https://armbian.atlassian.net/browse/AR-793) - Khadas VIM3L 支持
* [AR-792](https://armbian.atlassian.net/browse/AR-792) - 初步 Khadas VIM3 支持
* [AR-791](https://armbian.atlassian.net/browse/AR-791) - Khadas VIM2 支持
* [AR-790](https://armbian.atlassian.net/browse/AR-790) - 初步 Khadas VIM1 支持
* [AR-785](https://armbian.atlassian.net/browse/AR-785) - 将主线启动控制台移动到 Rockpi S 上的 UART0
* [AR-784](https://armbian.atlassian.net/browse/AR-784) - 添加 Nvidia Jetson 纳诺遗产内核
* [AR-782](https://armbian.atlassian.net/browse/AR-782) - 在 CLI 图像上提供 NFS 挂载功能
* [AR-778](https://armbian.atlassian.net/browse/AR-778) - 不要预先安装过时的 apt-transport-https
* [AR-768](https://armbian.atlassian.net/browse/AR-768) - 移动 Odroid XU4 EDGE 到主线源
* [AR-745](https://armbian.atlassian.net/browse/AR-745) - chroot 包装: 将脚本构建为单独的函数
* [AR-743](https://armbian.atlassian.net/browse/AR-743) - 延迟首个运行的自动日志
* [AR-732](https://armbian.atlassian.net/browse/AR-732) - 解锁 Ubuntu Hirsute 作为支持的目标
* [AR-714](https://armbian.atlassian.net/browse/AR-714) - 调整支持状态
* [AR-665](https://armbian.atlassian.net/browse/AR-665) - rk3399 补丁失败
* [AR-649](https://armbian.atlassian.net/browse/AR-649) - 添加 Rockchip VPU 支持 5.11.y
* [AR-635](https://armbian.atlassian.net/browse/AR-635) - 为 Zero2 添加遗留内核
* [AR-537](https://armbian.atlassian.net/browse/AR-537) - 创建 Armbian “虚拟” 构建目标以 VM 运行
* [AR-519](https://armbian.atlassian.net/browse/AR-519) - Odroid N2 主线 u-boot 用于 edge 内核
* [AR-315](https://armbian.atlassian.net/browse/AR-315) - 在 armbian-install 内添加对 GPT 表格的支持

## v21.05.6 (2021-06-21)

已解决的缺陷

Orangepi 0 的更新图像

* [AR-593](https://armbian.atlassian.net/browse/AR-593) - Rockpi S 不启动主线内核

## v21.05.3 (2021-05-24)

已解决的缺陷

* [AR-780](https://armbian.atlassian.net/browse/AR-780) - Nanopi R4S USB 断裂。
* [AR-816](https://armbian.atlassian.net/browse/AR-780) - ZRAM 在杰斯顿纳诺遗产中缺失

## v21.05.2 (2021-05-24)

已解决的缺陷

* [AR-748](https://armbian.atlassian.net/browse/AR-748) - 信头安装破损
* [AR-740](https://armbian.atlassian.net/browse/AR-740) - Vnstat 丢弃垃圾
* [AR-764](https://armbian.atlassian.net/browse/AR-764) - 解决 Htop 安全问题

已关闭的任务

ZFS 更新为 v2.0.4(在 32bit Odroid HC1 和 64bit N2,Focal 和 Bionic 用户土地上测试)。
为大多数开发板添加了带有 EDGE Linux 5.12.y 的 Hirsute CLI 图像

## v21.05 (2021-05-09)

已解决的缺陷

* [AR-730](https://armbian.atlassian.net/browse/AR-730) - 更新寄存器时复制包出错

* [AR-729](https://armbian.atlassian.net/browse/AR-729) - 调整大小和 armbian-install 的分区对齐

* [AR-711](https://armbian.atlassian.net/browse/AR-711) - Nanopi K2/Odroids 上的网络麻烦。

* [AR-709](https://armbian.atlassian.net/browse/AR-709) - Tinkerboard AP 客户端连接时的崩溃

* [AR-708](https://armbian.atlassian.net/browse/AR-708) - 缺少用于编译 u-boot 的库

* [AR-707](https://armbian.atlassian.net/browse/AR-707) - 检测到错误的键盘代码

* [AR-705](https://armbian.atlassian.net/browse/AR-705) - 建设旧 u-boot 时的汇编问题

* [AR-698](https://armbian.atlassian.net/browse/AR-698) - XU4 - 当前内核与插头的奇异性

* [AR-697](https://armbian.atlassian.net/browse/AR-697) - 修复 Meson64 默认州长

* [AR-688](https://armbian.atlassian.net/browse/AR-688) - Firefly 启动断裂

* [AR-674](https://armbian.atlassian.net/browse/AR-674) - 用户无法在 Gnome 上更改桌面壁纸

* [AR-666](https://armbian.atlassian.net/browse/AR-666) - ZSH 升级时禁用

* [AR-662](https://armbian.atlassian.net/browse/AR-662) - 分发支持状态没有写入 /etc/armbian-release

* [AR-659](https://armbian.atlassian.net/browse/AR-659) - Rootfs 图像在构建过程中用完 inode

* [AR-653](https://armbian.atlassian.net/browse/AR-653) - 与 gnome 的构建器问题

* [AR-647](https://armbian.atlassian.net/browse/AR-647) - 无线驱动程序 8811CU 在 5.11.y 上断裂

* [AR-646](https://armbian.atlassian.net/browse/AR-646) - 5.11.y 上的 Bootsplash 断裂编译

* [AR-644](https://armbian.atlassian.net/browse/AR-644) - 无线驱动 8188 EU 自 5.9.y 断裂并禁用。

* [AR-636](https://armbian.atlassian.net/browse/AR-636) - Odroid N2+ 损失额外的 freq 值

* [AR-585](https://armbian.atlassian.net/browse/AR-585) - HDMI-CEC 不在 rockchip64 遗产上工作。

* [AR-88](https://armbian.atlassian.net/browse/AR-88) - 香蕉 Pi M3 不启动

已完成的项目

* [AR-694](https://armbian.atlassian.net/browse/AR-694) - 创建基于 Jira 的桌面测试检查表

* [AR-457](https://armbian.atlassian.net/browse/AR-457) - 启用本地的 arm/arm64 大楼

* [AR-454](https://armbian.atlassian.net/browse/AR-454) - 用于新框架的额外桌面配置

* [AR-444](https://armbian.atlassian.net/browse/AR-444) - 改进下载基础设施 阶段 2

* [AR-200](https://armbian.atlassian.net/browse/AR-200) - 改进桌面镜像

已关闭的任务

* [AR-714](https://armbian.atlassian.net/browse/AR-714) - 调整支持状态

* [AR-710](https://armbian.atlassian.net/browse/AR-710) - 创建 Imx edge 分支

* [AR-706](https://armbian.atlassian.net/browse/AR-706) - 弹出 Allwinner u-boot 到 2021.04

* [AR-704](https://armbian.atlassian.net/browse/AR-704) - 以 motd 区分边缘和普通图像

* [AR-696](https://armbian.atlassian.net/browse/AR-696) - 改进 Nvidia Jetson Nano 支持

* [AR-673](https://armbian.atlassian.net/browse/AR-673) - 添加少许丢失的软件包

* [AR-670](https://armbian.atlassian.net/browse/AR-670) - 在内核源头外加 Linux- wardware 附加的密尔罗

* [AR-667](https://armbian.atlassian.net/browse/AR-667) - 移动 Meson64 DEV 到 5.10.y。

* [AR-657](https://armbian.atlassian.net/browse/AR-657) - 添加如何手动闪光靴装载器的指令

* [AR-656](https://armbian.atlassian.net/browse/AR-656) - 在缓存下载时执行超时

* [AR-654](https://armbian.atlassian.net/browse/AR-654) - 解决 NanoPi M4V2 在当前和 dev 中的稳定性问题

* [AR-651](https://armbian.atlassian.net/browse/AR-651) - NanoPC-T4 遗留:启用 USB-C DisplayPort & eDP 退出

* [AR-648](https://armbian.atlassian.net/browse/AR-648) - 解析 mvebu 上的 GPIO 和 PWM 补丁

* [AR-645](https://armbian.atlassian.net/browse/AR-645) - 从固定承诺中除去 rtl8812au ID,如果它是从主建的

* [AR-643](https://armbian.atlassian.net/browse/AR-643) - 弹出 DEV 内核到 5.11.y

* [AR-634](https://armbian.atlassian.net/browse/AR-634) - 添加 OrangepiR1+

* [AR-633](https://armbian.atlassian.net/browse/AR-633) - 在 sun8i-ce 平台上启用硬件 PRNG/TRNG/SHA

* [AR-613](https://armbian.atlassian.net/browse/AR-613) - test/beta Impg 自动制造器

* [AR-612](https://armbian.atlassian.net/browse/AR-612) - 更新 pine64 安装指令

* [AR-600](https://armbian.atlassian.net/browse/AR-600) - RK3399's: 添加多媒体和 OC 的重叠

* [AR-599](https://armbian.atlassian.net/browse/AR-599) - 启用 HDMI- CEC 和 ISP1 相机支持 rk3399 和 rockchip64 遗留文件

* [AR-369](https://armbian.atlassian.net/browse/AR-369) - 检查内核配置变化

## v21.02.4 (2021-04-04)

 添加 Nvidia Jetson Nano(社区支持目标)

重建 Odroid N2, H4, HC4 的图像

## v21.02.3 (2021-03-09)

 所有内核都收到上游更新

 所有图像已重建

固定重启 meson64 家族(Odroid N2,C2,H4,HC4)的麻烦。

ZSH 升级固定

为 NanoPC T4 提供 Type-C DP 支持。

* [AR-654](https://armbian.atlassian.net/browse/AR-654) - NanoPi M4V2 稳定修整流和 dev

Allwinner a20 在许多情况下未能 init hdmi / 固定(所有图像都需要重建)

* [AR-660](https://armbian.atlassian.net/browse/AR-660) - 试图改善 Helios64 的稳定。

## v21.02.2 (2021-02-16)

 所有内核都收到上游更新

* [AR-633](https://armbian.atlassian.net/browse/AR-633) - 在 sun8i-ce 平台上启用硬件 PRNG/TRNG/SHA

* [AR-636](https://armbian.atlassian.net/browse/AR-636) - Odroid N2+ 损失额外的 freq 值

## v21.02.1 (2021-02-03)

已完成的项目

* [AR-235](https://armbian.atlassian.net/browse/AR-235) - 执行设备树编辑器

* [AR-476](https://armbian.atlassian.net/browse/AR-476) - 向 Odroid N2 添加声音

* [AR-485](https://armbian.atlassian.net/browse/AR-485) - 改进多核心汇编

* [AR-487](https://armbian.atlassian.net/browse/AR-487) - 重排下载页面

* [AR-508](https://armbian.atlassian.net/browse/AR-508) - 添加 Odroid HC4

* [AR-546](https://armbian.atlassian.net/browse/AR-546) - 添加的 Pine64 Pinecube

* [AR-566](https://armbian.atlassian.net/browse/AR-566) 新增 Nanopi R4S。

* [AR-568](https://armbian.atlassian.net/browse/AR-568) - 添加 Orangepizero 2 WIP 目标。

* [AR-571](https://armbian.atlassian.net/browse/AR-571) - 移动 Meson64 DEV 到 5.10.y。

* [AR-589](https://armbian.atlassian.net/browse/AR-589) - 通过 armbian-zsh 包件添加 ZShell

* [AR-590](https://armbian.atlassian.net/browse/AR-590) - ZRAM 增强 - 从 tmp 解开互换配置

已解决的缺陷

* [AR-365](https://armbian.atlassian.net/browse/AR-365) - 在 Amlogic, Rockchip 设备上未正确检测到的 4k

* [AR-440](https://armbian.atlassian.net/browse/AR-440) - 在某些情况下在 1st 登录时显示的错误

* [AR-512](https://armbian.atlassian.net/browse/AR-512) - 为 Opi3 和其他具有内核 5.10 导体的装置修复以太网。

* [AR-514](https://armbian.atlassian.net/browse/AR-514) - 下载和验证不完全可靠

* [AR-547](https://armbian.atlassian.net/browse/AR-547) - 第一次登录: 添加一个不存在的键盘变体

* [AR-548](https://armbian.atlassian.net/browse/AR-548) - mvebu DFS 似乎导致系统悬挂在高 I/O 下。

* [AR-557](https://armbian.atlassian.net/browse/AR-557) - GCC 兼容性问题

* [AR-559](https://armbian.atlassian.net/browse/AR-559) - 首个登录脚本 - 并不是所有本地都有 UTF8 编码

* [AR-565](https://armbian.atlassian.net/browse/AR-565) - SATA 在 HC4 上的不识别

* [AR-570](https://armbian.atlassian.net/browse/AR-570) - 在 getty superform.conf 中的不当顺序

* [AR-584](https://armbian.atlassian.net/browse/AR-584) - Nanopi M4V2 悬挂在蓝牙装载上

* [AR-595](https://armbian.atlassian.net/browse/AR-595) - Rockpi 4B 1GB 不启动

* [AR-605](https://armbian.atlassian.net/browse/AR-605) - 在 Odroid C4 / HC4 上引发麻烦。

* [AR-606](https://armbian.atlassian.net/browse/AR-606) - 强制启动脚本更新丢出一些错误

* [AR-608](https://armbian.atlassian.net/browse/AR-608) - 损坏的建筑 out-of-tree 模块

* [AR-610](https://armbian.atlassian.net/browse/AR-610) - Nanopi Neo2 有时黑色的 nic does & #39; t init

* [AR-615](https://armbian.atlassian.net/browse/AR-615) - Helios64 不稳定的 2.5Gbps 接口在 LK5.x 上

* [AR-616](https://armbian.atlassian.net/browse/AR-616) - Ubuntu Bionic ZSH/BASH 改变问题。

* [AR-617](https://armbian.atlassian.net/browse/AR-617) - 本地化检测 Q#39; 在某些情况下不能正常工作

* [AR-627](https://armbian.atlassian.net/browse/AR-627) - Ubuntu 更新正在覆盖欢迎屏幕

* [AR-629](https://armbian.atlassian.net/browse/AR-629) - Odroid HC4 SATA 故障

* [AR-631](https://armbian.atlassian.net/browse/AR-631) - Orangepi Zero2 断开的网络

* [AR-632](https://armbian.atlassian.net/browse/AR-632) - 桌面在第二次运行时加载失败

已关闭的任务

* [AR-163](https://armbian.atlassian.net/browse/AR-163) - 系统清理分配默认

* [AR-206](https://armbian.atlassian.net/browse/AR-206) - 改进当前 Renegade(roc-rk3328-cc)上的内存性能

* [AR-399](https://armbian.atlassian.net/browse/AR-399) - 改进松皮书 PRO 支持

* [AR-467](https://armbian.atlassian.net/browse/AR-467) - 允许返回 AUFS 支持

* [AR-472](https://armbian.atlassian.net/browse/AR-472) - 添加支持 Ubuntu 20.10 Groovy

* [AR-517](https://armbian.atlassian.net/browse/AR-517) - Mark Bionic 构造主机已弃用

* [AR-520](https://armbian.atlassian.net/browse/AR-520) - 在构建脚本中将 Rock64 移动到 CSC

* [AR-525](https://armbian.atlassian.net/browse/AR-525) - 更新 Rockchip 32bit 到 5.9.y

* [AR-526](https://armbian.atlassian.net/browse/AR-526) - 将 mvebu- dev 内核移动到 5.9+

* [AR-551](https://armbian.atlassian.net/browse/AR-551) - 更新风扇配置, 启用网络 LED 并启用 UPS 计时器

* [AR-552](https://armbian.atlassian.net/browse/AR-552) - UHS SDR104 模式用于 Helios64 和 roc-rk3399-pc

* [AR-553](https://armbian.atlassian.net/browse/AR-553) - 更新构建器, 以从镜像中的 api 获取网络种子

* [AR-554](https://armbian.atlassian.net/browse/AR-554) - OdroidN2 以太网失败 Pt2

* [AR-556](https://armbian.atlassian.net/browse/AR-556) - 添加 vnstat 和 ZFS 支持到 MOTD

* [AR-558](https://armbian.atlassian.net/browse/AR-558) - 将 mvebu 电流切换为 K5.9

* [AR-563](https://armbian.atlassian.net/browse/AR-563) - 改进信头汇编

* [AR-576](https://armbian.atlassian.net/browse/AR-576) - 在 RockpiS 上启用调试

* [AR-579](https://armbian.atlassian.net/browse/AR-579) - 改进(oh-my) ZSH 装载速度

* [AR-587](https://armbian.atlassian.net/browse/AR-587) - 为 rk3399 家族修复内核切换

* [AR-594](https://armbian.atlassian.net/browse/AR-594) - 将 Meson64 u-boot 升级为 2020.10

* [AR-598](https://armbian.atlassian.net/browse/AR-598) - 切换 rockchip64 u-boot 到 2020.10

* [AR-601](https://armbian.atlassian.net/browse/AR-601) - 将 sunxi- 当前移动到 5.10.y

* [AR-603](https://armbian.atlassian.net/browse/AR-603) - 为 roc-rk3399-pc 启用 SPI 启动选项

* [AR-607](https://armbian.atlassian.net/browse/AR-607) - 将当前 Meson64 移动到 5.10.y

* [AR-609](https://armbian.atlassian.net/browse/AR-609) - 将 Mvebu 电流移动到 5.10.y

* [AR-611](https://armbian.atlassian.net/browse/AR-611) - 将 rockchip64-current 切换为 5.10.y。

* [AR-614](https://armbian.atlassian.net/browse/AR-614) - 升级 ZFS 包

* [AR-618](https://armbian.atlassian.net/browse/AR-618) - 将 mvebu64 流升级为 5.10.y

* [AR-619](https://armbian.atlassian.net/browse/AR-619) - 泵式 Rockchip 电流至 5.10.y

* [AR-620](https://armbian.atlassian.net/browse/AR-620) - 默认启用 NanoPi R4S 的网络链接

* [AR-622](https://armbian.atlassian.net/browse/AR-622) - 在当前和 dev 中为 Station-M1 启用 DMC

* [AR-623](https://armbian.atlassian.net/browse/AR-623) - 启用 RTC(hym8563)在 dev 和电流中的车站 P1

* [AR-624](https://armbian.atlassian.net/browse/AR-624) - 提供在第一次登录时跳过自动检测的选项

* [AR-628](https://armbian.atlassian.net/browse/AR-628) - 弹出 Meson64 u-boot 到 2021.01

* [AR-630](https://armbian.atlassian.net/browse/AR-630) - 弹跳 Odroid XU4 DEV 到 5.10.y。

## v20.11.10 (2021-01-25)

由于种子系统腐败,所有图像都重建

## v20.11.9 (2021-01-23)

破碎 Nanopi 尼欧 buster 图像重建,新增车站 M1 和 P1 遗留图像, Odroid XU4 更新

## v20.11.8 (2021-01-17)

* [AR-614](https://armbian.atlassian.net/browse/AR-614) - 将 Focal 和 Buster(仅 64bit)的 ZFS 升级为 v2.0.1

## v20.11.7 (2021-01-06)

* [AR-605](https://armbian.atlassian.net/browse/AR-605) - 在 Odroid C4 / HC4 上引发麻烦。

所有图像都重建了 之前的建筑里有几幅被破坏的图像

## v20.11.6 (2021-01-03)

* [AR-601](https://armbian.atlassian.net/browse/AR-601) - 将 sunxi- 当前移动到 5.10.y

* [AR-235](https://armbian.atlassian.net/browse/AR-235) - 在 armbian-config 中执行设备树编辑器

* [AR-589](https://armbian.atlassian.net/browse/AR-589) - 添加 armbian-zsh 包件

* [AR-590](https://armbian.atlassian.net/browse/AR-590) - ZRAM 增强 - 从 tmp 解开互换配置

* [AR-554](https://armbian.atlassian.net/browse/AR-554) - 修复 Odroid N2 以太网失败

* [AR-556](https://armbian.atlassian.net/browse/AR-556) - 添加 vnstat 和 ZFS 支持到 MOTD

* [AR-579](https://armbian.atlassian.net/browse/AR-579) - 改进(oh-my) ZSH 装载速度

* [AR-512](https://armbian.atlassian.net/browse/AR-512) - 为 Opi3 和其他具有内核 5.10 导体的装置修复以太网。

* [AR-547](https://armbian.atlassian.net/browse/AR-547) - 第一次登录: 添加一个不存在的键盘变体

* [AR-565](https://armbian.atlassian.net/browse/AR-565) - HC4 上的 Fix SATA 不被识别

* [AR-595](https://armbian.atlassian.net/browse/AR-595) - 固定 Rockpi 4B 1GB 不启动

## v20.11.5 (2020-12-31)

 [AR-566](https://armbian.atlassian.net/browse/AR-566) - 添加 Nanopi R4S 预览图像

## v20.11.4 (2020-12-15)

* [在 Helios64 上重新添加意外删除的网络驱动程序](https://forum.armbian.com/topic/16476-eth1-25-vanished-upgrade-to-20113-5914-rockchip64/)
在 armbian-config 软件安装器中添加 OpenHab 3

* [AR-587](https://armbian.atlassian.net/browse/AR-587) - 为 rk3399 家族修复内核切换

## v20.11.3 (2020-12-12)

缺陷修复版本

* [AR-559](https://armbian.atlassian.net/browse/AR-559) - 首个登录脚本 - 并不是所有本地都有 UTF8 编码
* [AR-163](https://armbian.atlassian.net/browse/AR-163) - 系统清理分配默认
* [AR-206](https://armbian.atlassian.net/browse/AR-206) - 改进当前 Renegade(roc-rk3328-cc)上的内存性能
* [AR-472](https://armbian.atlassian.net/browse/AR-472) - 添加支持 Ubuntu 20.10 Groovy
* [AR-476](https://armbian.atlassian.net/browse/AR-476) - 向 Odroid N2 添加声音
* [AR-485](https://armbian.atlassian.net/browse/AR-485) - 改进多核心汇编
* [AR-487](https://armbian.atlassian.net/browse/AR-487) - 重排下载页面
* [AR-508](https://armbian.atlassian.net/browse/AR-508) - 添加 Odroid HC4
* [AR-514](https://armbian.atlassian.net/browse/AR-514) - 下载和验证不完全可靠
* [AR-517](https://armbian.atlassian.net/browse/AR-517) - Mark Bionic 构造主机已弃用
* [AR-525](https://armbian.atlassian.net/browse/AR-525) - 更新 Rockchip 32bit 到 5.9.y
* [AR-526](https://armbian.atlassian.net/browse/AR-526) - 将 mvebu- dev 内核移动到 5.9+
* [AR-546](https://armbian.atlassian.net/browse/AR-546) - 添加的 Pine64 Pinecube
* [AR-547](https://armbian.atlassian.net/browse/AR-547) - 第一次登录: 添加一个不存在的键盘变体
* [AR-548](https://armbian.atlassian.net/browse/AR-548) - mvebu DFS 似乎导致系统悬挂在高 I/O 下。
* [AR-551](https://armbian.atlassian.net/browse/AR-551) - 更新风扇配置, 启用网络 LED 并启用 UPS 计时器
* [AR-552](https://armbian.atlassian.net/browse/AR-552) - UHS SDR104 模式用于 Helios64 和 roc-rk3399-pc
* [AR-553](https://armbian.atlassian.net/browse/AR-553) - 更新构建器, 以从镜像中的 api 获取网络种子
* [AR-556](https://armbian.atlassian.net/browse/AR-556) - 添加 vnstat 和 ZFS 支持到 MOTD
* [AR-557](https://armbian.atlassian.net/browse/AR-557) - GCC 兼容性问题
* [AR-558](https://armbian.atlassian.net/browse/AR-558) - 将 mvebu 电流切换为 K5.9
* [AR-563](https://armbian.atlassian.net/browse/AR-563) - 改进信头汇编
* [AR-565](https://armbian.atlassian.net/browse/AR-565) - SATA 在 HC4 上的不识别
* [AR-568](https://armbian.atlassian.net/browse/AR-568) - 添加 Orangepizero 2 WIP 目标。
* [AR-570](https://armbian.atlassian.net/browse/AR-570) - 在 getty superform.conf 中的不当顺序
* [AR-571](https://armbian.atlassian.net/browse/AR-571) - 移动 Meson64 DEV 到 5.10.y。

## v20.11.1 (2020-12-04)

* [AR-551](https://armbian.atlassian.net/browse/AR-551) - 更新风扇配置, 启用网络 LED 并启用 UPS 计时器
* [AR-565](https://armbian.atlassian.net/browse/AR-565) - SATA 在 HC4 上的不识别
更新的 Odroid C4/HC4, Helios64, Rockpi 4* 图像和 rockchip64 内核

## v20.11 (2020-11-24)

已完成的项目

* [AR-2](https://armbian.atlassian.net/browse/AR-2) - 改进下载基础设施 阶段 1
* [AR-151](https://armbian.atlassian.net/browse/AR-151) - 整合 JMCCs 多媒体脚本
* [AR-230](https://armbian.atlassian.net/browse/AR-230) - 决定如何处理电视盒
* [AR-412](https://armbian.atlassian.net/browse/AR-412) - 更新 Odroid XU4 内核
* [AR-424](https://armbian.atlassian.net/browse/AR-424) - 改进 HTOP 配置
* [AR-456](https://armbian.atlassian.net/browse/AR-456) - 将 Allwinner u-boot 升级为 2020.10
* [AR-476](https://armbian.atlassian.net/browse/AR-476) - 向 Odroid N2 添加声音
* [AR-485](https://armbian.atlassian.net/browse/AR-485) - 改进多核心汇编
* [AR-508](https://armbian.atlassian.net/browse/AR-508) - 添加 Odroid HC4
* [AR-509](https://armbian.atlassian.net/browse/AR-509) - 将 meson64 升级为 5.9.y。
* [AR-510](https://armbian.atlassian.net/browse/AR-510) - 移动介质(Odroid C1)到 5.9.y。
* [AR-532](https://armbian.atlassian.net/browse/AR-532) - 将 Odroid C4 从遗留的 u-boot 移动到主线上

已解决的缺陷

* [AR-314](https://armbian.atlassian.net/browse/AR-314) - 下载页面上与 SHA 文件的链接错误
* [AR-372](https://armbian.atlassian.net/browse/AR-372) - Meson64 重启失败 内核 5.7
* [AR-373](https://armbian.atlassian.net/browse/AR-373) - Rock64 no HDMI (必须解插)。
* [AR-382](https://armbian.atlassian.net/browse/AR-382) - 在更大的内存设备上修复 zram 创建
* [AR-391](https://armbian.atlassian.net/browse/AR-391) - 警告需要重启后不会消失
* [AR-407](https://armbian.atlassian.net/browse/AR-407) - 首个登录脚本中的错误
* [AR-417](https://armbian.atlassian.net/browse/AR-417) - HTOP 在 Bullseye 中需要更高的软件包版本
* [AR-420](https://armbian.atlassian.net/browse/AR-420) - GPIO SPI 补丁在 Rockchip64 上失败
* [AR-422](https://armbian.atlassian.net/browse/AR-422) - 升级时显示不当版本
* [AR-425](https://armbian.atlassian.net/browse/AR-425) - 更改大小已完成, 但消息不会消失
* [AR-428](https://armbian.atlassian.net/browse/AR-428) - Firefox 初始配置有不同的位置,然后是 ESR 变体
* [AR-436](https://armbian.atlassian.net/browse/AR-436) - Rockpi S 报告邮递脚本中的一些错误
* [AR-437](https://armbian.atlassian.net/browse/AR-437) - MOTD 界面细节问题
* [AR-439](https://armbian.atlassian.net/browse/AR-439) - 自动重建将图像状态设置为 USER_BUILT
* [AR-441](https://armbian.atlassian.net/browse/AR-441) - Odroid C4 遗留的启动符问题
* [AR-452](https://armbian.atlassian.net/browse/AR-452) - 修复第一个启动位置选择并添加桌面朗切换
* [AR-459](https://armbian.atlassian.net/browse/AR-459) - 缺少来自 Bullseye 桌面的软件包 libreoffice-style-tango
* [AR-471](https://armbian.atlassian.net/browse/AR-471) - 减轻 Git 服务器故障
* [AR-482](https://armbian.atlassian.net/browse/AR-482) - Htop 不向普通用户显示 CPU 速度,而是正确显示为根
* [AR-484](https://armbian.atlassian.net/browse/AR-484) - Odroid C4 拒绝启动
* [AR-491](https://armbian.atlassian.net/browse/AR-491) - Helios4 上的 LED 不工作
* [AR-493](https://armbian.atlassian.net/browse/AR-493) - 补丁未创建
* [AR-494](https://armbian.atlassian.net/browse/AR-494) - Fix armbian-hardware-opitimization 未运行
* [AR-505](https://armbian.atlassian.net/browse/AR-505) - armbian-hardware-optimization:在出现于/proc/interrupts 之前应用的 eth0 tweak。
* [AR-527](https://armbian.atlassian.net/browse/AR-527) - Rockchip 32bit 来源被移除。
* [AR-528](https://armbian.atlassian.net/browse/AR-528) - 改进从仓库创建图像
* [AR-529](https://armbian.atlassian.net/browse/AR-529) - Z28 PRO 设备树在主线上不存在

已关闭的任务

* [AR-284](https://armbian.atlassian.net/browse/AR-284) - 讨论是否有更清洁的方法安装铬
* [AR-350](https://armbian.atlassian.net/browse/AR-350) - 切换 rock64 到主线 u-boot
* [AR-351](https://armbian.atlassian.net/browse/AR-351) - 切换 rockpro64 到主线 u-boot
* [AR-363](https://armbian.atlassian.net/browse/AR-363) - 将 mvebu 电流切换为 K5.8.y
* [AR-380](https://armbian.atlassian.net/browse/AR-380) - 重访 RTL8812AU 驱动程序
* [AR-387](https://armbian.atlassian.net/browse/AR-387) - 从 rk3399-bluetooth 服务切换到 btbcm,用于在 dev/current 装入 firmware/patchram。
* [AR-388](https://armbian.atlassian.net/browse/AR-388) - XU4 - 引入新的 Mem freq 缩放补丁和可重用
* [AR-390](https://armbian.atlassian.net/browse/AR-390) - 添加 Radxa Rockpi 4C
* [AR-400](https://armbian.atlassian.net/browse/AR-400) - 启用 rockchip64-legacy 中的重叠
* [AR-401](https://armbian.atlassian.net/browse/AR-401) - 启用为 ROCK Pi 4 创建 SPI flash u-boot 图像
* [AR-403](https://armbian.atlassian.net/browse/AR-403) - 启用 rk3399-legacy 中的重叠
* [AR-404](https://armbian.atlassian.net/browse/AR-404) - 将叛逆者切换到主线 u-boot
* [AR-409](https://armbian.atlassian.net/browse/AR-409) - 将 imx6 当前内核移至 5.8.y
* [AR-413](https://armbian.atlassian.net/browse/AR-413) - 提高 Helios64 的 eMMC 模块的可靠性。
* [AR-415](https://armbian.atlassian.net/browse/AR-415) - 提高 Helios64 的重启可靠性
* [AR-416](https://armbian.atlassian.net/browse/AR-416) - 移动 Rockchip 32bit 到 5.8.y。
* [AR-419](https://armbian.atlassian.net/browse/AR-419) - 为 NanopiNeo3 添加专用 DT
* [AR-445](https://armbian.atlassian.net/browse/AR-445) - 系统化- journal 不与 armbian-ramlog 旋转
* [AR-458](https://armbian.atlassian.net/browse/AR-458) - 更新板支持状态
* [AR-461](https://armbian.atlassian.net/browse/AR-461) - 添加 Armbian 到 Neofetch
* [AR-462](https://armbian.atlassian.net/browse/AR-462) - 调整 helios64 设备树名,以匹配上游 Linux
* [AR-464](https://armbian.atlassian.net/browse/AR-464) - 将 Libre 计算机重置到主线 u-boot
* [AR-472](https://armbian.atlassian.net/browse/AR-472) - 添加支持 Ubuntu 20.10 Groovy
* [AR-473](https://armbian.atlassian.net/browse/AR-473) - 添加交互式选项, 用于使用 Armbian 寄存器的预编译包
* [AR-477](https://armbian.atlassian.net/browse/AR-477) - rockchip64 板的高级回收选项
* [AR-483](https://armbian.atlassian.net/browse/AR-483) - ROCK Pi 4C 上的固定模拟(3.5 Jack)音频
* [AR-490](https://armbian.atlassian.net/browse/AR-490) - 在 Odroid N2 上启用 RTC
* [AR-495](https://armbian.atlassian.net/browse/AR-495) - 允许使用内核的建筑图像 5.8.17+ 和 5.9.2+
* [AR-499](https://armbian.atlassian.net/browse/AR-499) - 启用 G12/Odroidn2 的监视器
* [AR-504](https://armbian.atlassian.net/browse/AR-504) - Helios64:将 fusb302 驱动程序切换到主线上,并允许 DP 在 TypeC 上方。
* [AR-511](https://armbian.atlassian.net/browse/AR-511) - 切换 rockchip64-current 到 linux 5.9.y
* [AR-513](https://armbian.atlassian.net/browse/AR-513) - 将 Odroid XU4 内核上移
* [AR-515](https://armbian.atlassian.net/browse/AR-515) - 将 imx6 升级为 5.9.y。
* [AR-521](https://armbian.atlassian.net/browse/AR-521) - 与 rsync 交换 mv
* [AR-522](https://armbian.atlassian.net/browse/AR-522) - 允许为 Rockchip64 dwmac 接口设置 MTU
* [AR-523](https://armbian.atlassian.net/browse/AR-523) - 启用 CONFIG_TARGET_CORE 用于 ISSCSI 目标支持
* [AR-524](https://armbian.atlassian.net/browse/AR-524) - 更新 rockpis 遗留内核
* [AR-531](https://armbian.atlassian.net/browse/AR-531) - 请检查为何一个更新- initramfs 无法在更新时中断 Ubuntu initrd 制作

## v20.08.22 (2020-11-8)

增加了 Odroid HC4 的 WIP 图像
更新的 Odroid C4, N2, C2, Lafrite, Lepotato, KVIM1 的图像

## v20.08.13 (2020-10-19)

* [AR-363](https://armbian.atlassian.net/browse/AR-363) - 将 mvebu 电流切换为 K5.8.y
* [AR-466](https://armbian.atlassian.net/browse/AR-466) - 启用 Helios64 上的恢复按钮
* [AR-416](https://armbian.atlassian.net/browse/AR-416) - 移动 Rockchip 32bit 到 5.8.y。
* [AR-476](https://armbian.atlassian.net/browse/AR-476) - 向 Odroid N2 添加声音
更新所有内核
重建 Helios4,Helios64 和 Odroid N2 的图像

## v20.08.11 (2020-10-16)

* [AR-465](https://armbian.atlassian.net/browse/AR-465) - Helios64 无法启动 EMMC
启用 Ubuntu 20.10 Groovy 作为 CSC 构建选项(需要构建参数 EXPERT=“是”)
更新 u-boot 加载器到 2020.10 在 Allwinner 平台上
更新所有内核
更新 Helios 64 的图像
添加选项, 从仓库预建包中构建镜像, 从而大幅改善构建时间, 以防您不需要重建内核。

## v20.08.8 (2020-10-05)

* [AR-463](https://armbian.atlassian.net/browse/AR-463) - 改善 Helios64 稳定性,更新图像
适应 Helios64 设备树名, 以匹配上游 Linux

## v20.08.4 (2020-09-23)

* [AR-399](https://armbian.atlassian.net/browse/AR-399) - 改进 Pinebook PRO 支持,更新图像
更新的 Helios64 图像

## v20.08.3 (2020-09-21)

* 更新基于主线内核的图像到 Linux 5.8.10
* 所有其他内核都更新到各自最新版本
* 通过动态显示网络状态、 GPU 临时、 改进的 CPU 速度显示来改进 htop
* 固定网络共享的 usbip
* 固定 Odroid C4 启动脚本错误; 添加正常和更高的 CPU 速度
* 为 Helios64 添加了许多改进
* 启用 GPU 温度在 htop 中为 XU4, meson64 (Odroid N2/N2+)和 rockchip64/32
* Firefox 的固定初始配置
* Rockchip64 NIC 的固定 tx 卸载
* 将岩芯 32bit 移动到 5.8.y( Tinkerboard / MiQi) 上
* 通过混合 OPP,提高了 RK3399 的稳定性。
* 修正了一组与加密根文件系统有关的错误
* 启用对 mvebu64 / Espressobin 的硬件监视支持
* 界面细节修饰
* 默认允许在 Nanopi Neo3 上使用 I2S 和 spdif
* 在 ZRAM 显示中修正错误的内存计算
* 修复防止运行 xrdp 的首条日志错误
* 将 Espressobin 内核移至 5.8.y
* 调整/ 固定 Kali Linux wifi 注射补丁

已知缺陷：

* 一些 Rockpro64 板在升级上有困难
* Bananapi M3 EMMC 无法从 EMMC 中启动( 解决方案可用)
* H6 一些板块的稳定问题
* RockpiS 显示升级时出现一些错误, 但升级为缓冲
* 4K 和基于 meson64 板的主线上的音频

## v20.08 (2020-08-20)

已完成的项目

* [AR-45](https://armbian.atlassian.net/browse/AR-45) - 使第一个登录更方便用户
* [AR-71](https://armbian.atlassian.net/browse/AR-71) - 创建文档: 我们将如何使用 Jira
* [AR-182](https://armbian.atlassian.net/browse/AR-182) - 统一/合并内核配置
* [AR-201](https://armbian.atlassian.net/browse/AR-201) - 引入 CI 自动测试设施
* [AR-227](https://armbian.atlassian.net/browse/AR-227) - 将 Espressobin 移动到 K5.6
* [AR-313](https://armbian.atlassian.net/browse/AR-313) - 在离线模式下工作的能力
* [AR-320](https://armbian.atlassian.net/browse/AR-320) - 对 Rockpi E 的初始支持
* [AR-324](https://armbian.atlassian.net/browse/AR-324) - 添加 Rockchip RK322X SoC 支持
* [AR-328](https://armbian.atlassian.net/browse/AR-328) - Meson64 移动电流到 5.7.y
* [AR-329](https://armbian.atlassian.net/browse/AR-329) - 切换 sunxi dev 目标到内核 5.7
* [AR-331](https://armbian.atlassian.net/browse/AR-331) - 启用内核启动喷射作为选项
* [AR-335](https://armbian.atlassian.net/browse/AR-335) - 改进补丁制作
* [AR-392](https://armbian.atlassian.net/browse/AR-392) - 添加 Odroid N2+
* [AR-402](https://armbian.atlassian.net/browse/AR-402) - 添加 Helios64

已解决的缺陷

* [AR-282](https://armbian.atlassian.net/browse/AR-282) - Rockpi 4B 1Gb 不启动现代内核 / u-boot
* [AR-295](https://armbian.atlassian.net/browse/AR-295) - Odroid C2:升级后不再使用 USB 设备。
* [AR-298](https://armbian.atlassian.net/browse/AR-298) - 缺少默认 Selinux 政策
* [AR-303](https://armbian.atlassian.net/browse/AR-303) - 为 BPI M2 零创建下载页面
* [AR-305](https://armbian.atlassian.net/browse/AR-305) - K- 工人在 Allwinner 设备上创建负载
* [AR-319](https://armbian.atlassian.net/browse/AR-319) - Armbian 配置失败 切换内核
* [AR-330](https://armbian.atlassian.net/browse/AR-330) - Shell 检查错误
* [AR-332](https://armbian.atlassian.net/browse/AR-332) - 当制作所有内核时 - 建筑有时会失败
* [AR-337](https://armbian.atlassian.net/browse/AR-337) - Odroid XU4 Memcopy 慢化于所有 Kernel 5.x 80MB/sec,而不是 370+MB/sec。
* [AR-338](https://armbian.atlassian.net/browse/AR-338) - Bananapi R2 完全不启动
* [AR-340](https://armbian.atlassian.net/browse/AR-340) 修复 Nanopi M4V2 的 Wi-Fi。
* [AR-348](https://armbian.atlassian.net/browse/AR-348) - 确认 RK3399 TcpOffloading 错误
* [AR-352](https://armbian.atlassian.net/browse/AR-352) - 在 H3 板上固定随机的 MAC
* [AR-354](https://armbian.atlassian.net/browse/AR-354) - 支持用户提供的 EDID 公司软件
* [AR-355](https://armbian.atlassian.net/browse/AR-355) - 回移植 Linux v5.8 fbtft/fb_st7789v 反向颜色, 适当的γ
* [AR-356](https://armbian.atlassian.net/browse/AR-356) - 构建多个 u-boot 目标间断
* [AR-371](https://armbian.atlassian.net/browse/AR-371) - CPU 频率缩放在 H6 上断裂
* [AR-378](https://armbian.atlassian.net/browse/AR-378) - 增加初始磁盘的地址室
* [AR-381](https://armbian.atlassian.net/browse/AR-381) Debian Bullseye 缺少 selinux-policy-default。
* [AR-393](https://armbian.atlassian.net/browse/AR-393) - 询问在初始运行时设置本地地址

已关闭的任务

* [AR-28](https://armbian.atlassian.net/browse/AR-28) - 新增的 GCC 编译器
* [AR-225](https://armbian.atlassian.net/browse/AR-225) - 对 BOARD 和 FAMILY 引入 PACKAGE_LIST。
* [AR-300](https://armbian.atlassian.net/browse/AR-300) - 启用 HDMI 音频用于 OrangePi 4
* [AR-317](https://armbian.atlassian.net/browse/AR-317) - 将 Odroid XU4 dev 移动到主线+补丁中
* [AR-318](https://armbian.atlassian.net/browse/AR-318) - 升级 Odroid XU4 遗产内核
* [AR-321](https://armbian.atlassian.net/browse/AR-321) - 将 Meson(C1)电流升级为 5.7.y
* [AR-323](https://armbian.atlassian.net/browse/AR-323) - 允许为 Rockpi S 安装到 SD NAND
* [AR-326](https://armbian.atlassian.net/browse/AR-326) - 使 USB3 支持 ROCK Pi E 与其他 rk3328 板平齐。
* [AR-327](https://armbian.atlassian.net/browse/AR-327) - 泵式 imx6 电流内核到 5.7.y
* [AR-333](https://armbian.atlassian.net/browse/AR-333) - 更新 Odroid XU4 内核
* [AR-334](https://armbian.atlassian.net/browse/AR-334) - 清理启动环境文件
* [AR-336](https://armbian.atlassian.net/browse/AR-336) - 添加对便宜的 2.5GB USB 网络的守护者的支持
* [AR-341](https://armbian.atlassian.net/browse/AR-341) - 后续 N2 CPU 无限
* [AR-349](https://armbian.atlassian.net/browse/AR-349) - 将主线 u-boot 更新到 v2020.07,用于 rockchip64 和 rk3399。
* [AR-357](https://armbian.atlassian.net/browse/AR-357) - IRQ 亲和度改进型 G12B
* [AR-358](https://armbian.atlassian.net/browse/AR-358) - 添加对 Neo 3 的初始支持
* [AR-361](https://armbian.atlassian.net/browse/AR-361) - 更新 Odroid XU4 bot.ini。
* [AR-362](https://armbian.atlassian.net/browse/AR-362) - HDMI 音效支持 Allwinner A10, A20, A31。
* [AR-364](https://armbian.atlassian.net/browse/AR-364) - 将 sunxi 的遗产改为 5.4.y, 现为 5.7.y。
* [AR-366](https://armbian.atlassian.net/browse/AR-366) - 将当前 rockchip/64 移动到 5.7.y
* [AR-383](https://armbian.atlassian.net/browse/AR-383) - Tapatalk 插件的升级
* [AR-389](https://armbian.atlassian.net/browse/AR-389) - 添加 PACKAGE_LIST_BOARD_REMOVE 选项

## v20.05.7 (2020-07-02)

* [AR-308](https://armbian.atlassian.net/browse/AR-308) - 禁用 HDMI 在 u-boot 为 rk3399 板
* [AR-338](https://armbian.atlassian.net/browse/AR-338) - Bananapi R2 完全不启动
* [AR-337](https://armbian.atlassian.net/browse/AR-337) - Odroid XU4 Memcopy 慢化于所有 Kernel 5.x 80MB/sec,而不是 370+MB/sec。
更新图像用于: NanoPC T4, Nanopi M4, Nanopi M4v2, Nanopi Neo4, Orangepi 4, Firefly RK3399, Bananapi R2, Odroid XU4。

## v20.05.6 (2020-06-19)

* [AR-324](https://armbian.atlassian.net/browse/AR-324) - 添加 Rockchip RK322X SoC 支持
* [AR-320](https://armbian.atlassian.net/browse/AR-320) - 对 Rockpi E 的初始支持
* [AR-323](https://armbian.atlassian.net/browse/AR-323) - 允许为 Rockpi S 安装到 SD NAND

## v20.05.5

未发布，已跳过

## v20.05.4 (2020-06-16)

* [AR-311](https://armbian.atlassian.net/browse/AR-311) - 在 Focal 上的 Initrd 可能会得到腐败的后续修复

## v20.05.3 (2020-06-10)

* [AR-300](https://armbian.atlassian.net/browse/AR-300) - 启用 HDMI 音频用于 OrangePi 4
* [AR-305](https://armbian.atlassian.net/browse/AR-305) - K- 工人在 Allwinner 设备上创建负载
* [AR-282](https://armbian.atlassian.net/browse/AR-282) - Rockpi 4B 1Gb does & #39;t 靴式现代内核 / u-boot

## v20.05.2 (2020-06-05)

* [AR-294](https://armbian.atlassian.net/browse/AR-294) - Focal 上的 Initrd 可能会腐败

## v20.05.1 (2020-05-31)

嘉广

已完成的项目

* [AR-108](https://armbian.atlassian.net/browse/AR-108) - 将剩余内核升级为 5.4.y
* [AR-158](https://armbian.atlassian.net/browse/AR-158) - 更新 3rd 派对无线驱动器
* [AR-159](https://armbian.atlassian.net/browse/AR-159) - 在 mvebu 家族上切换假 hwhlight 到硬件 RTC
* [AR-168](https://armbian.atlassian.net/browse/AR-168) - 添加 NanoPi R2S 板支持
* [AR-180](https://armbian.atlassian.net/browse/AR-180) - 在 5.4.y 下方的内核上更新线卫驱动程序
* [AR-184](https://armbian.atlassian.net/browse/AR-184) - 改进 RockchipRK3399 设备的慢速启动
* [AR-185](https://armbian.atlassian.net/browse/AR-185) - 更改下载图像压缩格式
* [AR-190](https://armbian.atlassian.net/browse/AR-190) - 更新 RTL88x2BU 的无线驱动程序
* [AR-196](https://armbian.atlassian.net/browse/AR-196) - 尽可能将 u-boot 升级为 2020.04
* [AR-201](https://armbian.atlassian.net/browse/AR-201) - 引入 CI 自动测试设施
* [AR-207](https://armbian.atlassian.net/browse/AR-207) - 将 rockpis-dev 合并为 rockchip64
* [AR-208](https://armbian.atlassian.net/browse/AR-208) - Mvebu 家族的合并 u-boot 变体
* [AR-210](https://armbian.atlassian.net/browse/AR-210) - 添加支持更多关于 Rockchip RK3288 设备的 HDMI 决议
* [AR-215](https://armbian.atlassian.net/browse/AR-215) - 将 meson64 dev 分支移动到 5.6.y
* [AR-221](https://armbian.atlassian.net/browse/AR-221) - 将 imx6 流升级为 5.6.y
* [AR-222](https://armbian.atlassian.net/browse/AR-222) - 端口 Docker 图像建筑到 Ubuntu 20.04
* [AR-226](https://armbian.atlassian.net/browse/AR-226) - 添加硬核 Odroid C4 主线 u-boot / 内核
* [AR-236](https://armbian.atlassian.net/browse/AR-236) - 附 Meson64 CURRENT 至 5.6.y。
* [AR-238](https://armbian.atlassian.net/browse/AR-238) - 更新寄存器中的 hostapd, PSD 和主题包
* [AR-247](https://armbian.atlassian.net/browse/AR-247) - 振兴 Udoo 板
* [AR-250](https://armbian.atlassian.net/browse/AR-250) - 改进外部补丁的使用
* [AR-253](https://armbian.atlassian.net/browse/AR-253) - 为信头添加预置脚本
* [AR-254](https://armbian.atlassian.net/browse/AR-254) - 添加香蕉 Pi M2 零
* [AR-257](https://armbian.atlassian.net/browse/AR-257) - 用最新的上游内核将 Odroid C1 带回 EOL
* [AR-260](https://armbian.atlassian.net/browse/AR-260) - 添加 Nanopi A64 板支持
* [AR-261](https://armbian.atlassian.net/browse/AR-261) - 添加 Rockpi S 主线板支持
* [AR-262](https://armbian.atlassian.net/browse/AR-262) - 将 Allwinner 开发分支移至 5.6.y。
* [AR-278](https://armbian.atlassian.net/browse/AR-278) - 在 Ubuntu Focal 中添加 snap 自由铬
* [AR-279](https://armbian.atlassian.net/browse/AR-279) - 添加硬核 Odroid C4 库存内核

已解决的缺陷

* [AR-109](https://armbian.atlassian.net/browse/AR-109) - 某些板板上升级工作不适当
* [AR-165](https://armbian.atlassian.net/browse/AR-165) - 与 Rock64 和岩石 PRO 的不稳定性
* [AR-177](https://armbian.atlassian.net/browse/AR-177) - 在 Nanopi Neo2 黑色上没有串行设备控制台
* [AR-181](https://armbian.atlassian.net/browse/AR-181) - Odroid N2 在 USB rsync 备份时发生碰撞
* [AR-198](https://armbian.atlassian.net/browse/AR-198) - 奥利姆克斯 莱姆 2 不从 EMMC 启动
* [AR-204](https://armbian.atlassian.net/browse/AR-204) - 更新时缺少 CPUfreq 默认值
* [AR-205](https://armbian.atlassian.net/browse/AR-205) - 在 dev 和电流中没有 OrangePi 4 的音效输出
* [AR-211](https://armbian.atlassian.net/browse/AR-211) - Chrony 无法在 Ubuntu Focal 上启动
* [AR-212](https://armbian.atlassian.net/browse/AR-212) - 随机 MAC 在 Nanopi R2S 上
* [AR-220](https://armbian.atlassian.net/browse/AR-220) - 由于 mesa 套件损坏, 禁用 Bionic 中的 3D 支持
* [AR-231](https://armbian.atlassian.net/browse/AR-231) - Meson64 上不稳定的 stmmac 网络驱动程序
* [AR-237](https://armbian.atlassian.net/browse/AR-237) - 桌面安装在 Ubuntu Focal 上安装 Gnome3 桌面
* [AR-239](https://armbian.atlassian.net/browse/AR-239) - Chrony 无法在 Focal 上启动
* [AR-240](https://armbian.atlassian.net/browse/AR-240) - 断裂的 VFAT 内核升级
* [AR-244](https://armbian.atlassian.net/browse/AR-244) - H5 上的热阻塞不适当
* [AR-245](https://armbian.atlassian.net/browse/AR-245) - 主机不会向上
* [AR-248](https://armbian.atlassian.net/browse/AR-248) - Odroid C4 CPU 速度限制在 1.5Ghz。
* [AR-249](https://armbian.atlassian.net/browse/AR-249) - CI 测试的问题
* [AR-251](https://armbian.atlassian.net/browse/AR-251) - 修复内核 5.7.y 包补丁
* [AR-255](https://armbian.atlassian.net/browse/AR-255) - 修复 Debian 镜像 URL
* [AR-263](https://armbian.atlassian.net/browse/AR-263) - 在 Renegade 上修复音频
* [AR-269](https://armbian.atlassian.net/browse/AR-269) - 添加正确的 CPU 调节器配置 NanoPI R1
* [AR-274](https://armbian.atlassian.net/browse/AR-274) - 在最小图像中添加缺失的 iozone3 包
* [AR-277](https://armbian.atlassian.net/browse/AR-277) - 下载页面上出色的夜色和稳定的图像
* [AR-286](https://armbian.atlassian.net/browse/AR-286) - Armbian-resize-filesystem 由于在 Bullseye 中缺少 fdisk , 第一次运行失败。
* [AR-287](https://armbian.atlassian.net/browse/AR-287) - 确保在任何情况下安装密码设置- initramfs

已关闭的任务

* [AR-150](https://armbian.atlassian.net/browse/AR-150) - 禁用 Stretch 图像创建 Helios4 和 Clearfog
* [AR-157](https://armbian.atlassian.net/browse/AR-157) - 添加 Ubuntu Focal 20.04 作为支持的构建主机
* [AR-186](https://armbian.atlassian.net/browse/AR-186) - 无头图像上的黑名单 3D 引擎
* [AR-189](https://armbian.atlassian.net/browse/AR-189) - 将 8189ES 的无线驱动程序从补丁移动到 git
* [AR-195](https://armbian.atlassian.net/browse/AR-195) - 在所有建筑中添加 Ubuntu 20.04
* [AR-209](https://armbian.atlassian.net/browse/AR-209) - 在 u-boot 中禁用 CONFIG_VIDEO_DE2,用于 Allwinner 设备
* [AR-213](https://armbian.atlassian.net/browse/AR-213) - 为 .xz 图像制作手册并检查其认证
* [AR-228](https://armbian.atlassian.net/browse/AR-228) - 启用 Nanopi A64 上的音频和 USB
* [AR-229](https://armbian.atlassian.net/browse/AR-229) - 与 AUFS 配合 DEV 内核
* [AR-232](https://armbian.atlassian.net/browse/AR-232) - 切换 Odroid XU4 DEV 分支到 Libreelec 分支
* [AR-234](https://armbian.atlassian.net/browse/AR-234) - 禁用每两周更新 ZSH
* [AR-242](https://armbian.atlassian.net/browse/AR-242) - 启用 SELinux
* [AR-252](https://armbian.atlassian.net/browse/AR-252) - 改进源代码清理
* [AR-258](https://armbian.atlassian.net/browse/AR-258) - 启用 PCIe PHY 与 Mezzanine NVME
* [AR-259](https://armbian.atlassian.net/browse/AR-259) - 为 RK3399-ROC-PC 在电流中添加 mp8859 调节器
* [AR-264](https://armbian.atlassian.net/browse/AR-264) - 启用 RTL8723DS WiFI 驱动程序
* [AR-265](https://armbian.atlassian.net/browse/AR-265) - 从支持的主机 OS 中删除 Xenial
* [AR-266](https://armbian.atlassian.net/browse/AR-266) - 在 Linux Mint 和 Debian Buster 上修复对本土建筑的依赖性
* [AR-267](https://armbian.atlassian.net/browse/AR-267) - 在 Allwinner 内核上启用 Cedrus 视频加速
* [AR-268](https://armbian.atlassian.net/browse/AR-268) - 为 Allwinner H6 添加更高的时钟
* [AR-270](https://armbian.atlassian.net/browse/AR-270) - 在 Allwinner H3 中添加对另类控制台 UARTs 的支持 u-boot
* [AR-271](https://armbian.atlassian.net/browse/AR-271) - DDR 时钟率降低至 504MHz,用于 H5 板。
* [AR-280](https://armbian.atlassian.net/browse/AR-280) - 根据支持级别更新 CONF,CSC 和 WIP 状态。
* [AR-285](https://armbian.atlassian.net/browse/AR-285) - 改进 Allwinner H6 上的热减速
* [AR-288](https://armbian.atlassian.net/browse/AR-288) - 在开发板配置文件中添加供应商名称

## v20.02.12 (2020-04-27)

* 为 Odroid C4 添加预览图像

## v20.02.8 (2020-03-26)

* 更新上游版本的内核,同步和测试内核源下载

## v20.02.7 (2020-03-26)

* 更新的图像用于 Rockpi S, Odroid XU4 和 FriendlyARM 纳诺普克 T3, T3+, M3, Fire3

## v20.02.6 (2020-03-23)

* Rockpi S 和 Orangepi 4 的更新图像
* 更新 armbian-config (已固定 OMV 安装器)

## v20.02.5 (2020-03-19)

* 更新了 Orangepi 4, Bananapi 和 Rockpi S 的图像

## v20.02.4 (2020-03-18)

* 添加了 Nanopi R2S 和 Bananapi M2 0 的图像
* Odroud XU4 核心更新

## v20.02.3 (2020-02-21)

* 更新勒马铃薯, Khadas Vim1, La Frite, Nanopik2 S905, Odroid N2/C2 的图像 - 修饰音频
* 更新 Orangepi 4 - 启动加载器问题的图像

## v20.02.2 (2020-02-18)

志鲁

任务

* [AR-46](https://armbian.atlassian.net/browse/AR-46) - 支持单个函数运行
* [AR-47](https://armbian.atlassian.net/browse/AR-47) - 添加 Docker 外壳支持
* [AR-49](https://armbian.atlassian.net/browse/AR-49) - 将 sunxi 内核移到 5.4.y
* [AR-79](https://armbian.atlassian.net/browse/AR-79) - 检查和调整 AUFS 补丁为 5.4.y。
* [AR-80](https://armbian.atlassian.net/browse/AR-80) - 将 imx6 移动到 5.4.y。
* [AR-81](https://armbian.atlassian.net/browse/AR-81) - 在 5.4.y 启用 Meson64 DEV
* [AR-82](https://armbian.atlassian.net/browse/AR-82) - 将 Mvebu64 / Espressobin dev 内核移动到 5.4.y
* [AR-84](https://armbian.atlassian.net/browse/AR-84) - 将当前 rockchip64 移动到 5.4.y
* [AR-85](https://armbian.atlassian.net/browse/AR-85) - 调整后的太阳座 R69
* [AR-90](https://armbian.atlassian.net/browse/AR-90) - 添加对 Nanopi M4 v2 的支持。
* [AR-92](https://armbian.atlassian.net/browse/AR-92) - 从 rk3399 上的 cpuid 启用稳定的 MAC 地址
* [AR-96](https://armbian.atlassian.net/browse/AR-96) - 更新 Xradio 无线驱动程序
* [AR-97](https://armbian.atlassian.net/browse/AR-97) - 支持的标签在下载页面上正确构建
* [AR-98](https://armbian.atlassian.net/browse/AR-98) - 启用缺失的 Kuberenetes 内核依赖
* [AR-100](https://armbian.atlassian.net/browse/AR-100) - 添加 Debian Bullseye 和 Ubuntu Focal
* [AR-112](https://armbian.atlassian.net/browse/AR-112) - RockPi S 上启用的内部 WLAN
* [AR-113](https://armbian.atlassian.net/browse/AR-113) - 仅在选中时安装线卫工具
* [AR-114](https://armbian.atlassian.net/browse/AR-114) - 在 Orangepi Win 上启用音频解码器
* [AR-115](https://armbian.atlassian.net/browse/AR-115) - 添加 Realtek RTL8811CU 和 RTL8821C 芯片的驱动程序
* [AR-116](https://armbian.atlassian.net/browse/AR-116) - 删除 8189es 上令人讨厌的调试消息填充日志
* [AR-117](https://armbian.atlassian.net/browse/AR-117) - 添加松树 H64 型号 B
* [AR-124](https://armbian.atlassian.net/browse/AR-124) - 启用无线在 Rockpi-S 上
* [AR-127](https://armbian.atlassian.net/browse/AR-127) - 重构无线补丁
* [AR-128](https://armbian.atlassian.net/browse/AR-128) - 添加松书 WIP 支持 PRO
* [AR-129](https://armbian.atlassian.net/browse/AR-129) - 移动 NanopiM4 V2 和 松 H64 在支持下
* [AR-134](https://armbian.atlassian.net/browse/AR-134) - 在 OdroidXU4 和 NanopiFire3/T3/T3+上更新 AUFS 版本。
* [AR-138](https://armbian.atlassian.net/browse/AR-138) - 更新 RK3399 遗产内核(Nanopi M4,T4,Neo4)至最新上游版本。
* [AR-139](https://armbian.atlassian.net/browse/AR-139) - 南皮 R1 - 移动主序控制台到底盘上的 ttyS1
* [AR-143](https://armbian.atlassian.net/browse/AR-143) - 为他们的正式文件创建 OpenHab 安装指令
* [AR-146](https://armbian.atlassian.net/browse/AR-146) - 更新 Rockchip 流到最近的上游内核版本
* [AR-147](https://armbian.atlassian.net/browse/AR-147) - 启用 Allwinner H6 上的模拟音频
* [AR-148](https://armbian.atlassian.net/browse/AR-148) - [mvebu-current] 固定 cpufreq(动态频率缩放)
* [AR-149](https://armbian.atlassian.net/browse/AR-149) - [mvebu-current] 修复 pcie 问题
* [AR-153](https://armbian.atlassian.net/browse/AR-153) - 在主线内核上启用 USB3 为 Rock64/Renegade , 并启用 RK3328
* [AR-154](https://armbian.atlassian.net/browse/AR-154) - 在 Allwinner H6 中添加模拟音频驱动程序
* [AR-155](https://armbian.atlassian.net/browse/AR-155) - 在 Allwinner 板上启用 Cedrus 视频加速支持
* [AR-167](https://armbian.atlassian.net/browse/AR-167) - 为 Odroid 添加上游补丁 XU4
* [AR-172](https://armbian.atlassian.net/browse/AR-172) - USB3 对 Rockchip 的支持

缺陷

* [AR-74](https://armbian.atlassian.net/browse/AR-74) - 未创建的用户补丁目录
* [AR-76](https://armbian.atlassian.net/browse/AR-76) - Rockchip64 缺少 CPU_MIN 变量
* [AR-77](https://armbian.atlassian.net/browse/AR-77) - Orangepi RK 3399 错误的开发板名称变量
* [AR-83](https://armbian.atlassian.net/browse/AR-83) - 内核 5.4.y 的包装补丁断裂
* [AR-86](https://armbian.atlassian.net/browse/AR-86) - CPU freq 缩放用于 H6 does & #39; t 工作在 K5.4
* [AR-88](https://armbian.atlassian.net/browse/AR-88) - 香蕉 Pi M3 不启动
* [AR-89](https://armbian.atlassian.net/browse/AR-89) - Tinkerboard S does & #39; t 起始于 eMMC
* [AR-91](https://armbian.atlassian.net/browse/AR-91) - 损坏的 Allwinner 重叠
* [AR-94](https://armbian.atlassian.net/browse/AR-94) - Espressobin v7 带 2gb 的公羊未能启动
* [AR-102](https://armbian.atlassian.net/browse/AR-102) - Rockpis 遗存内核丢失的包装补丁
* [AR-103](https://armbian.atlassian.net/browse/AR-103) - PPA 添加源的方法在 Ubuntu 上失败 。
* [AR-104](https://armbian.atlassian.net/browse/AR-104) - 32bit 锈蚀编译器将 QQ#39; t 运行新内核
* [AR-105](https://armbian.atlassian.net/browse/AR-105) - Orangepi Zero Plus 2 does & #39; t 启动
* [AR-106](https://armbian.atlassian.net/browse/AR-106) - 在 5.4.y 上架设电线护卫断层
* [AR-107](https://armbian.atlassian.net/browse/AR-107) - 改进编译器和 rootfs 下载程序
* [AR-110](https://armbian.atlassian.net/browse/AR-110) - 缺少 Nanopi Neo Plus2 的 Bionic 图像
* [AR-111](https://armbian.atlassian.net/browse/AR-111) - 一些版本的 Orangepi Win 没有启动现代内核
* [AR-118](https://armbian.atlassian.net/browse/AR-118) - NanoPi M4V2 eethnet 片断于一个 side
* [AR-123](https://armbian.atlassian.net/browse/AR-123) - OpenHAB2 安装失败
* [AR-125](https://armbian.atlassian.net/browse/AR-125) - 8188EUS 中断时的无线驱动程序 K4.14
* [AR-126](https://armbian.atlassian.net/browse/AR-126) - Nanopi M3/Fire3/PC3 汇编间断
* [AR-130](https://armbian.atlassian.net/browse/AR-130) - 各种 A64 板不稳定
* [AR-131](https://armbian.atlassian.net/browse/AR-131) 添加对第三版 Pinebook A64 面板的支持。
* [AR-133](https://armbian.atlassian.net/browse/AR-133) - Odroid XU4 遗产内核图像不稳定性
* [AR-141](https://armbian.atlassian.net/browse/AR-141) - Odroid XU4 电流与内核 5.4.y 似乎不稳定。
* [AR-142](https://armbian.atlassian.net/browse/AR-142) - 密码设置磁盘加密构建功能损坏
* [AR-144](https://armbian.atlassian.net/browse/AR-144) - Tinkerboard 断裂启动
* [AR-145](https://armbian.atlassian.net/browse/AR-145) - H3 板上缺失的 HDMI 音频
* [AR-152](https://armbian.atlassian.net/browse/AR-152) - 用 Bionic Mesa 更新显示问题
* [AR-164](https://armbian.atlassian.net/browse/AR-164) - Htop 套件不构建在 qemu 下 Ubuntu Focal 20.04
* [AR-166](https://armbian.atlassian.net/browse/AR-166) - 当用户被迫重建缓存时, Rootfs 缓存编号创建了 12h 窗口
* [AR-170](https://armbian.atlassian.net/browse/AR-170) - 没有为 SBC 连接的无线
* [AR-171](https://armbian.atlassian.net/browse/AR-171) - 修复在 MiQi 上的断裂装载过程
* [AR-173](https://armbian.atlassian.net/browse/AR-173) - 用于 rk3399 的内核头的 Fix makefile 4.4.210
* [AR-174](https://armbian.atlassian.net/browse/AR-174) - Teres 键盘不工作

需求

* [AR-48](https://armbian.atlassian.net/browse/AR-48) - 在 RK3399 板上弹出 u-boot 至 2020.01
* [AR-156](https://armbian.atlassian.net/browse/AR-156) - WIP orangepi 4 初步支持

## v19.11.3 (2019-11-20)

任务

* [AR-1](https://armbian.atlassian.net/browse/AR-1) - 添加分发支持类别
* [AR-4](https://armbian.atlassian.net/browse/AR-4) - 删除 Allwinner 遗留
* [AR-5](https://armbian.atlassian.net/browse/AR-5) - 丢弃 Udoo 家族,将 Udoo 板移动到新建的 imx6 家族中。
* [AR-9](https://armbian.atlassian.net/browse/AR-9) - 将 sunxi 后端重命名为 sunxi 后端
* [AR-10](https://armbian.atlassian.net/browse/AR-10) - 将 sunxi- dev 重命名为 sunxi- 当前
* [AR-11](https://armbian.atlassian.net/browse/AR-11) - 添加 Radxa Rockpi S 支持
* [AR-13](https://armbian.atlassian.net/browse/AR-13) - 将 rockchip64-default 重命名为 rockchip64-legacy
* [AR-14](https://armbian.atlassian.net/browse/AR-14) - 添加 rockchip64-current 作为主线源
* [AR-15](https://armbian.atlassian.net/browse/AR-15) - 删除 Rockchip 4.19.y NEXT,当前变为 5.3.y。
* [AR-16](https://armbian.atlassian.net/browse/AR-16) - 将 RK3399 默认重命名为遗留
* [AR-17](https://armbian.atlassian.net/browse/AR-17) - 将 Odroid XU4 重命名为下一个并默认为遗留的 4.14.y, 添加 DEV 5.4.y
* [AR-18](https://armbian.atlassian.net/browse/AR-18) - 添加 Odroid N2 当前主线
* [AR-19](https://armbian.atlassian.net/browse/AR-19) - 将 Odroid C1 移动到 meson 家族
* [AR-20](https://armbian.atlassian.net/browse/AR-20) - 将 mvebu64-default 重命名为 mvebu64-legacy
* [AR-21](https://armbian.atlassian.net/browse/AR-21) - 将 mvebu 默认重命名为 mvebu 遗留
* [AR-22](https://armbian.atlassian.net/browse/AR-22) - 将 mvebu- next 重命名为 mvebu- 当前
* [AR-23](https://armbian.atlassian.net/browse/AR-23) - 放弃 meson64 默认,接下来,当前变为以前的 DEV 5.3.y
* [AR-24](https://armbian.atlassian.net/browse/AR-24) - 丢弃 cubox 家族,在 imx6 下移动 Cubox/Hummingboard 板。
* [AR-26](https://armbian.atlassian.net/browse/AR-26) - 调整摩托
* [AR-27](https://armbian.atlassian.net/browse/AR-27) - 授权发行状态
* [AR-28](https://armbian.atlassian.net/browse/AR-28) - 新增的 GCC 编译器
* [AR-29](https://armbian.atlassian.net/browse/AR-29) - 执行 Ubuntu Eoan
* [AR-30](https://armbian.atlassian.net/browse/AR-30) - 每个开发板或家族添加桌面包
* [AR-31](https://armbian.atlassian.net/browse/AR-31) - 从图像文件名中删除( Ubuntu/Debian) 分发名称
* [AR-32](https://armbian.atlassian.net/browse/AR-32) - 从配置.sh 中移动拱形配置, 将 arm64 和 arnhf 配置文件分开
* [AR-33](https://armbian.atlassian.net/browse/AR-33) - β建筑的修订编号改为 day_in_the_year
* [AR-34](https://armbian.atlassian.net/browse/AR-34) - 补丁支持链接补丁
* [AR-35](https://armbian.atlassian.net/browse/AR-35) - 将 meson64 家族打破为 gxbb 和 gxl
* [AR-36](https://armbian.atlassian.net/browse/AR-36) - 添加 Nanopineo2 黑色
* [AR-38](https://armbian.atlassian.net/browse/AR-38) - 通过 armbian-config 将旧分支升级为新分支的选项
* [AR-41](https://armbian.atlassian.net/browse/AR-41) - 显示全时区信息
* [AR-43](https://armbian.atlassian.net/browse/AR-43) - 将 Odroid N2 合并为 meson64
* [AR-44](https://armbian.atlassian.net/browse/AR-44) - 启用所有建筑的 FORCE_BOOTSCRIPT_UPDATE
* [AR-57](https://armbian.atlassian.net/browse/AR-57) - 请求新建内核特性 CONFIG_BLK_DEV_DRBD
* [AR-60](https://armbian.atlassian.net/browse/AR-60) - 修改的日志. service
* [AR-63](https://armbian.atlassian.net/browse/AR-63) - Docker 维护功能

缺陷

* [AR-25](https://armbian.atlassian.net/browse/AR-25) - Armbian 调整大小停止在 Ubuntu 19.10 以上工作。
* [AR-40](https://armbian.atlassian.net/browse/AR-40) - 当更改控制台布局时, 它不会改变。
* [AR-51](https://armbian.atlassian.net/browse/AR-51) - 防止配置区域
* [AR-52](https://armbian.atlassian.net/browse/AR-52) - 破碎的桌面安装
* [AR-54](https://armbian.atlassian.net/browse/AR-54) - 上流软件包名称已更改
* [AR-55](https://armbian.atlassian.net/browse/AR-55) - 无线驱动程序移除 Odroid XU4 的补丁
* [AR-56](https://armbian.atlassian.net/browse/AR-56) - 缺少 CPU 调节器
* [AR-58](https://armbian.atlassian.net/browse/AR-58) - 无线在 Nanopi DUO &amp; Opi Zero 上的麻烦
* [AR-59](https://armbian.atlassian.net/browse/AR-59) - 压缩文件正在返回/var/log
* [AR-62](https://armbian.atlassian.net/browse/AR-62) - 各种 meson64 板上没有 HDMI 的声音
* [AR-64](https://armbian.atlassian.net/browse/AR-64) - Docker 需要根
* [AR-68](https://armbian.atlassian.net/browse/AR-68) - Pine64+ 上断裂的以太网

需求

* [AR-61](https://armbian.atlassian.net/browse/AR-61) - 添加对 LOCAL_MIRROR 的支持
* [AR-65](https://armbian.atlassian.net/browse/AR-65) - 在用户标签下移动配置
* [AR-66](https://armbian.atlassian.net/browse/AR-66) - 默认启用构建系统种子下载
* [AR-67](https://armbian.atlassian.net/browse/AR-67) - 想要在 Docker 下建设时安装 Docker
* [AR-69](https://armbian.atlassian.net/browse/AR-69) - 使用内核命令行代替补丁
* [AR-70](https://armbian.atlassian.net/browse/AR-70) - 在 meson64 上启用利马内核驱动程序
* [AR-73](https://armbian.atlassian.net/browse/AR-73) - 在 Rockpi 4 上启用 PCI ,并覆盖 GEN2 速度

## v5.98 (2019-10-09)

* 更改带有 chrony 的 ntptime
* 多个主机上的固定串台
* 新增 FriendlyARM ZeroPi。
* rockchip64 上启用的设备
* 将 RK3399 板撞到最近的内核, 重现图像和寄存器
* 将 odroidxu4 合并到默认值, 因为我们只有一个内核
* 固定的 Cubox 图像, 移动到存储内核
* 固定的低突触搜索速度

构建脚本：

* 脚本配置已迁移到用户标签
* 添加选项以创建最小图像, 大小为 500Mb 左右 BUILD_MINIMAL=“ 是 ”
* 增加了 MCIMX7SABRE 板(CSC)的初始支持
* xt-q8l-v10(CSC)的更新
* Docker 自动安装, 如果需要的话( 仅基于 Debian 的构建主机)
* 重构所有图像脚本, 使图像可以完全平行模式构建
* 添加一个文件, 用于存储每个开发板的组合 shell
* 将 Etcher 替换为 dd + 校验完成后直接燃烧图像
* 清理初始配置并删除混淆的高级选项

## v5.92 (2019-08-02)

* 更新的 sunxi NEXT(4.19.63)和 DEV(5.2.5)内核。
* 更新 htop 应用程序以显示 cpu 速度和温度( buster / disco)

## v5.91 (2019-07-31)

* 为 Helios4 和 Clearfog 创建新图像 Pro/Base
* 将 mvebu DEFAULT,NEXT 和 DEV 分支移动到下一个内核(LTS)和 U-boot 版本。
* 固定的 armada_thermal 传感器读取,调整的 Helios4 扇控制配置
* 为 ArmadaA388 SOMS 确定 ODT 数据信号为 DDRRAM
* 由于 Network 管理器中存在错误, 在某些情况下未能启动网络连接, 故重新创建了 Armbian Buster 图像

Armbian 配置：

* 添加 Emby 安装
* 更新 Plex 安装以使用 official repo
* 为手动配置 IP 添加了 netmask-to-CIDR 函数

## v5.90 (2019-07-07)

* 为所有面板添加 Armbian Buster 图像
* 添加 [Macchiatobin Doubleshot](https://www.armbian.com/macchiatobin-double-shot/) CSS 目标和图像
* 添加带有测试内核的图像 v5.1.y 用于: Orangepi3, Lite2, One+, PineH64, Odroid C1, Teres, 松皮书
* 添加无线 [drivers for 88x2bu](https://forum.armbian.com/topic/10549-rtl88x2bu-support-in-armbian/)
* 为 Nanopi K2 添加了 EMMC 支持( 启动尚未生效)
* 为 meson64 家族增加了双倍的 w1 重叠
* 更新的无线 [drivers for Realtek 8811, 8812, 8814 and 8821](https://github.com/aircrack-ng/rtl8812au)
* 更新的无线 [drivers for rtl8188eus & rtl8188eu & rtl8188etv](https://github.com/aircrack-ng/rtl8188eus)
* 添加最新 [Wireguard driver](https://www.wireguard.com/)
* 启用 Orangepi Win Plus 上的 eMMC
* 启用 Tinkerboard, Nanopi4, Rockpi 4 CLI 图像上的蓝牙
* 改进 ALSA 在 Tinkerboard 上的配置
* 固定在 Nanopi M4/Neo4/T4 和 Rockpi4 上的蓝牙
* OPi3 & Lite2 上的固定无线驱动程序
* Allwinner H5 板上的固定温度读取
* 在 Allwinner 5.1.y 内核上固定 SPI 相关的错误
* 固定 HDMI 输出,并在 imx6 板上将内核折叠为 5.1.y
* 固定的 EMMC 安装, 如果缺少 rootdev= 到 armbianEnv
* 固定的 A10/A20 [SATA write speed](https://twitter.com/armbian/status/1127638533630459904)
* 为所有开发板设置从 Debian Stretch 到 Buster 的默认构建目标
* 将 CPU 时钟修改为 1.5/1.8Ghz 默认在 RK3399 的板上, 以最小化热减速
* 将 motd 控制台欢迎文本改为:"欢迎使用 Debian Stretch 与 Armbian Linux 5.1.6-sunxi"
* 默认将显示管理器更改为淡化, 并完全删除点头
* 将 A64 的 u-boot 改为上游来源
* 将 RK3399 改为 U-boot 2019.04
* 将 URL 添加到构建脚本中, 并将散列输入 /etc/armbian-release 文件
* 向桌面基础添加突触包管理器和机上键盘
* 在 panel/menu 中添加“ 日志”
* 将普通用户添加到额外的组: 磁盘 tty 用户游戏
* 更新所有上游内核
* 更新 Espressobin 上的 ATF 和 rootloader, 支持所有版本

构建脚本：

* 在中国大陆添加用于快速建设的镜像
* 通过 torrent 网络添加对下载编译器和 rootfs 缓存的支持
* 添加新输出图像压缩选项 (xz)
* 启用了 Debian Buster 和 Ubuntu Disco (不支持) 目标
* 很少 Docker 大楼改进, 缓存图像
* 将卷曲替换为 aria2
* Linaro 编译器更新到 2019.02

Armbian 配置：

* 添加 Gimp 安装
* 添加 enable/disable Avahi
* 更新的 OMV 安装器, OMV5 准备
* 启用 Odroid N2 的屏幕分辨率更改器
* 启用 CPU 速度和州长调整

## v5.87 (2019-05-26)

* 新增支持 [Odroid N2](https://www.armbian.com/odroid-n2/),[Nanopi R1](https://www.armbian.com/nanopi-r1/),[Nanopi Duo2](https://www.armbian.com/nanopi-duo-2/)
* 启用夜间图像用于 Orangepi3, One+, Lite2, PineH64, Rock64pro, RockPi4b
* 启用了《马铃薯》的 Nigtly Buster 和 Disco 图像
* 重新编译了所有图像,并在已知可进行更新的地方进行了更新(sunxi,sunxi64,meson64,.)
* 改进了 SATA 在 [A20 chips for up to 300%](https://forum.armbian.com/topic/10352-a20-sata-write-speed-improvement/) 上写入速度
* H5 设备的固定热阻
* 主线 u-boot 移动 2019.04
* 大部分开发内核移到 5.1.y
* 为 espressobinv7 添加单独的 DT , 更新的 boot 加载器
* 启用 eth0 在 Helios4 上的 WOL

构建脚本：

* 添加 Debian Buster 和 Ubuntu 迪斯科 (WIP)
* 在 Docker 下改进的建筑。 源代码没有复制到嵌入器图像, 缓存图像
* Linaro 编译器更新到 2019.02
* 源代码的固定不全清理

Armbian 配置：

* 固定内核变化
* 固定源下载
* 固定 Hass.IO 和电视头端安装
* 添加菜单驱动的 CPU frequency/governor 调整
* 改进双要素认证
* 在 overlay/hardware 配置中添加了 meson64 和 Rockchip
* 改进主机管理

基础设施：

* 主下载服务器已连接到 10GbE 连接。
* 在种子下载中添加了 [web/http seeds](https://forum.armbian.com/topic/4198-seed-our-torrents)。 Torrent 下载 could/should 充分利用了您的下载能力。
* 主要论坛升级([v4.4.3](https://invisioncommunity.com/release-notes/))
* 新增另一张 IPV6 功能 EU 镜像 <https://mirrors.dotsrc.org>

## v5.76 (2019-02-11)

* 删除 Exagear 桌面

## v5.75 (2019-02-10)

* 添加 Realtek 8811, 8812, 8814 和 8821 芯片的更新驱动程序
* 在剩余内核中添加线卫支持(低于 3.10 除外)
* 用最新的上游来源重建图像, 干线 u-boot 被撞到 2018.11

## v5.74 (2019-01-31)

* 在 sunxi 中固定系统相关的 [bug found](https://forum.armbian.com/topic/9289-ssh-not-working-after-upgrade-orange-pi-lite-armbian_ubuntu_xenial/) 遗产 3.4.y 内核

## v5.73 (2019-01-29)

* 大幅加快 armbian-install 操作。感谢 @dedalodaelus。
* 在所有内核高于 3.10.y 时添加支持 @wireguard
* 流行的 DVB 调谐器的固定驱动程序 S960(所有内核)
* Cubietruck, BananpiPRO, Bananapi+ 上的无线司机中固定错误
* 修复使用 4.19.y 内核时 Orangepi PC+、Prime、One 等开发板的 AP 模式。
* 在 mvebu-next/dev 中添加大量 USB-to-USB 桥
* 在 mvebu64-next 中添加 nfables 界面细节
* 为 SUNXI64 增加了 MD 突袭支持
* 升级 Helios4 的错误修正
* 更新 hostapd 到 2.7
* 在 Regegade 上固定 1512MHz OPP
* rockchip64 坠毁固定 DRM
* 主线 u-boot 撞到 2018.11 (更新从 armbian-install 工具手动进行)
* 为 Orangepi RK3399 和 Radxa Rockpi 4B 添加测试图像

## v5.72 (2019-01-16)

* 添加额外的寄存器镜像( 更新 armbian-config)
* 存储器和图像重建中的 [fixed Tinkerboard DTB](https://forum.armbian.com/topic/9312-tinkerboard-ss-bricked-after-570-upgrade/?tab=comments#comment-69964)

## v5.71 (2019-01-16)

* 由于 [this bug](https://github.com/armbian/build/commit/01571c0a4c6c3e7cdb1fec8c99465d8fc00c8c90) 而更新的 Odroid C2, Lepotato 和 Nanopik2-S905 的图像

## v5.70 (2019-01-12)

* sunxi-next 和 sunxi64-next 从 4.14.y 移至 4.19.y(重制所有 AW 图像)。
* 更好的 DVFS 在 H3/H5/A64 上,启用了更高的 cpu 速度。
* 添加对 Tinkerboard/rockchip 的覆盖支持, 并将内核上调至 4.19.y
* 更新 Odroid XU4 到 4.19.y 的下一个内核
* 更新 Odroid C2, Lepotato 和 Nanopik2-S905 到 4.19.y 的下一个内核, 并有覆盖支持
* H5 上的固定电源
* H5/A64 失去实验状态,
* 升级图像和 upstream/bugfix 内核升级,用于 Rock64,Renegade,
* u-boot 更新从自动移动到手动( armbian-config ) , 以尽量减少与启动相关的麻烦
* 增加了两个存储镜:中国和法国(armbian-config - > Personal - > Mirror)
* 从 armbian-config 切换到替代内核。 选择直接版本是可能的, 它只替换内核( 安全)
* Olimex Teres 的第一个正式建筑
* 主线内核构建:Pine64,Pine64so,Olinuxino A64,OrangepiWin
* 为 Rock64,Renegade,Tritium H3 和 H5 添加了更多的下载变体。
* 更新的图像有:Z28PRO,Bananapi PRO,Espressobin,Olimex Micro,Lime,Udoo,Bananapi,M2,Bananapi M2U,

## v5.68 (2018-12-30)

* 更新 Espressobin 图像, 内核更新到 4.19.y

## v5.67 (2018-11-26)

* 更新的 Helios4 图像
* 添加了 Pinebook 和 Pinebook 的实验主线内核图像 1080p

## v5.67 (2018-11-12)

* 更新了 Bananapi R2 的图像,并提供了 eMMC 安装支持。

## v5.66 (2018-11-08)

* 增加了 Medietek MT7623 家族。
* 为 Bananapi R2 添加了没有官方支持的内核 4.19.y 的图像。

## v5.66 (2018-11-07)

* 移除 Odroid C2 官方支持,从构建引擎中放弃其默认的 3.16.y 内核,并与 meson64 家族合并。
* 将 meson64 的 dev 分支切换到 4.19.y。
* 放弃 Udoo Neo 完全程序, 放弃 Udoo Quad 默认和 dev 内核。
* Odroid XU4:降内核 3.10.y,默认分支升级为局外 4.14.y,接下来成为香草 4.19.y

## v5.65 (2018-11-06)

* Cubox-i/Hummigboard：删除内核 3.14.y 并将 4.14.y 移动到默认状态, 下一步变为 4.19.y, dev 4.19.y 并带有主线 u-boot

## v5.64 (2018-10-09)

* 为 Helios4 更新图像和包。
* 为 Nanopi Neo4 添加图像。

## v5.63 (2018-10-08)

* 在 SPI 启动支持下更新 Helios4 的图像。
* 更新 armbian-config. 添加了高级 ZSH shell 安装,并安装了大多数使用的插件和 tmux。

## v5.62 (2018-10-01)

* 更新 armbian-config

## v5.61 (2018-09-26)

* 更新 armbian-config,
* 在 Debian 上固定 Chromium 以工作变通方式构建。 我们正在用最后已知的工作变通方式覆盖套件。 它会在启动时显示一些可以忽略的错误。 工作变通方式会随着 Chromium 上游更新而淡出。

## v5.60 (2018-09-19)

变更概览：

通用变更：

* Ubuntu Xenial 被替换为 Bionic,除非内核已经太老了无法改变,
* Debian Jessie 成为 EOL,其建筑不再维持,同时你仍然会收到内核更新,
* 紧急互换文件创建默认被禁用,因为我们使用压缩内存(ZRAM)作为替代,
* `vm.swappiness` 已经从 0 改为 100(如果你运行在您的开发板上的数据库,你可能想要在 `/etc/sysctl.conf` 中还原这个变化),
* RAM 记录也使用现在的 ZRAM,并自动旋转日志,
* 所有图像都被重建了 除了支持结束的板子
* 显著轻度 - 只浏览器 - 桌面镜像( < 1.5G) ,
* 固定挂在信头安装上,
* 如果不在场, 则安装启动脚本( BSP 软件包)。 此程序将修正升级或内核切换问题 ,
* 安装到 SATA/USB 和从 SD 启动时正确绑定挂载目录,
* 无线司机的更新 8812/11/14AU,8188EU 和 AUFS,
* 当温度不出现或读数无效时, 错误修正 ,
* 同时在 MOTD 显示桥型 IP 地址,
* 存储压缩的软件包列表 - 保存 50-70Mb,
* 扩大自动更新和清理间隔,
* CLI 图像较小的间接费用,
* 改进替代内核切换,
* 停止将 Google 的 DNS 服务器设定为默认的隐私原因。

开发板系列：

* sunxi 和 sunxi64,u-boot 被撞到 2018.05,NEXT 分支被更新到最新的 4.14.y,DEV 附着在 4.18.y+固定的上覆支持上,
* mvebu64,默认的 BSP 内核升级为 4.14.y,NEXT 升级为 4.18.y,
* odroidc1,实验性的 NEXT 内核分支被附着在 4.18.y 上,
* odroidc2 内核在源位上与 meson64 合并,
* meson64 u-boot 被推向 2018.05,默认更新到最新的 4.14.y,NEXT 到 4.18.y,
* rk3288,u-boot 被推向 2018.05,遗留的内核清理和上游麻烦后固定,NEXT 分支更新为最新的 4.14.y,
* rockchip64,rk3399 被拆分为友好 ARM 板的 rk3399,以及 Rock64 和 RockPro,Ayufan 寄存器的 rockchip64. 合并被推迟到未来,
* s5p6818 家庭支持新增 NEXT 分支更新为最新 4.14.y,。
* mvebu,NEXT 分支更新为最新的 4.14.y,DEV 附着在 4.18.y,
* imx6 家族的 X 服务器被随机固定失败,

开发板：

* 添加 WIP 支持 Firefly RK3399, Lime A64, Renegade, Rockpro64, Olimex Teres
* 增加了 Bananapi M3 和 Cubietruck+的实验图像,
* 支持: Tinkerboard S, Rock64, Orangepi Zero Plus, Nanopi Neo Core2, Nanopi M4,
* 增加了 NEO 1.1 调节器叠加,
* 为现代内核添加了 Helios4 设备树 , 并配有 FAN 控制器,
* 启用了 Espressobin 上的 SPI 访问,
* 更新了 Espressobin(18.09.1)上的 SPI 启动固件,并提供了许多从 USB,SATA,eMMC 或 SD 启动的修复和支持,
* 将 Tinkerboard S DC-IN 电压加到 armbianmonitor,
* 固定网络接口初始化,
* Bananapi 板上的固定时钟漂移,
* 启用在 Tinkerboard 上的并行 AP/STA 模式,
* 改进对 NanoPi 火 3(添加 SPU1705,DVFS,热表等的支持),
* 固定网络在高负荷下崩溃 受影响的是: Odroid C1/C2,Le Potato 内核 4.18.y,
* 固定无线、 eMMC 和蓝牙在( 不支持的) Z28 PRO 上, 并更改了启动命令,
* 固定的 eMMC 安装在纳诺 PC T3+ 和 Docker 的依赖性上,在 Fire3,M3,NanoPC T3+,
* 在 Espressobin 主线内核上增加了 eMMC 和 DVFS 支持,
* 移植 TinkerboardUMS 到现代 u-boot,
* 在所有 RK3328 设备上启用了 1392 MHz cpufreq OPP,
* 在所有 RK3399 设备上启用 1992/1512MHz cpufreq OPP,
* 在 OlinuXino A64 内核和 u-boot 中添加了 eMMC,
* 添加了 Sunvel R69 CSC 目标,
* OrangepiWin：固定的 BT,
* 在(不支持)Bananapi M64 上的固定醚网。

构建脚本：

* 将推荐的构建主机改为 Bionic, Xenial 仍然支持除建立 Bionic 图像之外的一切,
* 在您使用 Etcher 为 CLI 完成构建时, 将图像直接刻录到 SD 卡中, 添加支持。
* 添加支持制作 LUKS 加密根图像, 参数: CRYPTROOT_ENABLE=yes, CRYPTROOT_PASSPHRASE=unlockpass,,
* 在 Docker 的固定建筑, 撞到 Bionic 主机,
* 加上了建 Bionic 并块建它 图像用太老的内核,
* 增加了多分支支持(LIB_TAG)。

基础设施：

* 构建机器主 SSD 和内存升级,从裸金属 UbuntuXenial 切换到完全优化 DebianKVM 服务器,自由构建能力对任何 armbian 相关活动都是可应请求进行验证的,
* 下载服务器驱动能力和下载速度升级,IPV6,
* 正在测试存储器和下载服务器的地理负载平衡,
* 改进仓库管理。
* 引入新的内部参数,例如: BUILD_ALL="是" REBUILD_IMAGES="bananapi, udoo, rock64"以指定哪些图像需要重建,
* 主 torrent 服务器清理, 删除已弃用的图像 ,
* 在构建所有内核时创建报告 <https://beta.armbian.com/buildlogs/report.html>。编写后,将包含每个板测试报告(如果存在 <https://github.com/armbian/testings>)的简单内容。

已知缺陷：

* A64 板上的现代内核支持主要被打破。

## v5.59 (2018-08-18)

* 为 Espressobin 重建图像, 内核为 4.18.y, Nanopc T4

## v5.58 (2018-08-13)

* 重建了 Bananapi、Bananapi Pro、Bananapi+、Odroid C2、Odroid XU4 的图像
* 更新了 Odroid C2/XU4 的存储器,将 NEXT 由 4.9.y 改为 4.14.y

## v5.58 (2018-08-13)

* 为 Bananapi、Bananapi Pro、Bananapi+重建图像

## v5.57 (2018-08-11)

* 添加 Bionic 桌面和 Stretch CLI 图像用于 RK3399 供电的 Nanopc T4

## v5.56 (2018-08-10)

* 重建用于 Pinebook 的图像。 添加 Bionic 构建

## v5.55 (2018-08-09)

* 为 Orangepi One+, Orangepi Lite 2 和 Pine H64 重建图像。 启用 USB3, network, THS, DVFS, 频率较高, HDMI 在 4.18.y DEV 分支图像上。

## v5.55 (2018-08-03)

* 添加 Stretch 和 Bionic 主线内核图像用于 Odroid C1 (测试),
* 为 Bananapi M3 (固定醚网) 重建图像

## v5.54 (2018-07-25)

* 更新的图像有: Odroid C2, Nanopi M3, Nanopi Fire 3 和 NanoPC T3+, Espressobin, Cubox-i/HB 和 Le Tandop。
* 添加预览图像时没有为 [Bananapi M3](https://www.armbian.com/bananapi-m3/),Cubietruck+和 [Bananapi M2 Berry](https://www.armbian.com/bananapi-m2u/) 提供终端用户支持。

## v5.53 (2018-07-23)

* Z28PRO 图像更新。 固定无线和蓝牙
* FriendlyARM Nanopi K2 S905 图像更新. 固定醚网问题。
* FriendlyARM Nanopi K1+ 图像更新。 固定 HDMI 关闭和无线

## v5.51 (2018-07-04)

* Helios4 Stretch 和 Bionic 图像更新

## v5.50 (2018-06-28)

* Espressobin 图像重建与寄存器更新,默认为 4.4.138, 下一个为 4.17.3, dev 4.18.RC, 硬件加密支持为 4.17.y, zram 和 zswap
* Odroid C2 错误修正更新

## v5.49 (2018-06-28)

* Amlogic Meson64 family (Odroid C2, Lepotato 和 FriendlyARM K2 S905) 合并为一个内核. 默认图像与内核 4.14.52 相邻, 与 4.17.3 相邻, DEV 与 4.18.RC 相邻, 更新的启动脚本, 执行最新的内核错误修正
* 更新内核、桌面包和稳定寄存器上的 armbian 配置( apt 更新和升级)

## v5.48 (2018-06-26)

* 添加 Odroid C2 的夜间图像, 并配有 4.16.y (NEXT) 和 4.18.y (DEV) , 希望是固定的 ethernet 驱动程序

## v5.47 (2018-06-22)

* Odroid C2 图像重建. Legacy 内核升级为 3.16.57,旁边是 4.14.51,u-boot 到 2018.05
* 添加的 ium H5

## v5.46 (2018-06-20)

* 添加的 Olimex Teres 夜间构建
* 添加 FriendlyARM Nanopi K1 +

## v5.46 (2018-06-06)

* 添加Orange Pi脂 2 和 1+夜造

## v5.45 (2018-05-23)

* 重建 Orangepi Zero+ 图像

## v5.44 (2018-05-10)

* Espressobin 图像被重建并移动到稳定下. Kernel 4.14.40, Stretch, Xenial 和 Bionic. 固定装箱器, ath10 无线卡支持
* 将初始的 Bionic 存储添加到主存储器
* Cubox-i / Humingboard 错误修复更新到 4.16.y 并重建图像
* Odroid C2 图像重建

## v5.41 (2018-02-10)

* Helios4 上固定的 LED 驱动程序
* 在 sunxi/sunxi64 内核上更新错误。 更新到 4.14.18
* Clearfog 和 Helios4 接下来的 MVEBU 的内核更新(4.14.18 和默认的 4.4.115). 上游修正,AUFS 和 Realtek 881yAU 驱动程序更新

## v5.40 (2018-02-05)

* 在 Odroid C2 NEXT 内核 4.14.y 上固定的 EMMC 支持
* Helios4 上更新的 PWM 驱动程序
* 下一个 MVEBU 的内核更新( Clearfog, Helios4)

## v5.38 (2018-01-29)

* 更新所有图像
* 添加带有内核的 H3/H5 测试图像 4.14.y
* 添加 Nanopi M3/T3+/ 火测试图像
* Orangepi Win 上的固定蓝牙
* 使用最近内核更新所有 NEXT 构建的主仓库

## v5.37 (2018-01-23)

* 错误修正释放
* 修复 armbianmonitor -u。
* 设置 cronjob 权限
* 在 A20 板上替换破损的 u-boot 包
* 更新的公用事业:主机,sunxi-工具,armbian-config
* 更新图像: Bananapi, PRO, M2, BeelinkX2, Clearfog, Cubieboard2, Cubietruck, Cubox-i/HB, Espressobin, Helios4。

## v5.36 (2017-12-03)

* [错误修正释放](https://forum.armbian.com/topic/5759-535-bug-questions-collection)

## v5.35 (2017-11-25)

* 主线内核更新为 4.13.y
* 主线 u-boot 更新到 v2017.09
* 添加新的 sunxi 设备树上覆盖、 固定和改进的旧上覆
* 微小的 USB [g_serial](https://www.kernel.org/doc/Documentation/usb/gadget_serial.txt) 控制台默认在基于 Alllwiner 的大多数小板上启用
* Olimex Lime2 和 Micro: 合并 eMMC 和 普通版本
* Odroid C2: 下一步和 Dev 分支迁移到主线 u-boot
* Odroid XU4: 添加 dev 分支, 下一分支迁移到主线 u-boot
* Clearfog：添加带有主线 u-boot 的 dev 分支
* 为 [7" RPi display](https://www.raspberrypi.org/products/raspberry-pi-touch-display/) 添加支持到 Tinkerboard , 并带有遗留内核
* 所有主线内核:添加 Realtek 8811AU/8812AU/8814AU USB 无线驱动程序,带有显示器模式和帧注入
* 所有板:在寄存器中添加内核源包(包名 `linux-source-${BRANCH}-${LINUXFAMILY}`,即 `linux-source-sunxi-next`)。
* 内核头已默认不再安装到新图像
* 在树驱动器和 USB 重定向器中, 默认不再安装到新图像中
* 在新的 Ubuntu Xenial 图像上从紧急互换到 zram
* 新的硬件支持(stable/supported 图像): NanoPi Duo, 橘皮 R1, 松皮书
* 新硬件支持(实验):Le Potato, NanoPi NEO 2, Orange Pi零+, Orange Pi零+ 2 (H5)。
* sunxi 主线 u-boot: 重新启用 USB 键盘支持, 并禁用任何键停止启动序列 - 自动启动现在可以中止 <Ctrl-C>

桌面镜像：

* xterm 被替换为全功能的 xfce 终端,
* 为铬添加内存剖面缓存,
* 添加了 OpenVPN 连接器,
* 快捷键至 armbian-config,支持和捐赠被移动到菜单中,
* 默认图标主题被修改为较轻的(Numix),
* 固定的登录欢迎主题,
* 换了壁纸
* 在 Allwinner 遗留内核上更改 [CMA handling](https://github.com/armbian/build/issues/744)

armbian-config 配置工具：

* 从局面支持软件包分割到一个新的软件包 `armbian-config`
* 管理板硬件配置、热点、蓝牙、SSH 服务器
* freezing/unfreezing 内核升级
* 在稳定与β结构之间切换,
* 在替代内核之间切换,
* installing/uninstalling 内核头,
* 更改时区、 地方、 主机名、
* 运行诊断工具,
* enabling/disabling RDP 服务器,
* 3rd 党的软件安装器:桑巴,OMV,皮洞,传输,。

构建脚本：

* 新增 Debian Stretch。
* 大部分 tweaks 从内置文件移动到开发板支持包中分离文件
* 固件 blobs 移动到单独的仓库
* 由于工具链兼容性问题,在额外软件编译过程中禁用 Distcc

* [已知的问题](https://forum.armbian.com/topic/5759-535-bug-questions-collection/)

* Allwinner A20/sun7i 遗产板 更改后的 CMA 设置禁止播放视频. [You need to add cma=96M to kernel command line](https://github.com/armbian/build/issues/744)

## v5.34 (2017-10-18)

* 错误修复 Odroid XU4/HC1 图像重建 [due to broken USB install on kernel 4.9.x](https://forum.armbian.com/topic/5413-odroid-hc1-sata-install)
* 添加 Le Matto 和 Orange Pi Zero 测试图像( 主内核)
* Tinkerboard,MiQi 和松书图像重建

## v5.33 (2017-09-24)

* Odroid XU4/HC1 图像被重建。

## v5.33 (2017-09-21)

* Tinkerboard 和 MiQi 图像被重建. Rockchip 遗存内核被更新为 4.4.88,主线(NEXT)被更新为 4.13.3。

## v5.32 (2017-06-23)

* 错误修正释放 [due to broken crypto functions on kernel 4.11.x](https://forum.armbian.com/topic/4556-partial-bugfix-update/)

## v5.31 (2017-06-15)

* 某些 A10 / A20 板上的 bugfix 释放 [due to network failure](https://forum.armbian.com/topic/4498-no-boot-after-upgrade-to-530/)

** 支持通知的终止**

从此版本开始，以下开发板不再获得支持和更新：

* Cubieboard (Allwinner A10) - 没有足够的硬件样本来维持支持
* Lamobo R1 (Allwinner A20) - 硬件设计缺陷,机载开关软件支持不足。
* Olimex 莱姆 A10

## v5.30 (2017-06-14)

* 主线内核更新为 4.11
* 主线 u-boot 更新到 v2017.05
* Firefox 被 Chromium( 桌面镜像) 取代
* sunxi 主线配置: 添加设备树覆盖支持( 仅新图像)
* sunxi 主线配置:新增用于编译和激活 DT 重叠的 `armbian-add-overlay` 帮助器(仅新图像)。
* log2ram：关闭时固定保存 `/var/log` 内容
* 新硬件支持(stable/supported 图像):Xunlong Orange Pi Zero Plus 2 (H3),ASUS TinkerBoard,MiQi
* 重新制作的软件包更新了 MOTD 脚本,以加快登录进程
* 添加配置文件 `/etc/default/armbian-motd` 以禁用 MOTD 组件
* 添加基于 `armbian-config` 对话框配置程序( WIP)
* Banana Pi M2:固定的 HDMI 视频输出
* Clearfog：调整后温度读出
* i.MX6 主线:启用支持 HDMI 音频和 PCIe 总线

** 支持通知的终止**

从此版本开始，以下开发板不再获得支持和更新：

* Orange Pi(Allwinner A20) - 无硬件样本,库存外。
* Orange Pi米(Allwinner A20) - 无硬件样本,库存外
* LeMaker 吉他( 动作 S500)
* 萝莎苹果派( S500 动作)

## v5.26, v5.27 (2017-02-24)

* 大多数内核的安全更新( 仅包)
* 主机配置的修改

## v5.25 (2017-02-02)

* armbian-install 扩展功能: 您可以分割目的地并选择文件系统类型: ext2, ext3, ext4 和 BTRFS( BTRFS 需要内核 4.4+)
* 新增的板: Clearfog Base, Lime2 eMMC, Lime A33, NanoPi M1+, OrangePi 零, OrangePi PC2 (仅主线,实验性)。
* Clearfog (s) 的新默认内核, 将内核家族更改为“ mvebu ” 以避免冲突
* 默认情况下已禁用无线电源管理,以提高某些驱动器的性能
* 在主线内核中添加无线驱动程序: OrangePi 0, Neo Air
* 已执行对所有开发板的内置加载支持
* 将所有图像移动到单个 ext4 分区方案
* 更改默认的壁纸、 启动图标、 阴影到桌面上的窗口
* Firefox 网络缓存移到内存
* 在无网络连接器的板上添加了 g_serial 驱动程序,同时在两个内核上工作(Opi Zero,Opi Lite,FA Neo Air)。
* 在桌面架构上添加“ Software Expolique” 应用程序安装器( 目前无法在 arm64 上正常工作)
* 每个开发板补丁选项添加
* 在基于 H3 的板上添加 u-boot 视频驱动器和启动标志
* 在主线 H3 内核中添加简单 fb 视频驱动程序(仅限 HDMI)
* 在 H3 平台上更新了 MALI 驱动程序,在 2GB 板上固定问题
* 将 Lamobo R1 上的 Ethernet 开关驱动程序改为基于 DSA 的 one (主内核)
* 固定软光标(CLI)用于 H3 遗产和 Odroid C2
* 根据用户请求扩展和调整多个内核配置
* 调整 sunxi 启动脚本,支持在 SPI 闪存+USB 存储假想(w/o,SD 卡)中启动。
* 放弃对 Debian Wheezy 和 Ubuntu Trusty 发布的支持
* sunxi 主线内核更新为 4.9.x,部分 dev 内核更新为 4.10。
* 在默认安装中添加 log2ram( Ramlog 替代)
* 更改了第一个运行逻辑, 禁用强制自动重启
* 更改新的用户账户创建逻辑, 禁用用户创建失败时强制重启

## v5.24

* 此版本没有发布, 它被用于夜间或用户创建的图像

## v5.23 (2016-10-23)

* armbian-install 中的固定错误
* Allwinner 平台上的固定 u-boot 更新错误

已知问题：

* Lamobo R1 升级时启动失败

## v5.22 (2016-10-22)

* 固定的 EMMC 安装在 Odroid C2 上
* 固件软件包被拆分为最小( 默认) 和完整版本
* 在所有内核上补齐 [Dirty COW exploit](https://thehackernews.com/2016/10/linux-kernel-exploit.html)
* 添加 Odroid XU4 主线内核图像
* 添加 Olimex A33 主线内核图像
* 为 Cubox、 Udoo 和 Udoo Neo 添加重叠 FS。
* 更多板子上的启动问题
* M2+ 上更新的无线驱动程序 (dhd)
* sun8i 默认内核上的 OV5640 更新驱动程序
* sunxi- 下一个内核版本更新为 4.8.4
* BananaPi M1+ 现在使用上游的 DTB 文件 `sun7i-a20-bananapi-m1-plus.dtb`,现有图像可能需要启动脚本调整。

桌面镜像：

* 已删除预建的 mpv 和 FFmpeg , 仅提供配置文件
* 在基于 A10/A20 的板上固定了视频亮度的问题

构建脚本：

* DEBUG_MODE 更名为 CREATE_PATCHES
* GLshim 被移动到一个私有目录中, 它可以通过更改 `LD_LIBRARY_PATH` 来激活选定应用程序

已知问题：

* eMMC 安装失败( 将在错误修正更新中固定)
* H3 开发内核(4.8.4)更新失败启动
* C2 升级挂在编译标题上( Jessie)

## v5.20 (2016-09-16)

* 添加 FriendlyARM Neo 遗存和主线图像(实验)
* 添加Orange Pi PC+主线内核(实验性)。
* 添加带有遗留内核的 Pine64 / Pine64+ 图像
* 为 NAND/SATA/USB 安装器添加了 UUID 支持
* 添加带主线内核的 Cubox / Hummingboard 的桌面镜像
* 启用了 MIDI 序列器和 snd-rawmidi-seq 的 H3 内核
* 添加了 H3 消费工具, 用于控制 遗留内核上的 开发板消耗水平
* 在 Cubietruck 和 Cubox (s) / Hummigboard (s) 桌面上固定并启用了蓝牙, 两种内核
* 蓝牙遗存内核上的蒙面 p2p0 wifi 直接设备
* Odroid C1/C2 升级失败固定
* 在香蕉 Pi PRO 默认情况下启用无线
* 在 H3 板上添加新屏幕分辨率并带有内核
* DeviceTree 重叠 ConfigFS 接口用于 H3 主线内核
* 将主线 u-boot 更新到 2016.09,应该用 eMMC 修复 H3 板上的启动故障
* 主线 u-boot 中禁用的 USB 键盘支持应该用连接的 USB 设备修复启动故障

桌面镜像：

* WICD 改为 NetworkManager
* ALSA 已替换为 PulseAudio
* sunxi 板:[GLshim](https://github.com/ptitSeb/gl4es) 在马里的支持下被添加到桌面镜像中(奥兰治皮 Plus 和奥兰治皮 Plus 2e 除外)。
* sunxi 板:现在预建的 mpv 支持 OSD 和字幕,通过设置环境变量 `VDPAU_OSD=1` 激活

构建脚本：

* 完成桌面建筑的复工 - 现在从源头构建软件包
* 添加 Lime 2 eMMC 作为建设目标(WIP)
* 增加了 Pine64 / Pine64+ 主线(dev)目标(实验)。
* 添加 FriendlyArm Neo 作为构建目标
* 固定的 MT7601 wifi 司机大楼
* github 下载重做
* 外部工具链重做

新增以下软件包，默认不安装：

* hostapd-realtek：用于支持多个 Realtek Wi-Fi 适配器的 hostapd 替换
* fswebcam-gc2035：替换 fswebcam , 支持 GC2035 相机驱动程序用于基于 H3 的板
* guvcview：替换库存 guvcview,支持 H3-based 橙色 Pi CMOS 相机

已知问题：

* 马里 OpenGL ES 与 2GB RAM (橘皮 Plus 2, 橘皮 Plus 2e)不合作 H3 板板。
* 基于 A10/A20 的板上硬件视频解码生成暗视频
* 一些依赖于 livav 库(即 minidlna) 的应用程序可能无法在 Jessie 图像上工作。

## v5.17 (2016-07-07)

* 为部分开发板发布缺陷修复版本。

## v5.16 (2016-07-05)

* 错误修复释放。 在 5.15 中, 我们意外地过度重写默认网络设置。 如果您使用高级网络设置或固定 ip, 请检查 / etc/network/interfaces。
* 微小变化。

## v5.15 (2016-07-01)

* 为 Xunlong 便宜的 2MP GC2035 相机添加了 [improved camera driver](https://github.com/avafinger/gc2035)
* 改进三款新 H3 设备（BPi M2+、NanoPi M1、Beelink X2）过热时的限频与 DRAM 设置。
* 新增官方支持贝林克 X2,NanoPi,M1,BananaPi M2+。
* 改进控制台输出(序列+显示)
* 最后摆脱了( 破碎的) 开发板自动检测。 我们不再为试图在 1st 启动上显示 detect/fix 的多个设备运送任何图像,而是提供每个开发板的专用图像( Plus and Plus 2 ) 和 NanoPi M1 的变体作为同一设备处理, 因为只有 DRAM/eMMC 的大小不同。
* 尝试用 better/unified 引导处理来改进用户体验( 启动后直接点亮, 通过闪烁来沟通启动状态)
* 改进在 1st 启动上的分区和文件系统调整大小,从而更容易克隆之后的每个安装介质
* 完全支持在所有 H3 设备(`u-boot` 和 `armbian-install.sh` 修正)上安装 eMMC。
* 所有 H3 板(特别是较新的橙色)上改进的 performance/thermal/throttling 行为。
* 防止 HDMI 屏幕手工艺品( 默认干扰 TV 退出)
* 用于老年橙色的增强型 8189ETV 驱动程序
* 增加了对 OPi Lite,PC Plus 和 Plus 2E 的支持,包括新的 8189FTV Wi-Fi(客户端,AP 和监控模式,为随机 MAC 地址添加固定)。
* 增加了内核核心守护补丁( 当热量再次好时, 重度过热状态后将返回杀死的 CPU 核心)
* 橙色 Pi PC 添加的 TV 输出补丁
* 由于内核头脚本编译的改进,驱动程序编译得到进一步的改进。
* 初始支持( I)
* 内核版本增加为 3.4.112
* 将整条内核源树交换到 [newer BSP variant](https://github.com/friendlyarm/h3_lichee),清理源头,将所有 Q100 补丁(固定显示问题和 kswapd bug,新的和更多的性能的 GPU 驱动程序,将 Mali400MP2 时钟增加为 600MHz)。
* 将 RTL2832U 驱动程序添加到内核( DVB- T)
* Odroid XU4 上的固定 Docker
* 添加到 Clearfog 和 Odroid XU4 的覆盖 fs 中
* 许多小修补

## v5.14 (2016-06-14)

* 全部重建的图像, 大部分都是手动测试的
* 添加 Beelink X2 图像
* Cubox / 蜂蜜板内核升级到 3.14.72 和 4.6.2
* 信任被 Xenial 替换

## v5.12 (2016-05-31)

* 更新的 C1 图像
* 为新橙色添加了 wifi 驱动程序( modprobe 8189fs)
* 添加橙色 Pi Lite, PC Plus 和 Plus 2E 图像

## v5.11 (2016-05-24)

* 各种错误修正
* 动作半 S500 板的新工作图像

## v5.10 (2016-05-01)

镜像：

* 全部 3.10+ 内核 [are Docker ready](https://forum.armbian.com/topic/490-docker-on-armbian/)
* 所有 A10/A20/H3 都会在桌面建设中伴随着 HW 加速视频播放
* [H3 板上的固定根开发](https://github.com/armbian/build/issues/282)
* [固定 kswapd 100% bug 在 H3 板上](https://github.com/armbian/build/issues/219)
* 在遗留内核中固定 SPDIF / I2S 音频驱动程序
* 固定的 Udoo Neo 无线
* 固定慢速 SD 卡靴
* 固定的 Allwinner SS 驱动程序
* Cubietruck 上的固定蓝牙, 均为内核
* H3 板上的固定无线驱动程序
* [固定 R1 开关驱动程序](https://github.com/armbian/build/commit/94194dc06529529015bfd04767865bbd04d29d9b)
* Allwinner 板的内核升级为 3.4.112 & 4.5.2
* iMx6 板的内核升级为 3.14.67 & 4.5.2
* 阿尔马达内核(Clearfog)升级为 3.10.101 & 4.5.2
* Udoo 板的内核更新为 3.14.67 & 4.4.8
* 吉他内核( Lemaker) 升级为 3.10.101
* H3/sun8i 遗产的内核来源于新的 Allwinner 更新源(fellowarm)
* [为 Olimex Lime2 添加支持 eMMC](https://github.com/armbian/build/issues/258)
* [在 sun8i/legacy 上增加 MALI 时钟速度](https://github.com/armbian/build/issues/265)
* 添加 [Armbianmonitor](https://forum.armbian.com/topic/881-prepare-v51-v201604/?tab=comments#comment-7095)
* 添加 Odroid C1, C2 (arm64), Nanopi M1, 香蕉 M2+, Pcduino 2 和 Pcduino 3. CLI 和桌面
* 在桌面上添加 wifi 雷达
* 为 H3 板(4.6.RC1)添加了预览主线内核图像
* 在所有 Allwinner 图像上添加内创建
* 添加 Hummigboard 2 并工作 PCI 和 机载无线 遗留内核 3.14.65
* 为 H3 添加 EMMC 安装器
* 增加了对 IFB 的支持和 sun7i-legacy 的净排程
* 添加 ax88179_178a USB 3.0 以太网驱动程序为 sun7i-legacy
* hostapd 作为单独的软件包来(armbian-hostapd)
* 更改了第一个启动程序和强制用户创建
* 动词 / 没有动词靴几乎在所有板上起作用
* 启用了 I2S 在 sun8i
* 从自动构建中移除 Debian Wheezy
* 安装内核头文件自动编译脚本。
* 所有图像都用 7zip 压缩

构建脚本：

* GCC 5 支持主线和胜者遗产
* RAW 图像不默认压缩
* 添加了 arm64 建筑支持
* 新增将 Docker 用作构建宿主机的选项。
* 添加贝林克 X2(基于 H3 的媒体播放器),和罗莎普(S500)作为 WIP 的目标
* 引入每板 CLI_TARGET
* 已拟定的 Xenial 目标
* 在所有内核上建立固定的 USB 重定向器
* 支持 Xenial 作为构建主机的 95%已准备好。
* 已执行自动工具链选择
* 来清理, 配置为子文件夹
* extended_deboostrap 成为默认

已知缺陷：

* Udoo Neo 重唱需要一段时间,1min+
* sun8i 内部的页眉需要一些修复
* H3 板在特定条件下自动检测失败

## v5.06 (2016-03-18)

* 将内核版本增加为 3.4.111
* 安装时自动创建页眉( 租赁 kernel/driver 编译)
* 改进了 SD 卡片分区,以帮助 old/slow 卡片的磨版和垃圾收集。
* 可能使用 QUbuntu Xenial Xerus_ 作为目标
* 改变的开发板行为 铅(绿色的 == 力量,红色的 == 警告)
* 1st 自动重启的速度改进
* 集成 OverlayFS 回移植

## v5.05 (2016-03-08)

* 橙色 Pi 2 的自动检测工作现在已奏效
* 马里的加速工作不仅适用于所有用户,而且适用于所有用户
* 在 1st 启动上和坠机后进行动词靴记录( 您可以使用 `sudo armbianmonitor -b` 切换动词日志)
* 由于背传的固件加载器补丁,支持了更多的 WiFi dogles
* Orange Pi一号(Lite)上所有 3 USB 端口可用([2 of them need soldering](https://forum.armbian.com/topic/755-tutorial-orange-pi-one-adding-usb-analog-audio-out-tv-out-mic-and-ir-receiver/))
* 在所有橙色皮片上都可能使用 I2S(与 [mini tutorial](https://forum.armbian.com/topic/759-tutorial-i2s-on-orange-pi-h3/) 比较,因为需要 tweak 脚本.bin)。
* 默认显示分辨率设定为 720p60, 以修正 1st 启动时可能出现的超扫描问题
* HW 大多数格式的加速视频解码工作
* 从 eMMC 启动 OPi Plus 现在可以了
* Udoo 四面体图像升级为 4.4.4

## v5.04 (2016-03-01)

* HDMI/DVI 工作( 启动设置中的错误)
* 重新启动已固定的发行( fex 设置中的错误)
* 1-Wire 可用( 我们选择保持与 Loboris 图像的兼容性, 因此数据标点默认为 37。 您可以在 [fex file](https://github.com/armbian/build/blob/6d995e31583e5361c758b401ea44634d406ac3da/config/orangepiplus.fex#L1284-L1286) 中更改此选项 )
* 更改显示分辨率,选择 HDMI 和 DVI 之间,现在可以使用包含的 h3disp_ 工具(也应当在 [stand-alone version](https://forum.armbian.com/topic/617-wip-orange-pi-one-support-for-the-upcoming-orange-pi-one/page/6/?tab=comments#comment-5480) 中工作,使用基于 Debian 的 OS 图像从 loboris/Xunlong). 在一个终端中使用 `sudo h3disp` 来获取这个想法。
* 以太网发布固定(内核和 fex 修复的组合)
* Orange Pi加工厂的 USB-to-SATA 桥
* Orange Pi一号的稳定性问题固定(由于基于错误的 fex 设置的压低)
* 2 USB 端口在 PC 固定(错误的内核配置)上的问题
* Mali400MP 加速(EGL/GLES)现在工作
* 暂停到 RAM, 现在按电源按钮恢复工作( 消耗量小于 0.4W, 没有外围)
* 在启动 GUI 之前执行用户账户创建
* USB 和以太网 IRQs 分布优美的横跨 CPU 核心
* 完整的 HDMI 色彩范围 adjustable/accessible 通过 Qh3disp_ 工具
* 已作为稳定的 headless/server 板使用
* 重建 Cubieboard 1 & 2 与 3.4.110 和 4.4.3 组合键
* 固定在 Cubietruck 上的蓝牙 + 与 3.4.110 和 4.4.3 重建
* 所有新图像都没有登录政策:强制用户生成

## v5.03 (2016-02-20)

* 重建 H3 图像

## v5.02 (2016-02-18)

* 重建 H3 图像

## v5.01 (2016-02-17)

* [Allwinner boards](https://forum.armbian.com/topic/691-banana-pro-testers-wanted-sata-drive-not-working-on-some-boards/) 错误修正更新
* 更新 [for H3 based boards](https://github.com/armbian/build/commit/c93d7dfb3538c36739fb8841bd314d75e7d7cbe5)。

## v5.00 (2016-02-12)

* 基于 Allwinner 的板块的主线内核升级为 4.4.1
* Allwinner 内核上的音频驱动器回放和捕获 4.4.1, [UAS](https://linux-sunxi.org/USB/UAS), USB OTG, 电池读数,
* 增加了 Marvel Armada 内核 3.10.96, 4.4.1 和将 mPCI 更改为 SATA 的补丁
* 添加 Cubox / Hummingboard 内核 4.4.1( 仅限串行控制台)
* 第一跑只在有需要时才会自动重启:wheezy 和一些遗留的内核。
* [added motd](https://forum.armbian.com/topic/602-new-motd-for-ubuntudebian/?tab=comments#comment-4223) 到/etc/updated.motd... 重新设计,为 Allwinner 板添加电池信息, 错误修正, 颜色
* 在 Cubox / Hummboard 遗存内核上的固定温度读取
* Allwinner 上固定的 FB 涡轮增压器
* 固定的 NAND 安装在 A10 板上(仅 Legacy 内核)
* 固定 USB 启动,在主线上添加 PWM
* 固定的香蕉 PRO/+主线内核上的机载无线——与正常的香蕉 DT 运行。
* 重新添加 USB 声音
* 添加 [A13 Olimex SOM](https://www.olimex.com/Products/SOM/A13/A13-SOM-512/)
* 遗留的 Allwinner 添加 [LIRC GPIO receive and send driver](https://github.com/armbian/build/issues/135)
* 在 Cubietruck 和 Cubieboard A10 的主线内核中添加了 LED MMC 活动
* 构建脚本:为 Allwinner 板构建带有 F2FS 根文件系统的图像的选项
* 构建脚本:为 Lemaker 吉他( NEXT) , Cubox( DEV) 添加替代内核

## v4.81 (2015-12-28)

* 完成构建脚本重修工作
* Allwinner 板的新开发内核包 linux-image-dev-sunxi(4.4RC6)
* 添加 Lemaker 吉他, 内核 3.10.55
* 增加了 Odroid XU3/4,内核 3.10.94 和干线 4.2.8
* 基于 Allwinner 的板块的主线内核升级为 4.3.3
* Udoo 主线升级为 4.2.8,遗产为 3.14.58
* cubox / humbingboard 升级为 3.14.58,增加了主线内核 4.4。
* 固定 Jessie RTC 错误, 系统默认 Jessie 图像

## v4.70 (2015-11-30)

* 错误修正更新( apt- get update QQ apt- get update )
* 小的更改和修正

## v4.6 (2015-11-24)

* 只更新( apt- get 更新 QQ apt- get 升级)
* 基于 Allwinner 的板块的主线内核升级为 4.2.6
* 基于 Allwinner 的板块的遗留内核升级为 3.4.110
* 添加新开发板: Udoo Neo
* 将 USB 打印机, CAN, CMA, ZSWAP, USB 视频类, CDROM fs, 传感器类, ... 添加到 Allwinner 主线内核
* armbian-install 脚本重写。 现在可以安装到任意分区。
* 固定 nand 为 Allwinner A10 基板安装: Cubieboard 1 / Lime A10。
* 通用升级脚本错误修正/重写。
* 8 频道 HDMI 支持遗产 Allwinner 内核
* 未参加升级已固定
* 固定的 sunxi 工具
* 添加了两个新建脚本的选项: 保留内核配置和 use_ccache
* 将内核版本添加到 motd

## v4.5 (2015-10-14)

* 主线内核升级为 4.2.3,用于基于 Allwinner 的板块。
* 从新来源编译的 Allwinner 的遗留内核( linux- sunxi)
* 乌杜主线升级为 4.2.3
* cubox / 蜂蜜板升级为 3.14.54
* 更改内核命名:A10 = linux-image-sun4i, A20 = linux-image-sun7i。
* 新板:香蕉 M2,橙色+(A31S),Cubieboard 1,Cubieboard,2 双 SD,莱姆 A10
* 修复 Udoo 遗留的无线问题
* Jessie 启动问题通过失效系统解决。 启动脚本中有可能重新启用
* 在 Jessie 中添加了 Ramlog , 因为我们已经没有系统了。
* 更改了 Cubietruck 和 Banana PRO 的无线驱动程序( 现在为 ap6210)
* 将 ZRAM 添加到主线内核
* 固定 dvbsky 模块

以及多项小修复。

## v4.4 (2015-10-01)

镜像：

* 主线内核升级为 4.2.2(Allwinner,Udoo Quad),
* 遗留内核升级为 3.4.109(Allwinner),
* 增加了 I2C 支持和一组多媒体模块(DVB)(主线 Allwinner),
* Udoo 四面体图像,带有固定的内核 3.14.28,
* Cubox 和 Hummingboard 内核升级到 3.14.53,,,,,,,,
* 干线内核的 brcmfmac 驱动程序修正( Bana PRO / Cubietruck)
* 性能微调:选择最近的 Debian 镜像(Debian 图像)
* 添加 Astrometa DVB 固件和 dvb 工具
* 添加 Nikkov SPDIF / I2S 近期补丁( legacy Allwinner)
* 为 rtl8192cu 添加补丁:在 rtl92cu_get_hw_reg(Lamobo R1)中添加缺失的大小写。
* 安装时更大的 NAND 启动分区
* 安装脚本错误修正

脚本：

* 强制获取旧的 rootfs 缓存的更新,
* 图像硬化操纵安全,
* 软件包 NAND/FAT/same 版本 安装 Faling 固定,
* 图像缩小函数重修,
* 更好的包安装安装检查,
* 添加 Debian 密钥,以便在 debootstrap 进程中压制警告,
* 增加了高档进度栏,
* 在使用前添加鞭尾下载( bugfix)。

## v4.3 (2015-09-17)

* 内核 4.2 用于基于 Allwinner 的板
* 用于 Udoo Quad 的内核 4.2
* 如果由于 RTC 没有设置, 某些板上未检测到以太网, 则绕行(?)
* 使用 Armbian 4.2 进行更新( mi) 自动完成。 您只需发布命令: apt- get update QQapt- get 升级。 如果您来自旧系统, 请检查文档
* U-boot on R1 现在更新为最新的稳定版本 (2015.07)
* 固定的 AW SOM 与最新的 u-boot 合作,但需要你自己来构建镜像。
* 在内核中启用了整个 USB 网和 HID 段,用于 Allwinner 板 v4.2
* 固定的升级脚本 — 只有一些小 bug 留下。
* 修复构建它正在 Ubuntu 15.04 下工作的脚本
* 将 Bananapi 无线驱动程序( ap6210) 添加回遗留内核
* Udoo 官方内核(3.14.28)由于麻烦过多而未更新。

## v4.2 (2015-09-01)

镜像：

* 升级了 NAND / SATA 安装器。 可以在一步内安装到 SATA/NAND 启动器。
* 旧的 3.4 和 4.x 之间的容易内核切换
* 自动更新内核( 以禁用 armbian repo / etc/apt/sources.list )
* Allwinner 板共用一个 4.x 内核和两个 3.4。
* 所有开发板都采用相同的修订编号
* 每块开发板一个最小的 Ubuntu 桌面(Wicd, Firefox, Word)
* 用于大多数板块的 u-boot v2015.07
* Aufs 文件系统支持
* 内核 4.1.6 和 3.4.108
* 添加 Orangepi mini, Cubieboard 1 (仅 4.x), Udoo 带有正式内核
* Wheezy、Jessie 和 Trusty 的仓库
* 启用 USB 内核 4.x 音频
* 内核头已修复。 更新内核时不需要重建。
* 也可以从 FAT 分区装入的固定启动脚本
* 由于麻烦, 已删除 Cubox 二进制仓库
* Docker 支持( 内核 4.x)。 已经在这里呆了一段时间 / 忘记提了。
* 点名更改默认登录

构建脚本：

* 更改结构: 文件夹来源中的来源, 输出就是我们生产的东西, 在一个文件夹中。
* 扩展桌面部分
* 可能同时构建所有图像, 创建软件包寄存器
* SD 卡的初始大小为 4Gb,可变转录为配置.sh。
* Avaliable board 列表现在由文件配置创建.sh
* 固定图像缩小问题
* 补丁部分重修
* 现在使用第一个 FAT 启动分区来修正启动脚本
* Uboot TAG 移动到配置.sh 并对某些板不同
* 源分支的新变量。 检查时只删除错误

## v4.1 (2015-08-05)

* 添加桌面镜像
* 具有许多新特性的 U-Boot 2015.07
* 通过寄存器 apt.armbian.com 添加了自动系统更新
* 根密码更改在第一个启动时初始化。
* 3.4.108 内核修正, 4.1.4 Allwinner 安全系统

## v4.0 (2015-07-12)

* 固定稳定性问题,温度显示在 4.x
* 内核升级为 3.4.108 和 4.1.2

## v3.9 (2015-06-11)

* 缺陷修复版本
* 内核 4.0.5 交通控制支持
* SATA / USB 固定在内核上安装 4.x
* 添加 256Mb 紧急互换区域, 自动创建 @first 启动

## v3.8 (2015-05-21)

* Bugfix 发布: Cubietruck 图像在 Cubietruck 上成功启动。 我等待自动重启, 而不是测试的远程登录。
* 核内尔 4.0.4 增加了对 on/off 按钮的支持
* Both：Jessie 已固定, 以太网内置已固定( uboot)。
* armbian.com 介绍

## v3.7 (2015-05-14)

* Kernel 4.0.3 一些新功能
* 内核 3.4.107 添加了 sunxi 显示管理器, 以按需更改 FB Name
* Both：Ubuntu 和 Jessie 安装错误 固定, 删除 busybox- syslogd 并由于 Jessie 和 Ubuntu 存在问题而更改为默认日志, pt-get 升级固定, 文档更新, Uboot 固定为 2015.4 – 不再从 dev 分支开始
* 构建脚本重构 - 图像大小缩小到实际大小, 在 SD 卡上可能有脂肪的启动分区, 多个脚本错误修正

## v3.6 (2015-04-29)

* 内核 3.19.6
* 带有更好的 BT 装载溶液的 3.4.107

## v3.5 (2015-04-18)

* 内核 3.19.4:固定 AP 模式,固定 USB,新增 8192CU 模块。
* Common：apt-get 升级准备完毕但尚未启用, 串行控制台固定, 固定主机在 Jessie 下, 容易内核切换, 最新的补丁主机配置, 用于最佳性能 — 正常和 realtek 适配器, 自动 IO 调度器脚本
* 构建脚本: 全部装入为 DEB

## v3.4 (2015-03-28)

* Kernel 3.19.3: 插头支持, 苹果隐藏, pmp, nfsd, sata 变形修复
* 内核 3.4.106: pmp, a20_tp - soc 临时传感器
* Common：控制台设置已修复, 信头错误修正, nd 安装修正
* 构建脚本 : 只构建内核, 自定义包安装, 硬件加速桌面构建作为选项

## v3.3 (2015-02-28)

* Kernel 3.19.0:许多新的功能和修正。
* Bugfixes：CT 无线工程在所有内核中

## v3.2 (2015-01-24)

* 在两个内核上编译外部模块的可能性
* 内核 3.19.0 RC5
* Bugfixes：安装脚本、 信头、 bahric、 spi

## v3.1 (2015-01-16)

* 内核 3.19.0 RC4
* 添加 Cubieboard 1 图像
* CB2 和 CT 的双启动因 u-boot 变化而放弃。 现在分离图像。
* 新的用户友好型 SATA + USB 安装器,同样在主线上

## v3.0 (2014-12-29)

* 主线图像核心 3.18.1
* 添加的 Ubuntu 信任 (14.04 LTS) 图像
* Bugfixes：自动软件包更新

## v2.9 (2014-12-03)

* 内核 3.4.105 带有新的 MALI 驱动程序和其他修正
* Added：Jessie 图像
* 主构建脚本重写 - 更快的图像构建
* Fixed：失败的 MIN/MAX 设置

## v2.8 (2014-10-17)

* Added：州长、掌上电脑、壁球和手机
* Removed：birdplash, lvm, 版本编号在发行中
* Fixed：自定义脚本, Jessie 升级
* Disabled：BT 固件加载, 启用后使用: 插入 brcm40183-patch
* 添加了 RT 8188C, 8192C 的工作驱动程序

## v2.7 (2014-10-01)

* 内核 3.4.104
* 自动更新 Debian 系统
* VGA 输出现在是默认的, 但如果 HDMI 首个启动时被附加, 则它会永远切换到 HDMI。 在第一次重启后 !
* 固定 NAND 安装脚本. /boot 默认安装。 Kernel 升级现在与 SD 系统相同。
* Cubieboard2 - 已禁用 Cubietruck 专用脚本( BT 固件, LED 已禁用)
* 为"注解本"模式(/etc/network/interfaces.bonding)添加网络连接和配置
* IR 接收器预配置默认驱动程序与 LG 远程(/etc/lirc/lircd.conf),高级驱动程序已存在但已禁用
* 添加了 SPI 和 LVM 功能
* 添加了 Debian 标志启动投影图像
* 添加构建基本件包

## v2.6 (2014-08-22)

* 内核 3.4.103 和 3.17.0-RC1
* 添加的 GPIO 补丁( 仅用于 3.4.103)

## v2.5 (2014-08-02)

* 内核 3.4.101 和 3.16.0-RC4
* 主要构建脚本重写

## v2.4 (2014-07-11)

* 内核 3.4.98
* 默认的根密码( 1234) 初始登录时过期
* 构建脚本重写, 现在为 100% 非交互进程, 作为配置选项的时区
* 错误修正: 已删除 /lib/modules 中存在的链接

## v2.3 (2014-07-02)

* 内核 3.4.96
* cpuinfo 序列号已添加
* 错误修正: 稳定性问题 - 下钟到工厂默认值, 根 SSH 登录在 Jessie 中启用, 指定用于 eth0 修正的核心
* disp_vsync 内核补丁

## v2.2 (2014-06-26)

* 内核 3.4.94
* 添加 Jessie distro 图像
* 更新 hostapd, basharc, 构建脚本
* 错误修正: 禁用升级和最佳镜像搜索 @firstboot, 蓝牙启用器修正
* MD5 散列图像保护

## v2.1 (2014-06-13)

* 内核 3.4.93
* 船上的蓝牙终于起作用了
* 小型性能修复
* Allwinner 安全系统加密加速器

## v2.0 (2014-06-02)

* 内核 3.4.91 具有许多修正
* Cubieboard 2 稳定性问题固定
* eth0 中断使用专用核心
* 全球光圈/etc/bash.bashrc
* Verbose 输出和软件包升级@ first run

## v1.9 (2014-04-27)

* 包含内核头文件。
* 支持集群。
* 改进红外驱动，支持原始数据接收和发送（RAW RX/TX）。
* 支持蓝牙，仅适用于兼容的 USB 设备。
* 修复 VLAN、登录脚本和构建脚本的问题。
* 新增软件包：lirc、bluetooth。

## v1.8 (2014-03-27)

* 内核版本为 3.4.79。
* 加入 ALSA I2S 补丁和基本 ALSA 工具。
* 性能调优：CPU 超频至 1.2 GHz，SD 卡使用 NOOP I/O 调度器，sda 使用 CFQ，并启用日志数据回写。
* 可用内存为 2000 MB。
* 减少启动时的控制台输出。
* 根据芯片 ID 生成 MAC 地址，也可手动设置。
* 无线接入点使用当时最新的 hostapd 2.1 正式版。
* 登录脚本显示当前 CPU 温度、硬盘温度和实际可用内存。
* 首次启动时自动选择速度最快的 Debian 镜像站。
* 新增软件包：alsa-utils、netselect-apt、sysfsutils、hddtemp、bc。

## v1.7 (2014-02-26)

* 调优闪存介质性能，减少写入。临时文件和日志通过 ramlog 放在内存中，关机时同步日志。
* 新增 SATA 安装脚本。
* 为 Cubieboard 和 Cubietruck 提供动态 MOTD。
* 禁用启动时的 Debian 徽标。
* 新增软件包：figlet、toilet、screen、hdparm、libfuse2、ntfs-3g、bash-completion。

## v1.6 (2014-02-09)

* 新增对 Cubieboard 2 的支持。
* 构建脚本分别生成 VGA 和 HDMI 镜像。
* NAND 安装脚本新增 Cubieboard 2 支持。

## v1.52 (2014-02-07)

* 调整内核并启用更多模块。
* 根文件系统可以移到 USB 存储设备。
* 修复 NAND 安装脚本。

## v1.5 (2014-01-22)

* 支持 Wi-Fi 热点和接入点，使用 hostapd 2.1。
* 修复 MAC 地址生成脚本与 SSH 密钥生成问题，移除重复软件包等。
* 图形桌面环境已可升级。

## v1.4 (2014-01-12)

* 使用 Patwood 的 3.4.75+ 内核，其中包含多项功能。
* 使用 interactive 调频策略，将 CPU 调频范围优化为 480–1010 MHz。
* 包含 NAND 安装脚本。
* 为 Cubietruck 提供 MOTD。
* 新增 USB 重定向工具，通过 TCP/IP 共享 USB 设备。

## v1.3 (2014-01-03)

* CPU 调频范围为 30–1000 MHz。
* 新增 GPIO 补丁。

## v1.23 (2014-01-01)

* 新增 HDMI 版本。
* 新增 sunxi-tools。
* 将 build.sh 移到 GitHub 仓库。
* 禁止 LED 闪烁。

## v1.2 (2013-12-26)

* 更改内核和硬件配置仓库。
* 内核版本为 3.4.61+。
* Wi-Fi 已可用。
* 更新手动操作指南。

## v1.0 (2013-12-24)

* 可用内存总量为 2 GB，默认不为 GPU 分配内存。
* 千兆以太网已完全可用。
* 启用 SATA 驱动程序。
* 根文件系统可自动调整大小。
* 首次启动时修正 MAC 地址。
* 内核版本为 3.4.75。
* root 密码为 1234。
* 已知缺陷：Wi-Fi 和蓝牙无法使用。
