---
title: "Syncthing"
seo_title: "在 Armbian 上安装 Syncthing"
description: "在 Armbian 上安装和运行 Syncthing。在设备间持续同步文件。适用于 ARM64 和 x86 单板计算机。"
image: /images/STC001.png
category: "Media"
comments: true
---
# Syncthing


<!--- section image START from tools/include/images/STC001.png --->
![Syncthing](/images/STC001.png){ .app-logo }
<!--- section image STOP from tools/include/images/STC001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://docs.syncthing.net/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8884`


<!--- header START from tools/include/markdown/STC001-header.md --->
Syncthing 提供开放、可信、去中心化的文件同步，可替代专有同步和云服务。数据由你掌控，可自行决定存储位置、是否与第三方分享，以及如何通过互联网传输。

<!--- header STOP from tools/include/markdown/STC001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Media → Syncthing**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://docs.syncthing.net/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd STC001
~~~


<!--- footer START from tools/include/markdown/STC001-footer.md --->
=== "访问网页界面"

    - 默认未设置用户名和密码。强烈建议为此容器设置密码。在网页界面选择 Actions（操作）→ Settings（设置），然后设置用户名和密码。

=== "目录"

    - 安装目录 `/armbian/syncthing`
    - 站点配置目录 `/armbian/syncthing/config`
    - 数据目录 `/armbian/syncthing/data1`、`/armbian/syncthing/data2`

=== "查看日志"

    ```sh
    docker logs -f syncthing
    ```

<!--- footer STOP from tools/include/markdown/STC001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_syncthing install` |
| 移除 Syncthing | `armbian-config --api module_syncthing remove` |
| 彻底清除 Syncthing及数据目录 | `armbian-config --api module_syncthing purge` |
| 查看状态 | `armbian-config --api module_syncthing status` |
| 查看帮助 | `armbian-config --api module_syncthing help` |

---

_本应用归入 Armbian [媒体服务器、整理与编辑工具](/software/media/) 分类。_
