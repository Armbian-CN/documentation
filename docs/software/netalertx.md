---
title: "NetAlertX"
seo_title: "在 Armbian 上安装 NetAlertX"
description: "在 Armbian 上安装和运行 NetAlertX。监控局域网设备并提示未知设备接入。适用于 ARM64 和 x86 单板计算机。"
image: /images/NAX001.png
category: "Monitoring"
comments: true
---
# NetAlertX


<!--- section image START from tools/include/images/NAX001.png --->
![NetAlertX](/images/NAX001.png){ .app-logo }
<!--- section image STOP from tools/include/images/NAX001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://netalertx.com) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:20211`


<!--- header START from tools/include/markdown/NAX001-header.md --->
NetAlertX 是开源网络监控和入侵检测工具，可查看 Wi-Fi 或局域网内已连接的设备。发现新设备或未知设备时会发出告警，帮助监控未经授权的接入并维护网络安全。

**主要功能**

- **定时网络扫描**。定期检查网络中的新设备、设备重连或断开，以及 IP 地址变化。

- **多种通知渠道**。集成电子邮件、Telegram、Pushover、NTFY 等 80 多种通知服务，及时报告网络变化。

- **网络可视化**。通过易用界面查看整个网络，便于维护安全和管理设备。

- **多网络监控**。支持同步多个网络实例，可跨网络查看不同厂商的设备。

- **Home Assistant 集成**。可借助 Home Assistant 配置自动化流程并接入智能家居。

- **可自定义插件**。可以开发插件，使用自动生成的界面和内置通知系统来满足特定监控需求。

NetAlertX 持续维护，支持 Docker 和裸机等安装方式。个人和小型企业可用它监控网络状态，及早发现问题。

更多信息与安装指南见 [NetAlertX 官方文档](https://jokob-sk.github.io/NetAlertX/)。

<!--- header STOP from tools/include/markdown/NAX001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Monitoring → NetAlertX**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://netalertx.com)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd NAX001
~~~


<!--- footer START from tools/include/markdown/NAX001-footer.md --->
=== "目录"

    - 配置目录 `/armbian/netalertx/config`

=== "查看日志"

    ```sh
    docker logs -f netalertx
    ```

<!--- footer STOP from tools/include/markdown/NAX001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_netalertx install` |
| 移除 NetAlertX 网络扫描工具 | `armbian-config --api module_netalertx remove` |
| 彻底清除 NetAlertX 网络扫描工具及数据目录 | `armbian-config --api module_netalertx purge` |
| 查看状态 | `armbian-config --api module_netalertx status` |
| 查看帮助 | `armbian-config --api module_netalertx help` |

---

_本应用归入 Armbian [实时监控、指标采集与在线状态](/software/monitoring/) 分类。_
