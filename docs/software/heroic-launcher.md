---
title: "Heroic Launcher"
seo_title: "在 Armbian 上安装 Heroic Launcher"
description: "在 Armbian 上安装和运行 Heroic Launcher。安装适用于 GOG、Epic 和 Amazon Games 的游戏启动器。适用于 ARM64 和 x86 单板计算机。"
image: /images/HERO01.png
category: "Gaming"
comments: true
---
# Heroic Launcher


<!--- section image START from tools/include/images/HERO01.png --->
![Heroic Launcher](/images/HERO01.png){ .app-logo }
<!--- section image STOP from tools/include/images/HERO01.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · :material-book-open-variant:{ title="文档" } [文档](https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher)


<!--- header START from tools/include/markdown/HERO01-header.md --->
Heroic Games Launcher 支持 GOG、Epic 和 Amazon Games。通过一个菜单项即可安装适合本机的最新版本：x86_64 使用 amd64 `.deb`，arm64 使用 arm64 `.deb`。

软件包名为 `heroic`。移除 Heroic 后，游戏和账户数据仍保存在主目录中。

<!--- header STOP from tools/include/markdown/HERO01-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Gaming → Heroic Launcher**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd HERO01
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_heroic install` |
| 更新 Heroic Launcher | `armbian-config --api module_heroic update` |
| 移除 Heroic Launcher | `armbian-config --api module_heroic remove` |
| 查看状态 | `armbian-config --api module_heroic status` |
| 查看帮助 | `armbian-config --api module_heroic help` |

---

_本应用归入 Armbian [游戏](/software/gaming/) 分类。_
