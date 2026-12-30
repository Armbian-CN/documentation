---
title: "Owncloud"
seo_title: "在 Armbian 上安装 Owncloud"
description: "在 Armbian 上安装和运行 Owncloud。使用 ownCloud 共享和同步文件。适用于 ARM64 和 x86 单板计算机。"
image: /images/OWC001.png
category: "Media"
comments: true
---
# Owncloud


<!--- section image START from tools/include/images/OWC001.png --->
![Owncloud](/images/OWC001.png){ .app-logo }
<!--- section image STOP from tools/include/images/OWC001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://doc.owncloud.com/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:7787`


<!--- header START from tools/include/markdown/OWC001-header.md --->
ownCloud 是一款自由开源软件，用于在分布式和联邦式企业环境中进行内容协作、文件共享和同步。

<!--- header STOP from tools/include/markdown/OWC001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Media → Owncloud**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://doc.owncloud.com/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd OWC001
~~~


<!--- footer START from tools/include/markdown/OWC001-footer.md --->
=== "访问网页界面"

    - 用户名和密码均为 admin。

=== "目录"

    - 安装目录 `/armbian/owncloud`
    - 站点配置目录 `/armbian/owncloud/config`
    - 数据目录 `/armbian/owncloud/data`

=== "查看日志"

    ```sh
    docker logs -f owncloud
    ```

<!--- footer STOP from tools/include/markdown/OWC001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_owncloud install` |
| 移除 ownCloud | `armbian-config --api module_owncloud remove` |
| 彻底清除 ownCloud及数据目录 | `armbian-config --api module_owncloud purge` |
| 查看状态 | `armbian-config --api module_owncloud status` |
| 查看帮助 | `armbian-config --api module_owncloud help` |

---

_本应用归入 Armbian [媒体服务器、整理与编辑工具](/software/media/) 分类。_
