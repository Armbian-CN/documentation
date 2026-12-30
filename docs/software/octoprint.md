---
title: "OctoPrint"
seo_title: "在 Armbian 上安装 OctoPrint"
description: "在 Armbian 上安装和运行 OctoPrint。通过网页控制 3D 打印机。适用于 ARM64 和 x86 单板计算机。"
image: /images/OCT001.png
category: "Printing"
comments: true
---
# OctoPrint


<!--- section image START from tools/include/images/OCT001.png --->
![OctoPrint](/images/OCT001.png){ .app-logo }
<!--- section image STOP from tools/include/images/OCT001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://transmissionbt.com/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:7981`


<!--- header START from tools/include/markdown/OCT001-header.md --->
OctoPrint 是一款开源 3D 打印机控制应用，可以通过网页界面查看所连接打印机的状态和关键参数，安排打印任务并远程控制打印机。
<!--- header STOP from tools/include/markdown/OCT001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Printing → OctoPrint**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://transmissionbt.com/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd OCT001
~~~


<!--- footer START from tools/include/markdown/OCT001-footer.md --->
=== "目录"

    - 安装目录 `/armbian/octoprint`

=== "查看日志"

    ```sh
    docker logs -f octoprint
    ```

<!--- footer STOP from tools/include/markdown/OCT001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_octoprint install` |
| 移除 OctoPrint | `armbian-config --api module_octoprint remove` |
| 彻底清除 OctoPrint及数据目录 | `armbian-config --api module_octoprint purge` |
| 查看状态 | `armbian-config --api module_octoprint status` |
| 查看帮助 | `armbian-config --api module_octoprint help` |

---

_本应用归入 Armbian [打印工具](/software/printing/) 分类。_
