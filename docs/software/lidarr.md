---
title: "Lidarr"
seo_title: "在 Armbian 上安装 Lidarr"
description: "在 Armbian 上安装和运行 Lidarr。通过 Usenet 和 BitTorrent 管理音乐收藏。适用于 ARM64 和 x86 单板计算机。"
image: /images/LID001.png
category: "Downloaders"
comments: true
---
# Lidarr


<!--- section image START from tools/include/images/LID001.png --->
![Lidarr](/images/LID001.png){ .app-logo }
<!--- section image STOP from tools/include/images/LID001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://wiki.servarr.com/lidarr) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8686`


<!--- header START from tools/include/markdown/LID001-header.md --->
Lidarr 可为 Usenet 和 BitTorrent 用户管理音乐收藏。它能监控多个 RSS 源，查找喜爱艺人的新曲目，并获取、归类和重命名文件。也可配置为在更高质量的格式可用时自动替换已下载的文件。

<!--- header STOP from tools/include/markdown/LID001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Downloaders → Lidarr**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://wiki.servarr.com/lidarr)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd LID001
~~~


<!--- footer START from tools/include/markdown/LID001-footer.md --->
=== "访问网页界面"

    - 用户名为 admin，密码在首次登录网页界面时生成。

=== "目录"

    - 安装目录 `/armbian/lidarr`
    - 站点配置目录 `/armbian/lidarr/config`
    - 下载目录 `/armbian/lidarr/downloads` `/armbian/lidarr/music`

=== "查看日志"

    ```sh
    docker logs -f lidarr
    ```

<!--- footer STOP from tools/include/markdown/LID001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_lidarr install` |
| 移除 Lidarr | `armbian-config --api module_lidarr remove` |
| 彻底清除 Lidarr及数据目录 | `armbian-config --api module_lidarr purge` |
| 查看状态 | `armbian-config --api module_lidarr status` |
| 查看帮助 | `armbian-config --api module_lidarr help` |

---

_本应用归入 Armbian [下载工具](/software/downloaders/) 分类。_
