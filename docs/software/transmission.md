---
title: "Transmission"
seo_title: "在 Armbian 上安装 Transmission"
description: "在 Armbian 上安装和运行 Transmission。部署易用的 BitTorrent 客户端。适用于 ARM64 和 x86 单板计算机。"
image: /images/TRA001.png
category: "Downloaders"
comments: true
---
# Transmission


<!--- section image START from tools/include/images/TRA001.png --->
![Transmission](/images/TRA001.png){ .app-logo }
<!--- section image STOP from tools/include/images/TRA001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://transmissionbt.com/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:9091`


<!--- header START from tools/include/markdown/TRA001-header.md --->
Transmission 兼顾易用性与功能，支持加密、网页界面、对等端交换、磁力链接、DHT、µTP、UPnP 与 NAT-PMP 端口转发、Web Seed、目录监视、Tracker 编辑，以及全局和单任务限速等。

<!--- header STOP from tools/include/markdown/TRA001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Downloaders → Transmission**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://transmissionbt.com/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd TRA001
~~~


<!--- footer START from tools/include/markdown/TRA001-footer.md --->
=== "访问网页界面"

    - 用户名为 admin，密码在首次登录网页界面时生成。

=== "目录"

    - 安装目录 `/armbian/transmission`
    - 站点配置目录 `/armbian/transmission/config`
    - 下载目录 `/armbian/transmission/downloads`
    - 监视目录 `/armbian/transmission/watch`

=== "查看日志"

    ```sh
    docker logs -f transmission
    ```

<!--- footer STOP from tools/include/markdown/TRA001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_transmission install` |
| 移除 Transmission | `armbian-config --api module_transmission remove` |
| 彻底清除 Transmission及数据目录 | `armbian-config --api module_transmission purge` |
| 查看状态 | `armbian-config --api module_transmission status` |
| 查看帮助 | `armbian-config --api module_transmission help` |

---

_本应用归入 Armbian [下载工具](/software/downloaders/) 分类。_
