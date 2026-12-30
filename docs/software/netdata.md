---
title: "Netdata"
seo_title: "在 Armbian 上安装 Netdata"
description: "在 Armbian 上安装和运行 Netdata。采集并显示实时系统指标。适用于 ARM64 和 x86 单板计算机。"
image: /images/NTD001.png
category: "Monitoring"
comments: true
---
# Netdata


<!--- section image START from tools/include/images/NTD001.png --->
![Netdata](/images/NTD001.png){ .app-logo }
<!--- section image STOP from tools/include/images/NTD001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://learn.netdata.cloud/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:19999`


<!--- header START from tools/include/markdown/NTD001-header.md --->
Netdata 是部分开源的监控工具，可采集 CPU 使用率、磁盘活动、带宽使用量和网站访问量等实时指标，并用易读的动态图表显示。

<!--- header STOP from tools/include/markdown/NTD001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Monitoring → Netdata**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://learn.netdata.cloud/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd NTD001
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_netdata install` |
| 移除 Netdata | `armbian-config --api module_netdata remove` |
| 彻底清除 Netdata及数据目录 | `armbian-config --api module_netdata purge` |
| 查看状态 | `armbian-config --api module_netdata status` |
| 查看帮助 | `armbian-config --api module_netdata help` |

---

_本应用归入 Armbian [实时监控、指标采集与在线状态](/software/monitoring/) 分类。_
