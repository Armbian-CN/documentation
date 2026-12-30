---
title: "Cockpit"
seo_title: "在 Armbian 上安装 Cockpit"
description: "在 Armbian 上安装和运行 Cockpit。通过网页管理操作系统和虚拟机。适用于 ARM64 和 x86 单板计算机。"
image: /images/CPT001.png
category: "Management"
comments: true
---
# Cockpit


<!--- section image START from tools/include/images/CPT001.png --->
![Cockpit](/images/CPT001.png){ .app-logo }
<!--- section image STOP from tools/include/images/CPT001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> · :material-book-open-variant:{ title="文档" } [文档](https://cockpit-project.org/guide/latest/) · :material-lan-connect:{ title="访问端口" } `https://<your.IP>:9890`


<!--- header START from tools/include/markdown/CPT001-header.md --->
Cockpit 是面向各类用户的服务器网页管理界面。

在安装了 Cockpit 的主机上，可执行以下操作。

- 查看和修改网络设置
- 配置防火墙
- 管理存储，包括 RAID 和 LUKS 分区
- 创建和管理虚拟机
- 下载并运行容器
- 浏览和搜索系统日志
- 查看系统硬件
- 升级软件
- 管理用户账号
- 查看和管理 systemd 服务
- 在本机浏览器中使用远程服务器的终端
- 在多台 Cockpit 服务器间切换

<!--- header STOP from tools/include/markdown/CPT001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Management → Cockpit**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://cockpit-project.org/guide/latest/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd CPT001
~~~


<!--- footer START from tools/include/markdown/CPT001-footer.md --->
=== "访问网页界面"

    - 用户名和密码使用你的系统登录凭据。

=== "视频说明"

    <iframe width="1200" height="676" src="https://www.youtube.com/embed/L9fMWCRcqIE" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

<!--- footer STOP from tools/include/markdown/CPT001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_cockpit install` |
| 移除 Cockpit | `armbian-config --api module_cockpit remove` |
| 彻底清除 Cockpit 及虚拟机 | `armbian-config --api module_cockpit purge` |
| 查看状态 | `armbian-config --api module_cockpit status` |
| 查看帮助 | `armbian-config --api module_cockpit help` |

---

_本应用归入 Armbian [远程文件与系统管理工具](/software/management/) 分类。_
