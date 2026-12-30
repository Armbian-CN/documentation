---
title: "Rsyncd server"
seo_title: "在 Armbian 上安装 Rsyncd server"
description: "在 Armbian 上安装和运行 Rsyncd server。部署 Armbian 的 rsyncd 文件同步服务。适用于 ARM64 和 x86 单板计算机。"
image: /images/RSD001.png
category: "Armbian"
comments: true
---
# Rsyncd server


<!--- section image START from tools/include/images/RSD001.png --->
![Rsyncd server](/images/RSD001.png){ .app-logo }
<!--- section image STOP from tools/include/images/RSD001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span> · :material-book-open-variant:{ title="文档" } [文档](https://forum.armbian.com/)


安装入口为 **[armbian-config](/config/) → Software → Armbian → Rsyncd server**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://forum.armbian.com/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd RSD001
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_armbian_rsyncd install` |
| 移除 Armbian rsyncd 服务 | `armbian-config --api module_armbian_rsyncd remove` |

---

_本应用归入 Armbian [Armbian 基础设施服务](/software/armbian/) 分类。_
