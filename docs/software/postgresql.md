---
title: "PostgreSQL"
seo_title: "在 Armbian 上安装 PostgreSQL"
description: "在 Armbian 上安装和运行 PostgreSQL。部署开源的对象关系数据库系统。适用于 ARM64 和 x86 单板计算机。"
image: /images/PGSQL1.png
category: "Database"
comments: true
---
# PostgreSQL


<!--- section image START from tools/include/images/PGSQL1.png --->
![PostgreSQL](/images/PGSQL1.png){ .app-logo }
<!--- section image STOP from tools/include/images/PGSQL1.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://www.postgresql.org/docs/) · :material-lan-connect:{ title="访问端口" } `postgresql://<your.IP>:5432`


<!--- header START from tools/include/markdown/PGSQL1-header.md --->
PostgreSQL 是一款开源的对象关系数据库系统，以功能丰富、稳健和可靠著称。

主要适合以下用户。

- 需要高级 SQL 功能和扩展能力的开发者。
- 需要为关键应用提供可靠数据存储的系统管理员。
- 需要高性能且符合标准的关系数据库的企业。

PostgreSQL 支持 ACID 事务、并发、丰富的数据类型、全文搜索和 JSON，并可通过存储过程和自定义函数扩展。
它在金融、政府和大规模 Web 应用中广泛使用。

成熟的架构和开源特性使 PostgreSQL 适用于各种规模的项目。

<!--- header STOP from tools/include/markdown/PGSQL1-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Database → PostgreSQL**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://www.postgresql.org/docs/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd PGSQL1
~~~


<!--- footer START from tools/include/markdown/PGSQL1-footer.md --->
=== "访问数据库"

    - 默认用户 `armbian`
    - 默认密码 `armbian`
    - 默认数据库 `armbian`

=== "目录"

    - 数据目录 `/armbian/postgres/data`

=== "查看日志"

    ```sh
    docker logs -f postgres
    ```

<!--- footer STOP from tools/include/markdown/PGSQL1-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_postgres install` |
| 移除 PostgreSQL | `armbian-config --api module_postgres remove` |
| 彻底清除 PostgreSQL 及数据目录 | `armbian-config --api module_postgres purge` |
| 查看状态 | `armbian-config --api module_postgres status` |
| 查看帮助 | `armbian-config --api module_postgres help` |

---

_本应用归入 Armbian [SQL 数据库服务器与网页管理工具](/software/database/) 分类。_
