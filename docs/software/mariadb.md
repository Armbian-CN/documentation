---
title: "Mariadb"
seo_title: "在 Armbian 上安装 MariaDB"
description: "在 Armbian 上安装和运行 MariaDB 关系数据库服务器。适用于 ARM64 和 x86 单板计算机。"
image: /images/DAT001.png
category: "Database"
comments: true
---
# Mariadb


<!--- section image START from tools/include/images/DAT001.png --->
![Mariadb](/images/DAT001.png){ .app-logo }
<!--- section image STOP from tools/include/images/DAT001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://mariadb.org/documentation/) · :material-lan-connect:{ title="访问端口" } `mariadb://<your.IP>:3307`


<!--- header START from tools/include/markdown/DAT001-header.md --->
**MariaDB** 是由 MySQL 的原始开发者创建的开源关系数据库服务器。它以兼容 MySQL 为目标，提供性能和安全性改进，并增加了其他功能。

MariaDB 支持多种存储引擎、高级 SQL 功能以及单节点和集群部署，广泛用于 Web 和云环境。


<!--- header STOP from tools/include/markdown/DAT001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Database → Mariadb**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://mariadb.org/documentation/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd DAT001
~~~


<!--- footer START from tools/include/markdown/DAT001-footer.md --->
=== "配置"

    首次安装时配置数据库访问权限。
    - 创建 root 密码
    - 创建数据库
    - 创建普通用户
    - 为普通用户设置密码

    - 数据库主机 `<your.IP>:3307`

=== "目录"

    - 安装目录 `/armbian/mariadb`
    - 站点配置目录 `/armbian/mariadb/config`

=== "查看日志"

    ```sh
    docker logs -f mariadb
    ```

<!--- footer STOP from tools/include/markdown/DAT001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_mariadb install` |
| 移除 MariaDB | `armbian-config --api module_mariadb remove` |
| 彻底清除 MariaDB 及数据目录 | `armbian-config --api module_mariadb purge` |
| 查看状态 | `armbian-config --api module_mariadb status` |
| 查看帮助 | `armbian-config --api module_mariadb help` |

---

_本应用归入 Armbian [SQL 数据库服务器与网页管理工具](/software/database/) 分类。_
