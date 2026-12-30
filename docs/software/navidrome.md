---
title: "Navidrome"
seo_title: "在 Armbian 上安装 Navidrome"
description: "在 Armbian 上安装和运行 Navidrome。提供兼容 Subsonic 和 Airsonic API 的自托管音乐服务。适用于 ARM64 和 x86 单板计算机。"
image: /images/NAV001.png
category: "Media"
comments: true
---
# Navidrome


<!--- section image START from tools/include/images/NAV001.png --->
![Navidrome](/images/NAV001.png){ .app-logo }
<!--- section image STOP from tools/include/images/NAV001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://github.com/pynavidrome/navidrome/wiki) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:4533`


<!--- header START from tools/include/markdown/NAV001-header.md --->
Navidrome 是轻量的自托管音乐服务器和串流工具，兼容 Subsonic 与 Airsonic API，可替代这两套系统。通过兼容 Subsonic 的移动端或桌面端客户端，可以从不同地点播放个人音乐库。它支持多用户访问、实时更新和专辑封面，注重性能与易用性，适合整理和访问大型音乐库。

<!--- header STOP from tools/include/markdown/NAV001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Media → Navidrome**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://github.com/pynavidrome/navidrome/wiki)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd NAV001
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_navidrome install` |
| 移除 Navidrome | `armbian-config --api module_navidrome remove` |
| 彻底清除 Navidrome及数据目录 | `armbian-config --api module_navidrome purge` |
| 查看状态 | `armbian-config --api module_navidrome status` |
| 查看帮助 | `armbian-config --api module_navidrome help` |

---

_本应用归入 Armbian [媒体服务器、整理与编辑工具](/software/media/) 分类。_
