---
title: "git_cdn"
seo_title: "在 Armbian 上安装 git_cdn"
description: "在 Armbian 上安装和运行 git_cdn。部署 GitHub 缓存代理。适用于 ARM64 和 x86 单板计算机。"
image: /images/GCD001.png
category: "Management"
comments: true
---
# git_cdn


安装 GitHub 缓存代理 git_cdn。


<!--- section image START from tools/include/images/GCD001.png --->
![git_cdn](/images/GCD001.png){ .app-logo }
<!--- section image STOP from tools/include/images/GCD001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://gitlab.com/grouperenault/git_cdn) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8000`


安装入口为 **[armbian-config](/config/) → Software → Management → git_cdn**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://gitlab.com/grouperenault/git_cdn)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd GCD001
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_git_cdn install` |
| 移除 git_cdn | `armbian-config --api module_git_cdn remove` |
| 彻底清除 git_cdn 及缓存目录 | `armbian-config --api module_git_cdn purge` |
| 查看状态 | `armbian-config --api module_git_cdn status` |
| 查看帮助 | `armbian-config --api module_git_cdn help` |

---

_本应用归入 Armbian [远程文件与系统管理工具](/software/management/) 分类。_
