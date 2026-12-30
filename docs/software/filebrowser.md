---
title: "Filebrowser"
seo_title: "在 Armbian 上安装 Filebrowser"
description: "在 Armbian 上安装和运行 Filebrowser。通过浏览器管理文件。适用于 ARM64 和 x86 单板计算机。"
image: /images/FIL001.png
category: "Media"
comments: true
---
# Filebrowser


<!--- section image START from tools/include/images/FIL001.png --->
![Filebrowser](/images/FIL001.png){ .app-logo }
<!--- section image STOP from tools/include/images/FIL001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://filebrowser.org/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8095`


<!--- header START from tools/include/markdown/FIL001-header.md --->
**Filebrowser** 是轻量级网页文件管理器，可以通过任意浏览器直接访问文件。你可以使用简洁、自适应的界面上传、删除、预览、重命名和整理文件或文件夹。

**主要功能**

- 现代、直观的网页界面
- 支持基于角色的用户权限管理
- 上传、下载、共享和预览文件
- 支持自定义品牌
- 可配置目录访问权限
- 可作为单个可执行文件或 Docker 容器运行

官方网站 [https://filebrowser.org](https://filebrowser.org)

<!--- header STOP from tools/include/markdown/FIL001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Media → Filebrowser**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://filebrowser.org/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd FIL001
~~~


<!--- footer START from tools/include/markdown/FIL001-footer.md --->
=== "访问网页界面"

    - 用户名和密码均为 admin。

=== "目录"

    - 安装目录 `/armbian/filebrowser`
    - 根目录 `/armbian/filebrowser/srv`
    - 数据库目录 `/armbian/filebrowser/database`
    - 配置文件 `/armbian/filebrowser/filebrowser.json`
    - 品牌资源目录 `/armbian/filebrowser/branding`

=== "查看日志"

    ```sh
    docker logs -f filebrowser
    ```

<!--- footer STOP from tools/include/markdown/FIL001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_filebrowser install` |
| 移除 Filebrowser 容器 | `armbian-config --api module_filebrowser remove` |
| 彻底清除 Filebrowser 容器及数据目录 | `armbian-config --api module_filebrowser purge` |
| 查看状态 | `armbian-config --api module_filebrowser status` |
| 查看帮助 | `armbian-config --api module_filebrowser help` |

---

_本应用归入 Armbian [媒体服务器、整理与编辑工具](/software/media/) 分类。_
