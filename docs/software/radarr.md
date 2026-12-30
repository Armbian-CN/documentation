---
title: "Radarr"
seo_title: "在 Armbian 上安装 Radarr"
description: "在 Armbian 上安装和运行 Radarr。自动管理电影库。适用于 ARM64 和 x86 单板计算机。"
image: /images/RAD001.png
category: "Downloaders"
comments: true
---
# Radarr


<!--- section image START from tools/include/images/RAD001.png --->
![Radarr](/images/RAD001.png){ .app-logo }
<!--- section image STOP from tools/include/images/RAD001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://wiki.servarr.com/radarr) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:7878`


<!--- header START from tools/include/markdown/RAD001-header.md --->
Radarr 是 Sonarr 的分支，用于管理电影，操作方式类似 CouchPotato。

<!--- header STOP from tools/include/markdown/RAD001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Downloaders → Radarr**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://wiki.servarr.com/radarr)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd RAD001
~~~


<!--- footer START from tools/include/markdown/RAD001-footer.md --->
=== "访问网页界面"

    - 用户名为 admin，密码在首次登录网页界面时生成。

=== "目录"

    - 安装目录 `/armbian/radarr`
    - 站点配置目录 `/armbian/radarr/config`
    - 下载目录 `/armbian/radarr/movies`
    - 客户端下载目录 `/armbian/radarr/client`

=== "查看日志"

    ```sh
    docker logs -f radarr
    ```

<!--- footer STOP from tools/include/markdown/RAD001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_radarr install` |
| 移除 Radarr | `armbian-config --api module_radarr remove` |
| 彻底清除 Radarr及数据目录 | `armbian-config --api module_radarr purge` |
| 查看状态 | `armbian-config --api module_radarr status` |
| 查看帮助 | `armbian-config --api module_radarr help` |

---

_本应用归入 Armbian [下载工具](/software/downloaders/) 分类。_
