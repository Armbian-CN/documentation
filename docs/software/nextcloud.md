---
title: "Nextcloud"
seo_title: "在 Armbian 上安装 Nextcloud"
description: "在 Armbian 上安装和运行 Nextcloud。访问、同步和共享文件。适用于 ARM64 和 x86 单板计算机。"
image: /images/NCT001.png
category: "Media"
comments: true
---
# Nextcloud


<!--- section image START from tools/include/images/NCT001.png --->
![Nextcloud](/images/NCT001.png){ .app-logo }
<!--- section image STOP from tools/include/images/NCT001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://nextcloud.com/support/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:1443`


<!--- header START from tools/include/markdown/NCT001-header.md --->
使用 Nextcloud 可以随时访问自己的文件。你可以选择家庭、数据中心或服务商的服务器来保存照片和文档。Nextcloud 在该服务器上运行，保护数据并通过桌面和移动设备提供访问。它也能访问、同步和共享已有的数据，例如办公室的 FTP 服务器、Dropbox 或家中的 NAS。

<!--- header STOP from tools/include/markdown/NCT001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Media → Nextcloud**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://nextcloud.com/support/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd NCT001
~~~


<!--- footer START from tools/include/markdown/NCT001-footer.md --->
=== "访问网页界面"

    - 用户名为 admin，密码在首次登录网页界面时生成。

=== "目录"

    - 安装目录 `/armbian/nextcloud`
    - 站点配置目录 `/armbian/nextcloud/config`
    - 数据目录 `/armbian/nextcloud/data`

=== "查看日志"

    ```sh
    docker logs -f nextcloud
    ```

<!--- footer STOP from tools/include/markdown/NCT001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_nextcloud install` |
| 移除 Nextcloud | `armbian-config --api module_nextcloud remove` |
| 彻底清除 Nextcloud及数据目录 | `armbian-config --api module_nextcloud purge` |
| 查看状态 | `armbian-config --api module_nextcloud status` |
| 查看帮助 | `armbian-config --api module_nextcloud help` |

---

_本应用归入 Armbian [媒体服务器、整理与编辑工具](/software/media/) 分类。_
