---
title: "Prometheus"
seo_title: "在 Armbian 上安装 Prometheus"
description: "在 Armbian 上安装和运行 Prometheus。采集和查询时间序列指标，并按条件告警。适用于 ARM64 和 x86 单板计算机。"
image: /images/PRO001.png
category: "Monitoring"
comments: true
---
# Prometheus


<!--- section image START from tools/include/images/PRO001.png --->
![Prometheus](/images/PRO001.png){ .app-logo }
<!--- section image STOP from tools/include/images/PRO001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://prometheus.io/docs/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:9191`


<!--- header START from tools/include/markdown/PRO001-header.md --->
Prometheus 是注重可靠性和可扩展性的开源监控与告警工具包。它收集和存储时间序列数据，支持灵活查询，并按设定条件实时告警。Prometheus 常用于云和容器环境，可与 Kubernetes 等基础设施集成。

<!--- header STOP from tools/include/markdown/PRO001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Monitoring → Prometheus**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://prometheus.io/docs/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd PRO001
~~~


<!--- footer START from tools/include/markdown/PRO001-footer.md --->
=== "目录"

    - 配置目录 `/armbian/prometheus`

=== "查看日志"

    ```sh
    docker logs -f prometheus
    ```

<!--- footer STOP from tools/include/markdown/PRO001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_prometheus install` |
| 移除 Prometheus | `armbian-config --api module_prometheus remove` |
| 彻底清除 Prometheus及数据目录 | `armbian-config --api module_prometheus purge` |
| 查看状态 | `armbian-config --api module_prometheus status` |
| 查看帮助 | `armbian-config --api module_prometheus help` |

---

_本应用归入 Armbian [实时监控、指标采集与在线状态](/software/monitoring/) 分类。_
