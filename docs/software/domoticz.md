---
title: "Domoticz"
seo_title: "在 Armbian 上安装 Domoticz"
description: "在 Armbian 上安装和运行 Domoticz。监控和控制智能家居设备。适用于 ARM64 和 x86 单板计算机。"
image: /images/DOM001.png
category: "HomeAutomation"
comments: true
---
# Domoticz


<!--- section image START from tools/include/images/DOM001.png --->
![Domoticz](/images/DOM001.png){ .app-logo }
<!--- section image STOP from tools/include/images/DOM001.png --->


<span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://wiki.domoticz.com) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8780`


<!--- header START from tools/include/markdown/DOM001-header.md --->
Domoticz 是一款开源家居自动化平台，可控制和监控灯具、传感器、温控器、摄像头等智能家居设备。通过网页界面或移动应用，可以设置自动化规则与计划，使操作更方便并提高能效。它可按需定制，可在 Armbian 支持的多种硬件平台上运行。

=== "访问网页界面"

    - 用户名为 admin，密码为 domoticz。

=== "目录"

    - 配置目录 `/armbian/domoticz`

=== "进阶设置"

    - 默认启用将主要 USB 设备（`/dev/ttyUSB0`）直通给 Docker 容器。
    - 更复杂的设置见综合指南 <https://wiki.domoticz.com/Main_Page>。

<!--- header STOP from tools/include/markdown/DOM001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Home Automation → Domoticz**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://wiki.domoticz.com)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd DOM001
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_domoticz install` |
| 移除 Domoticz | `armbian-config --api module_domoticz remove` |
| 彻底清除 Domoticz及数据目录 | `armbian-config --api module_domoticz purge` |
| 查看状态 | `armbian-config --api module_domoticz status` |
| 查看帮助 | `armbian-config --api module_domoticz help` |

---

_本应用归入 Armbian [智能家居](/software/home-automation/) 分类。_
