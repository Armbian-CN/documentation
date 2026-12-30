---
title: "phpMyAdmin"
seo_title: "在 Armbian 上安装 phpMyAdmin"
description: "在 Armbian 上安装和运行 phpMyAdmin。通过网页管理数据库。适用于 ARM64 和 x86 单板计算机。"
image: /images/MYA001.png
category: "Database"
comments: true
---
# phpMyAdmin


phpMyAdmin 是一款网页数据库管理工具。


<!--- section image START from tools/include/images/MYA001.png --->
![phpMyAdmin](/images/MYA001.png){ .app-logo }
<!--- section image STOP from tools/include/images/MYA001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://www.phpmyadmin.net/docs/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8071`


安装入口为 **[armbian-config](/config/) → Software → Database → phpMyAdmin**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://www.phpmyadmin.net/docs/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd MYA001
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_phpmyadmin install` |
| 移除 phpMyAdmin | `armbian-config --api module_phpmyadmin remove` |
| 彻底清除 phpMyAdmin 及数据目录 | `armbian-config --api module_phpmyadmin purge` |
| 查看状态 | `armbian-config --api module_phpmyadmin status` |
| 查看帮助 | `armbian-config --api module_phpmyadmin help` |

---

_本应用归入 Armbian [SQL 数据库服务器与网页管理工具](/software/database/) 分类。_
