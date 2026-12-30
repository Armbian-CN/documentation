---
title: "CDN router"
seo_title: "在 Armbian 上安装 CDN router"
description: "在 Armbian 上安装和运行 CDN router。按地理位置、站点状态和文件可用性选择下载镜像站。适用于 ARM64 和 x86 单板计算机。"
image: /images/ART001.png
category: "Armbian"
comments: true
---
# CDN router


<!--- section image START from tools/include/images/ART001.png --->
![CDN router](/images/ART001.png){ .app-logo }
<!--- section image STOP from tools/include/images/ART001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span> · :material-book-open-variant:{ title="文档" } [文档](https://forum.armbian.com/)


<!--- header START from tools/include/markdown/ART001-header.md --->
Armbian Router 是一个自动选择镜像站的下载重定向服务。它根据地理位置、服务器状态及文件可用性为每个下载请求选择合适的镜像站，从而加快下载、均衡负载并提高可用性。它是 Armbian 镜像站网络的核心服务，能够在全球范围内为用户分配流量。

<!--- header STOP from tools/include/markdown/ART001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Armbian → CDN router**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://forum.armbian.com/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd ART001
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_armbianrouter install` |
| 移除 CDN 路由服务 | `armbian-config --api module_armbianrouter remove` |

---

_本应用归入 Armbian [Armbian 基础设施服务](/software/armbian/) 分类。_
