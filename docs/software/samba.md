---
title: "Samba"
seo_title: "在 Armbian 上安装 Samba"
description: "在 Armbian 上安装和运行 Samba。在不同操作系统之间共享文件和打印机。适用于 ARM64 和 x86 单板计算机。"
image: /images/SMB001.png
category: "Management"
comments: true
---
# Samba


<!--- section image START from tools/include/images/SMB001.png --->
![Samba](/images/SMB001.png){ .app-logo }
<!--- section image STOP from tools/include/images/SMB001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span> · :material-book-open-variant:{ title="文档" } [文档](https://forum.armbian.com/)


<!--- header START from tools/include/markdown/SMB001-header.md --->
Samba 是一套开源软件，可在 Linux 或 Unix 服务器与 Windows 客户端之间共享文件和打印机。借助 Samba，Linux 主机可以在 Windows 网络中充当域控制器、文件服务器或打印服务器。

<!--- header STOP from tools/include/markdown/SMB001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Management → Samba**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://forum.armbian.com/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd SMB001
~~~


---

_本应用归入 Armbian [远程文件与系统管理工具](/software/management/) 分类。_
