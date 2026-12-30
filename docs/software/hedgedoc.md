---
title: "HedgeDoc"
seo_title: "在 Armbian 上安装 HedgeDoc"
description: "在 Armbian 上安装和运行 HedgeDoc。通过网页实时协作编辑 Markdown。适用于 ARM64 和 x86 单板计算机。"
image: /images/HDOC01.png
category: "WebHosting"
comments: true
---
# HedgeDoc


<!--- section image START from tools/include/images/HDOC01.png --->
![HedgeDoc](/images/HDOC01.png){ .app-logo }
<!--- section image STOP from tools/include/images/HDOC01.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · :material-book-open-variant:{ title="文档" } [文档](https://docs.hedgedoc.org/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:3100`


<!--- header START from tools/include/markdown/HDOC01-header.md --->
HedgeDoc 是一款可在本地部署的网页 Markdown 协作编辑器，支持实时创建、编辑和共享文档，也提供版本历史和发布功能。它适合自托管笔记、文档和知识库，为团队提供灵活、安全的协作编辑环境。

<!--- header STOP from tools/include/markdown/HDOC01-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Web Hosting → HedgeDoc**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://docs.hedgedoc.org/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd HDOC01
~~~


<!--- footer START from tools/include/markdown/HDOC01-footer.md --->
=== "访问网页界面"

    通过 **3100** 端口访问网页界面。

    - 地址 `http://<your.IP>:3100`

=== "目录"

    - 安装目录 `/armbian/hedgedoc`

=== "查看日志"

    ```sh
    docker logs -f hedgedoc
    ```

<!--- footer STOP from tools/include/markdown/HDOC01-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_hedgedoc install` |
| 移除 HedgeDoc | `armbian-config --api module_hedgedoc remove` |
| 彻底清除 HedgeDoc及数据目录 | `armbian-config --api module_hedgedoc purge` |
| 查看状态 | `armbian-config --api module_hedgedoc status` |
| 查看帮助 | `armbian-config --api module_hedgedoc help` |

---

_本应用归入 Armbian [网站托管](/software/web-hosting/) 分类。_
