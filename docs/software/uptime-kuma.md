---
title: "Uptime Kuma"
seo_title: "在 Armbian 上安装 Uptime Kuma"
description: "在 Armbian 上安装和运行 Uptime Kuma。自托管服务可用性监控和通知。适用于 ARM64 和 x86 单板计算机。"
image: /images/UPK001.png
category: "Monitoring"
comments: true
---
# Uptime Kuma


<!--- section image START from tools/include/images/UPK001.png --->
![Uptime Kuma](/images/UPK001.png){ .app-logo }
<!--- section image STOP from tools/include/images/UPK001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://github.com/louislam/uptime-kuma/wiki) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:3001`


<!--- header START from tools/include/markdown/UPK001-header.md --->
[Uptime Kuma](https://github.com/louislam/uptime-kuma) 是一款类似 Uptime Robot 的自托管监控工具。
它提供易用的网页仪表板，支持监控 HTTP(S)、TCP、Ping 等多种服务。

服务中断时，可通过 Telegram、Discord、Slack、电子邮件和许多其他集成渠道即时接收通知。

<!--- header STOP from tools/include/markdown/UPK001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Monitoring → Uptime Kuma**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://github.com/louislam/uptime-kuma/wiki)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd UPK001
~~~


<!--- footer START from tools/include/markdown/UPK001-footer.md --->
=== "访问网页界面"

    - 首次登录网页界面时设置用户名和密码。

=== "功能"

    - 支持监控 HTTP(S)、TCP、HTTP(S) 关键词、HTTP(S) JSON 查询、Ping、DNS 记录、推送、Steam 游戏服务器和 Docker 容器。
    - 界面易用、响应迅速。
    - 支持 Telegram、Discord、Gotify、Slack、Pushover、电子邮件（SMTP）等 90 多种通知服务。
    - 支持 20 秒检查间隔。
    - 支持多种语言。
    - 支持多个状态页。
    - 可将状态页映射到指定域名。
    - 提供 Ping 图表。
    - 显示证书信息。
    - 支持代理。
    - 支持双因素认证（2FA）。

<!--- footer STOP from tools/include/markdown/UPK001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_uptimekuma install` |
| 移除 Uptime Kuma | `armbian-config --api module_uptimekuma remove` |
| 彻底清除 Uptime Kuma及数据目录 | `armbian-config --api module_uptimekuma purge` |
| 查看状态 | `armbian-config --api module_uptimekuma status` |
| 查看帮助 | `armbian-config --api module_uptimekuma help` |

---

_本应用归入 Armbian [实时监控、指标采集与在线状态](/software/monitoring/) 分类。_
