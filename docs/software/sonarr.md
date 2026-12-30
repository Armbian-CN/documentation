---
title: "Sonarr"
seo_title: "在 Armbian 上安装 Sonarr"
description: "在 Armbian 上安装和运行 Sonarr。自动跟踪和管理新剧集。适用于 ARM64 和 x86 单板计算机。"
image: /images/SON001.png
category: "Downloaders"
comments: true
---
# Sonarr


<!--- section image START from tools/include/images/SON001.png --->
![Sonarr](/images/SON001.png){ .app-logo }
<!--- section image STOP from tools/include/images/SON001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://wiki.servarr.com/sonarr) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8989`


<!--- header START from tools/include/markdown/SON001-header.md --->
Sonarr（原名 NZBdrone）是面向 Usenet 和 BitTorrent 用户的个人录像工具。它能监控多个 RSS 源，查找喜欢的剧集的新一集，然后获取、分类和重命名文件。也可配置为在更高质量的格式可用时自动替换已下载的文件。

<!--- header STOP from tools/include/markdown/SON001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Downloaders → Sonarr**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://wiki.servarr.com/sonarr)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd SON001
~~~


<!--- footer START from tools/include/markdown/SON001-footer.md --->
=== "目录"

    - 安装目录 `/armbian/sonarr`
    - 站点配置目录 `/armbian/sonarr/config`
    - 下载目录 `/armbian/sonarr/tvseries`
    - 客户端下载目录 `/armbian/sonarr/client`

=== "查看日志"

    ```sh
    docker logs -f sonarr
    ```

<!--- footer STOP from tools/include/markdown/SON001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_sonarr install` |
| 移除 Sonarr | `armbian-config --api module_sonarr remove` |
| 彻底清除 Sonarr及数据目录 | `armbian-config --api module_sonarr purge` |
| 查看状态 | `armbian-config --api module_sonarr status` |
| 查看帮助 | `armbian-config --api module_sonarr help` |

---

_本应用归入 Armbian [下载工具](/software/downloaders/) 分类。_
