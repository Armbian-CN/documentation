---
title: "qBittorrent"
seo_title: "在 Armbian 上安装 qBittorrent"
description: "在 Armbian 上安装和运行 qBittorrent。部署开源 BitTorrent 客户端。适用于 ARM64 和 x86 单板计算机。"
image: /images/QBT001.png
category: "Downloaders"
comments: true
---
# qBittorrent


<!--- section image START from tools/include/images/QBT001.png --->
![qBittorrent](/images/QBT001.png){ .app-logo }
<!--- section image STOP from tools/include/images/QBT001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://github.com/qbittorrent/qBittorrent/wiki/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8090`


<!--- header START from tools/include/markdown/QBT001-header.md --->
qBittorrent 项目旨在提供 µTorrent 的开源替代方案，基于 Qt 工具包和 libtorrent-rasterbar 库。

<!--- header STOP from tools/include/markdown/QBT001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Downloaders → qBittorrent**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://github.com/qbittorrent/qBittorrent/wiki/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd QBT001
~~~


<!--- footer START from tools/include/markdown/QBT001-footer.md --->
=== "访问网页界面"

    - 用户名为 admin，密码在首次登录网页界面时生成。

=== "目录"

    - 安装目录 `/armbian/qbittorrent`
    - 站点配置目录 `/armbian/qbittorrent/config`
    - 下载目录 `/armbian/qbittorrent/downloads`

=== "查看日志"

    ```sh
    docker logs -f qbittorrent
    ```

<!--- footer STOP from tools/include/markdown/QBT001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_qbittorrent install` |
| 移除 qBittorrent | `armbian-config --api module_qbittorrent remove` |
| 彻底清除 qBittorrent及数据目录 | `armbian-config --api module_qbittorrent purge` |
| 查看状态 | `armbian-config --api module_qbittorrent status` |
| 查看帮助 | `armbian-config --api module_qbittorrent help` |

---

_本应用归入 Armbian [下载工具](/software/downloaders/) 分类。_
