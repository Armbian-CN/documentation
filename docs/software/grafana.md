---
title: "Grafana"
seo_title: "在 Armbian 上安装 Grafana"
description: "在 Armbian 上安装和运行 Grafana。分析数据并制作交互式仪表板。适用于 ARM64 和 x86 单板计算机。"
image: /images/GRA001.png
category: "Monitoring"
comments: true
---
# Grafana


<!--- section image START from tools/include/images/GRA001.png --->
![Grafana](/images/GRA001.png){ .app-logo }
<!--- section image STOP from tools/include/images/GRA001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://grafana.com/docs/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:3022`


<!--- header START from tools/include/markdown/GRA001-header.md --->
Grafana 是跨平台的开源网页分析和交互式可视化应用。连接受支持的数据源后，可以在网页上生成图表和告警。
<!--- header STOP from tools/include/markdown/GRA001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Monitoring → Grafana**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://grafana.com/docs/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd GRA001
~~~


<!--- footer START from tools/include/markdown/GRA001-footer.md --->
=== "目录"

    - 安装目录 `/armbian/grafana`

=== "查看日志"

    ```sh
    docker logs -f grafana
    ```

<!--- footer STOP from tools/include/markdown/GRA001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_grafana install` |
| 移除 Grafana | `armbian-config --api module_grafana remove` |
| 彻底清除 Grafana及数据目录 | `armbian-config --api module_grafana purge` |
| 查看状态 | `armbian-config --api module_grafana status` |
| 查看帮助 | `armbian-config --api module_grafana help` |

---

_本应用归入 Armbian [实时监控、指标采集与在线状态](/software/monitoring/) 分类。_
