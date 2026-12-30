---
title: "iptraf-ng"
seo_title: "在 Armbian 上安装 iptraf-ng"
description: "在 Armbian 上安装和运行 iptraf-ng。在终端监控局域网 IP 流量。适用于 ARM64 和 x86 单板计算机。"
image: /images/IPT001.png
category: "Netconfig"
comments: true
---
# iptraf-ng


iptraf-ng 用于监控局域网 IP 流量。


<!--- section image START from tools/include/images/IPT001.png --->
![iptraf-ng](/images/IPT001.png){ .app-logo }
<!--- section image STOP from tools/include/images/IPT001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · :material-book-open-variant:{ title="文档" } [文档](https://netbox.readthedocs.io/en/stable/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8222`


安装入口为 **[armbian-config](/config/) → Software → Netconfig → iptraf-ng**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://netbox.readthedocs.io/en/stable/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd IPT001
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_netbox install` |
| 移除 | `armbian-config --api module_netbox remove` |
| 彻底清除 | `armbian-config --api module_netbox purge` |
| 查看状态 | `armbian-config --api module_netbox status` |
| 查看帮助 | `armbian-config --api module_netbox help` |

---

_本应用归入 Armbian [测量网络负载和带宽的命令行工具](/software/netconfig/) 分类。_
