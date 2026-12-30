---
title: "Prowlarr"
seo_title: "在 Armbian 上安装 Prowlarr"
description: "在 Armbian 上安装和运行 Prowlarr。集中管理 Torrent 和 Usenet 索引器。适用于 ARM64 和 x86 单板计算机。"
image: /images/PRW001.png
category: "Downloaders"
comments: true
---
# Prowlarr


<!--- section image START from tools/include/images/PRW001.png --->
![Prowlarr](/images/PRW001.png){ .app-logo }
<!--- section image STOP from tools/include/images/PRW001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://prowlarr.com/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:9696`


<!--- header START from tools/include/markdown/PRW001-header.md --->
Prowlarr 是基于常用 arr .NET 和 ReactJS 技术栈的索引器管理器与代理，可接入各类个人录像系统应用。它支持 Torrent Tracker 和 Usenet 索引器，可集成 Sonarr、Radarr、Lidarr 和 Readarr，从一处管理索引器，省去在各应用中分别配置。

<!--- header STOP from tools/include/markdown/PRW001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Downloaders → Prowlarr**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://prowlarr.com/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd PRW001
~~~


<!--- footer START from tools/include/markdown/PRW001-footer.md --->
=== "访问网页界面"

    - 用户名为 admin，密码在首次登录网页界面时生成。

=== "目录"

    - 安装目录 `/armbian/prowlarr`
    - 站点配置目录 `/armbian/prowlarr/config`

=== "查看日志"

    ```sh
    docker logs -f prowlarr
    ```

<!--- footer STOP from tools/include/markdown/PRW001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_prowlarr install` |
| 移除 Prowlarr | `armbian-config --api module_prowlarr remove` |
| 彻底清除 Prowlarr及数据目录 | `armbian-config --api module_prowlarr purge` |
| 查看状态 | `armbian-config --api module_prowlarr status` |
| 查看帮助 | `armbian-config --api module_prowlarr help` |

---

_本应用归入 Armbian [下载工具](/software/downloaders/) 分类。_
