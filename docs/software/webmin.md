---
title: "Webmin"
seo_title: "在 Armbian 上安装 Webmin"
description: "在 Armbian 上安装和运行 Webmin。在浏览器中管理类 Unix 服务器。适用于 ARM64 和 x86 单板计算机。"
image: /images/WBM001.png
category: "Management"
comments: true
---
# Webmin


<!--- section image START from tools/include/images/WBM001.png --->
![Webmin](/images/WBM001.png){ .app-logo }
<!--- section image STOP from tools/include/images/WBM001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span> · :material-book-open-variant:{ title="文档" } [文档](https://forum.armbian.com/)


<!--- header START from tools/include/markdown/WBM001-header.md --->
Webmin 是一款用于管理类 Unix 服务器的网页工具。你可以通过浏览器管理用户、配置服务、编辑文件、监控系统性能，以及完成大部分服务器管理任务，无需使用命令行。

<!--- header STOP from tools/include/markdown/WBM001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Management → Webmin**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://forum.armbian.com/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd WBM001
~~~


<!--- footer START from tools/include/markdown/WBM001-footer.md --->
=== "访问网页界面"

    - 用户名和密码使用你的系统登录凭据。

<!--- footer STOP from tools/include/markdown/WBM001-footer.md --->


---

_本应用归入 Armbian [远程文件与系统管理工具](/software/management/) 分类。_
