---
title: "iperf3"
seo_title: "在 Armbian 上安装 iperf3"
description: "在 Armbian 上安装和运行 iperf3。使用 iperf3 测量网络带宽。适用于 ARM64 和 x86 单板计算机。"
image: /images/IPR001.png
category: "Netconfig"
comments: true
---
# iperf3


iperf3 用于测量网络带宽。


<!--- section image START from tools/include/images/IPR001.png --->
![iperf3](/images/IPR001.png){ .app-logo }
<!--- section image STOP from tools/include/images/IPR001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · :material-book-open-variant:{ title="文档" } [上游文档链接（指向 NetBox）](https://netbox.readthedocs.io/en/stable/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8222`


安装入口为 **[armbian-config](/config/) → Software → Netconfig → iperf3**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本工具。[上游所列文档](https://netbox.readthedocs.io/en/stable/)指向 NetBox。

~~~ custombash title="通过命令行安装"
armbian-config --cmd IPR001
~~~


!!! warning "上游文档与本工具不匹配"

    上游列出的网页地址、文档链接和下方的 `module_netbox` 命令都属于 NetBox。请勿将它们用于管理 iperf3。上方 `IPR001` 命令保留上游原文。

**上游命令表（列出的是 NetBox 命令）**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_netbox install` |
| 移除 | `armbian-config --api module_netbox remove` |
| 彻底清除 | `armbian-config --api module_netbox purge` |
| 查看状态 | `armbian-config --api module_netbox status` |
| 查看帮助 | `armbian-config --api module_netbox help` |

---

_本应用归入 Armbian [测量网络负载和带宽的命令行工具](/software/netconfig/) 分类。_
