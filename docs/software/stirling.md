---
title: "Stirling"
seo_title: "在 Armbian 上安装 Stirling"
description: "在 Armbian 上安装和运行 Stirling。通过浏览器查看和编辑 PDF。适用于 ARM64 和 x86 单板计算机。"
image: /images/STR001.png
category: "Media"
comments: true
---
# Stirling


<!--- section image START from tools/include/images/STR001.png --->
![Stirling](/images/STR001.png){ .app-logo }
<!--- section image STOP from tools/include/images/STR001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://docs.stirlingpdf.com) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8075`


<!--- header START from tools/include/markdown/STR001-header.md --->
Stirling-PDF 是一款通过 Docker 在本地托管的网页 PDF 工具，可以拆分、合并、转换、重排、旋转和压缩 PDF 文件，也能添加图像。它从本地网页应用发展而来，提供了多种常用 PDF 处理功能。

<!--- header STOP from tools/include/markdown/STR001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Media → Stirling**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://docs.stirlingpdf.com)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd STR001
~~~


<!--- footer START from tools/include/markdown/STR001-footer.md --->
=== "目录"

    - 安装目录 `/armbian/stirling`

=== "查看日志"

    ```sh
    docker logs -f stirling-pdf
    ```

<!--- footer STOP from tools/include/markdown/STR001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_stirling install` |
| 移除 Stirling PDF | `armbian-config --api module_stirling remove` |
| 彻底清除 Stirling PDF及数据目录 | `armbian-config --api module_stirling purge` |
| 查看状态 | `armbian-config --api module_stirling status` |
| 查看帮助 | `armbian-config --api module_stirling help` |

---

_本应用归入 Armbian [媒体服务器、整理与编辑工具](/software/media/) 分类。_
