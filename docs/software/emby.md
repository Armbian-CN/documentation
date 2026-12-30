---
title: "Emby"
seo_title: "在 Armbian 上安装 Emby"
description: "在 Armbian 上安装和运行 Emby。整理和串流视频、音乐、直播电视与照片。适用于 ARM64 和 x86 单板计算机。"
image: /images/EMB001.png
category: "Media"
comments: true
---
# Emby


<!--- section image START from tools/include/images/EMB001.png --->
![Emby](/images/EMB001.png){ .app-logo }
<!--- section image STOP from tools/include/images/EMB001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://emby.media) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8091`


<!--- header START from tools/include/markdown/EMB001-header.md --->
Emby 可整理个人媒体库中的视频、音乐、直播电视和照片，并将内容串流到智能电视、流媒体播放盒和移动设备。此容器打包为独立的 Emby 媒体服务器。

<!--- header STOP from tools/include/markdown/EMB001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Media → Emby**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://emby.media)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd EMB001
~~~


<!--- footer START from tools/include/markdown/EMB001-footer.md --->
=== "目录"

    - 安装目录 `/armbian/emby`
    - 站点配置目录 `/armbian/emby/config`
    - 数据目录 `/armbian/emby/tvshows`、`/armbian/emby/movies`

=== "查看日志"

    ```sh
    docker logs -f emby
    ```

<!--- footer STOP from tools/include/markdown/EMB001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_embyserver install` |
| 移除 Emby 服务器 | `armbian-config --api module_embyserver remove` |
| 彻底清除 Emby 服务器及数据目录 | `armbian-config --api module_embyserver purge` |
| 查看状态 | `armbian-config --api module_embyserver status` |
| 查看帮助 | `armbian-config --api module_embyserver help` |

---

_本应用归入 Armbian [媒体服务器、整理与编辑工具](/software/media/) 分类。_
