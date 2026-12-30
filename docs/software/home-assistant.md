---
title: "Home Assistant"
seo_title: "在 Armbian 上安装 Home Assistant"
description: "在 Armbian 上安装和运行 Home Assistant。通过 Home Assistant 连接并自动控制智能家居设备。适用于 ARM64 和 x86 单板计算机。"
image: /images/HAS001.png
category: "HomeAutomation"
comments: true
---
# Home Assistant


<!--- section image START from tools/include/images/HAS001.png --->
![Home Assistant](/images/HAS001.png){ .app-logo }
<!--- section image STOP from tools/include/images/HAS001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://github.com/home-assistant/supervised-installer) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8123`


<!--- header START from tools/include/markdown/HAS001-header.md --->
Home Assistant 是一个开源智能家居平台，可连接电视、风扇、摄像头、温控器、灯具和传感器等设备。通过统一、易用的网页界面，可以配置复杂的自动化流程。

适合在配备 4 核处理器和至少 512Mb 内存的单板计算机上运行。Armbian 安装已针对 SD 卡或 eMMC 介质优化，建议使用 SSD。

!!! danger "支持有限"

    在 Armbian 上使用 Supervised 安装方式[不在 Home Assistant 项目官方支持范围内](https://www.home-assistant.io/installation/alternative#install-home-assistant-supervised)。Armbian 团队的支持范围也不包括在未获官方支持的硬件上安装。

    对于可在官方 Home Assistant Operating System（HAOS）复现的应用层问题，欢迎向 [Home Assistant 社区](https://community.home-assistant.io/)反馈。单板计算机硬件相关问题可在 [Armbian 社区论坛](https://forum.armbian.com)讨论，Armbian 团队无法保证提供官方支持。

    Home Assistant 团队已[弃用 Supervised 安装方式](https://community.home-assistant.io/t/feedback-requested-deprecating-core-supervised-i386-armhf-armv7/880968/312)。只要自动安装测试持续通过，维护工作量仍可控，Armbian 团队将继续提供并维护这种方式。

<!--- header STOP from tools/include/markdown/HAS001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Home Automation → Home Assistant**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://github.com/home-assistant/supervised-installer)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd HAS001
~~~


<!--- footer START from tools/include/markdown/HAS001-footer.md --->
=== "访问网页界面"

    - 首次登录网页界面时设置用户名和密码。

=== "目录"

    Armbian 上的 Home Assistant 采用 Supervised 方式在 Docker 容器中运行。按上游说明，它提供与原版 HAOS 相同的功能。

    - 配置目录 `/armbian/haos`

=== "Armbian 的优势"

    |功能|HAOS|Armbian 搭配 HA|
    |:--|:--:|:--:|
    |自动化|:heavy_check_mark:|:heavy_check_mark:|:heavy_check_mark:|
    |仪表板|:heavy_check_mark:|:heavy_check_mark:|:heavy_check_mark:|
    |集成|:heavy_check_mark:|:heavy_check_mark:|:heavy_check_mark:|
    |附加组件|:heavy_check_mark:|:heavy_check_mark:|:heavy_check_mark:|
    |一键更新|:heavy_check_mark:|:heavy_check_mark:|:heavy_check_mark:|
    |备份|:heavy_check_mark:|:heavy_check_mark:|:heavy_check_mark:|
    |作为通用服务器|:x:|:white_check_mark:|
    |在少见的硬件上运行|:x:|:white_check_mark:|

<!--- footer STOP from tools/include/markdown/HAS001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_haos install` |
| 移除 Home Assistant | `armbian-config --api module_haos remove` |
| 彻底清除 Home Assistant及数据目录 | `armbian-config --api module_haos purge` |
| 查看状态 | `armbian-config --api module_haos status` |
| 查看帮助 | `armbian-config --api module_haos help` |

---

_本应用归入 Armbian [智能家居](/software/home-automation/) 分类。_
