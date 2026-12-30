---
title: "SolidPing"
seo_title: "在 Armbian 上安装 SolidPing"
description: "在 Armbian 上安装和运行 SolidPing。自托管可用性与合成监控。适用于 ARM64 和 x86 单板计算机。"
image: /images/SPG001.png
category: "Monitoring"
comments: true
---
# SolidPing


<!--- section image START from tools/include/images/SPG001.png --->
![SolidPing](/images/SPG001.png){ .app-logo }
<!--- section image STOP from tools/include/images/SPG001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://docs.solidping.io) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:4000`


<!--- header START from tools/include/markdown/SPG001-header.md --->
[SolidPing](https://github.com/fclairamb/solidping) 是用 Go 编写的自托管可用性和合成监控工具，默认使用 SQLite 存储数据。
它可检查 HTTP、DNS、TCP、ICMP、TLS 证书、数据库、消息队列和 cron 任务心跳等，并提供状态页、事件记录和告警。

<!--- header STOP from tools/include/markdown/SPG001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Monitoring → SolidPing**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://docs.solidping.io)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd SPG001
~~~


<!--- footer START from tools/include/markdown/SPG001-footer.md --->
=== "访问网页界面"

    通过 **4000** 端口访问网页界面。

    - 地址 `http://<your.IP>:4000`
    - 电子邮件地址 `admin@solidping.io`
    - 密码 `solidpass`，首次登录时会提示修改。

=== "目录"

    - 数据目录 `/armbian/solidping/`

=== "查看日志"

    ```sh
    docker logs -f solidping
    ```

<!--- footer STOP from tools/include/markdown/SPG001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_solidping install` |
| 移除 SolidPing | `armbian-config --api module_solidping remove` |
| 彻底清除 SolidPing及数据目录 | `armbian-config --api module_solidping purge` |
| 查看状态 | `armbian-config --api module_solidping status` |
| 查看帮助 | `armbian-config --api module_solidping help` |

---

_本应用归入 Armbian [实时监控、指标采集与在线状态](/software/monitoring/) 分类。_
