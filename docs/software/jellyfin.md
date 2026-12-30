---
title: "Jellyfin"
seo_title: "在 Armbian 上安装 Jellyfin"
description: "在 Armbian 上安装和运行 Jellyfin。管理并串流个人媒体。适用于 ARM64 和 x86 单板计算机。"
image: /images/JMS001.png
category: "Media"
comments: true
---
# Jellyfin


<!--- section image START from tools/include/images/JMS001.png --->
![Jellyfin](/images/JMS001.png){ .app-logo }
<!--- section image STOP from tools/include/images/JMS001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://jellyfin.org/docs/general/quick-start/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8096`


<!--- header START from tools/include/markdown/JMS001-header.md --->
Jellyfin 是一款自由软件媒体系统，可自行管理和串流媒体。它可以替代专有软件 Emby 和 Plex，通过多种客户端应用将专用服务器上的内容传送到终端设备。Jellyfin 源自 Emby 3.5.2，并移植至 .NET Core 框架，以支持跨平台运行。所有功能均可使用，无需购买高级许可证。项目由希望共同改进软件的团队维护。

<!--- header STOP from tools/include/markdown/JMS001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Media → Jellyfin**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://jellyfin.org/docs/general/quick-start/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd JMS001
~~~


<!--- footer START from tools/include/markdown/JMS001-footer.md --->
=== "访问网页界面"

    - 首次登录时设置用户名和密码。

=== "目录"

    - 安装目录 `/armbian/jellyfin`
    - 站点配置目录 `/armbian/jellyfin/config`
    - 剧集目录 `/armbian/jellyfin/tvseries`
    - 电影目录 `/armbian/jellyfin/movies`

=== "查看日志"

    ```sh
    docker logs -f jellyfin
    ```

<!--- footer STOP from tools/include/markdown/JMS001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_jellyfin install` |
| 移除 Jellyfin | `armbian-config --api module_jellyfin remove` |
| 彻底清除 Jellyfin及数据目录 | `armbian-config --api module_jellyfin purge` |
| 查看状态 | `armbian-config --api module_jellyfin status` |
| 查看帮助 | `armbian-config --api module_jellyfin help` |

---

_本应用归入 Armbian [媒体服务器、整理与编辑工具](/software/media/) 分类。_
