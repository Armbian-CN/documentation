---
title: "Hastebin"
seo_title: "在 Armbian 上安装 Hastebin"
description: "在 Armbian 上安装和运行 Hastebin。自托管文本片段分享服务。适用于 ARM64 和 x86 单板计算机。"
image: /images/HPS001.png
category: "Media"
comments: true
---
# Hastebin


<!--- section image START from tools/include/images/HPS001.png --->
![Hastebin](/images/HPS001.png){ .app-logo }
<!--- section image STOP from tools/include/images/HPS001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://github.com/rpardini/ansi-hastebin) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:7777`


<!--- header START from tools/include/markdown/HPS001-header.md --->
Hastebin 是一款快速、简洁的自托管文本分享服务器。通过网页界面或 API，可以快速分享日志、代码、笔记等文本片段。Hastebin 资源开销小，便于通过 Docker 部署，适合有私有、临时文本存储需求的团队。

<!--- header STOP from tools/include/markdown/HPS001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Media → Hastebin**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://github.com/rpardini/ansi-hastebin)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd HPS001
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_hastebin install` |
| 移除 Hastebin | `armbian-config --api module_hastebin remove` |
| 彻底清除 Hastebin及数据目录 | `armbian-config --api module_hastebin purge` |
| 查看状态 | `armbian-config --api module_hastebin status` |
| 查看帮助 | `armbian-config --api module_hastebin help` |

---

_本应用归入 Armbian [媒体服务器、整理与编辑工具](/software/media/) 分类。_
