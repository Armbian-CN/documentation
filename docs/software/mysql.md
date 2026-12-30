---
title: "MySQL"
seo_title: "在 Armbian 上安装 MySQL"
description: "在 Armbian 上安装和运行 MySQL。部署 MySQL 关系数据库服务器。适用于 ARM64 和 x86 单板计算机。"
image: /images/MYSQL1.png
category: "Database"
comments: true
---
# MySQL


<!--- section image START from tools/include/images/MYSQL1.png --->
![MySQL](/images/MYSQL1.png){ .app-logo }
<!--- section image STOP from tools/include/images/MYSQL1.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://hub.docker.com/_/mysql) · :material-lan-connect:{ title="访问端口" } `mysql://<your.IP>:3306`


<!--- header START from tools/include/markdown/MYSQL1-header.md --->
MySQL 是世界上使用最广泛的开源数据库服务器之一，已在 Web、云和企业应用中使用数十年。

<!--- header STOP from tools/include/markdown/MYSQL1-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Database → MySQL**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://hub.docker.com/_/mysql)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd MYSQL1
~~~


<!--- footer START from tools/include/markdown/MYSQL1-footer.md --->
=== "配置"

    首次安装时配置数据库访问权限。

    - 创建 root 密码
    - 创建数据库
    - 创建普通用户
    - 为普通用户设置密码

    - 数据库主机 `<your.IP>`

=== "目录"

    - 安装目录 `/armbian/mysql`
    - 数据卷挂载至 `/armbian/mysql/data`

=== "查看日志"

    ```sh
    docker logs -f mysql
    ```

<!--- footer STOP from tools/include/markdown/MYSQL1-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_mysql install` |
| 移除 MySQL | `armbian-config --api module_mysql remove` |
| 彻底清除 MySQL 及数据目录 | `armbian-config --api module_mysql purge` |
| 查看状态 | `armbian-config --api module_mysql status` |
| 查看帮助 | `armbian-config --api module_mysql help` |

---

_本应用归入 Armbian [SQL 数据库服务器与网页管理工具](/software/database/) 分类。_
