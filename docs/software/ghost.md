---
title: "Ghost"
seo_title: "在 Armbian 上安装 Ghost"
description: "在 Armbian 上安装和运行 Ghost。部署开源内容发布平台。适用于 ARM64 和 x86 单板计算机。"
image: /images/GHOST1.png
category: "WebHosting"
comments: true
---
# Ghost


<!--- section image START from tools/include/images/GHOST1.png --->
![Ghost](/images/GHOST1.png){ .app-logo }
<!--- section image STOP from tools/include/images/GHOST1.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://ghost.org/docs/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:9190`


<!--- header START from tools/include/markdown/GHOST1-header.md --->
Ghost 是一款开源内容发布平台，面向专业出版、电子邮件通讯和博客。它基于 Node.js，提供简洁、快速且可自定义的内容管理体验。

<!--- header STOP from tools/include/markdown/GHOST1-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Web Hosting → Ghost**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://ghost.org/docs/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd GHOST1
~~~


<!--- footer START from tools/include/markdown/GHOST1-footer.md --->
=== "配置"

    首次设置包含以下步骤和访问信息。

    - 首次运行时自动初始化数据库结构。
    - 在网页界面创建管理员账号。
    - 默认端口 `9190`
    - 管理地址 `http://<your.IP>:9190/ghost`，也可通过 SWAG 等反向代理访问。
    - 站点地址 `http://<your.IP>:9190`

=== "目录"

    - 安装目录 `/armbian/ghost`

=== "查看日志"

    ```sh
    docker logs -f ghost
    ```

<!--- footer STOP from tools/include/markdown/GHOST1-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_ghost install` |
| 移除 Ghost CMS | `armbian-config --api module_ghost remove` |
| 彻底清除 Ghost CMS及数据目录 | `armbian-config --api module_ghost purge` |
| 查看状态 | `armbian-config --api module_ghost status` |
| 查看帮助 | `armbian-config --api module_ghost help` |

---

_本应用归入 Armbian [网站托管](/software/web-hosting/) 分类。_
