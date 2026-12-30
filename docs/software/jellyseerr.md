---
title: "Jellyseerr"
seo_title: "在 Armbian 上安装 Jellyseerr"
description: "在 Armbian 上安装和运行 Jellyseerr。管理 Jellyfin 或 Emby 媒体库请求。适用于 ARM64 和 x86 单板计算机。"
image: /images/JEL001.png
category: "Downloaders"
comments: true
---
# Jellyseerr


<!--- section image START from tools/include/images/JEL001.png --->
![Jellyseerr](/images/JEL001.png){ .app-logo }
<!--- section image STOP from tools/include/images/JEL001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://docs.jellyseerr.dev/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:5055`


<!--- header START from tools/include/markdown/JEL001-header.md --->
Jellyseerr 是一款用于管理媒体库内容请求的自由开源应用。它由 Overseerr 分叉而来，并加入了对 Jellyfin 和 Emby 媒体服务器的支持。

<!--- header STOP from tools/include/markdown/JEL001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Downloaders → Jellyseerr**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://docs.jellyseerr.dev/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd JEL001
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_jellyseerr install` |
| 移除 Jellyseerr | `armbian-config --api module_jellyseerr remove` |
| 彻底清除 Jellyseerr及数据目录 | `armbian-config --api module_jellyseerr purge` |
| 查看状态 | `armbian-config --api module_jellyseerr status` |
| 查看帮助 | `armbian-config --api module_jellyseerr help` |

---

_本应用归入 Armbian [下载工具](/software/downloaders/) 分类。_
