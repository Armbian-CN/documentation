---
title: "Git CLI"
seo_title: "在 Armbian 上安装 Git CLI"
description: "在 Armbian 上安装和运行 Git CLI。使用 Git 命令行工具克隆和管理仓库。适用于 ARM64 和 x86 单板计算机。"
image: /images/GIT001.png
category: "DevTools"
comments: true
---
# Git CLI


安装用于克隆和管理仓库的 Git 命令行工具。


<!--- section image START from tools/include/images/GIT001.png --->
![Git CLI](/images/GIT001.png){ .app-logo }
<!--- section image STOP from tools/include/images/GIT001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span> · :material-book-open-variant:{ title="文档" } [文档](https://git-scm.com/doc)


安装入口为 **[armbian-config](/config/) → Software → Dev Tools → Git CLI**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://git-scm.com/doc)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd GIT001
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_git-cli install` |
| 移除用于克隆和管理仓库的 Git 工具 | `armbian-config --api module_git-cli remove` |
| 查看状态 | `armbian-config --api module_git-cli status` |
| 查看帮助 | `armbian-config --api module_git-cli help` |

---

_本应用归入 Armbian [开发应用与工具](/software/dev-tools/) 分类。_
