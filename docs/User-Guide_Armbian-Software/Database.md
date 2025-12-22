---
comments: true
---

# SQL 数据库服务器和 Web 界面管理器

## MySQL


MySQL SQL 数据库服务器


<!--- section image START from tools/include/images/MYSQL1.png --->
[![MySQL](/images/MYSQL1.png)](#)
<!--- section image STOP from tools/include/images/MYSQL1.png --->


<!--- header START from tools/include/markdown/MYSQL1-header.md --->
MySQL 是世界上使用最广泛的开源数据库服务器之一。在 Web、云和企业应用中已受信任数十年。

<!--- header STOP from tools/include/markdown/MYSQL1-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/MYSQL1-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/MYSQL1-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://hub.docker.com/_/mysql)  

~~~ custombash
armbian-config --cmd MYSQL1
~~~


<!--- footer START from tools/include/markdown/MYSQL1-footer.md --->
=== "配置"

    数据库访问配置在首次安装时完成：

    - 创建 root 密码
    - 创建数据库
    - 创建普通用户
    - 创建普通用户密码

    - 数据库主机：`<your.IP>`

=== "目录"

    - 安装目录：`/armbian/mysql`
    - 数据卷挂载到：`/armbian/mysql/data`

=== "查看日志"

    ```sh
    docker logs -f mysql
    ```

<!--- footer STOP from tools/include/markdown/MYSQL1-footer.md --->


~~~ bash title="移除 MySQL:"
armbian-config --cmd MYSQL2
~~~


~~~ bash title="清除 MySQL 及数据文件夹:"
armbian-config --cmd MYSQL3
~~~



## Mariadb


Mariadb SQL 数据库服务器


<!--- section image START from tools/include/images/DAT001.png --->
[![Mariadb](/images/DAT001.png)](#)
<!--- section image STOP from tools/include/images/DAT001.png --->


<!--- header START from tools/include/markdown/DAT001-header.md --->
**MariaDB** 是一个快速的开源关系数据库服务器，由 MySQL 的原始创建者开发。它旨在与 MySQL 完全兼容，同时提供改进的性能、增强的安全性和附加功能。

MariaDB 支持广泛的存储引擎、高级 SQL 功能以及单节点和集群部署。它广泛用于 Web、云和

<!--- header STOP from tools/include/markdown/DAT001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/DAT001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/DAT001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://mariadb.org/documentation/)  

~~~ custombash
armbian-config --cmd DAT001
~~~


<!--- footer START from tools/include/markdown/DAT001-footer.md --->
=== "配置"

    数据库访问配置在首次安装时完成：
    - 创建 root 密码
    - 创建数据库
    - 创建普通用户
    - 创建普通用户密码

    - 数据库主机：`<your.IP>:3307`

=== "目录"

    - 安装目录：`/armbian/mariadb`
    - 站点配置目录：`/armbian/mariadb/config`

=== "查看日志"

    ```sh
    docker logs -f mariadb
    ```

<!--- footer STOP from tools/include/markdown/DAT001-footer.md --->


~~~ bash title="移除 Mariadb:"
armbian-config --cmd DAT002
~~~


~~~ bash title="清除 Mariadb 及数据文件夹:"
armbian-config --cmd DAT003
~~~



## phpMyAdmin


phpMyAdmin Web 界面管理器


<!--- section image START from tools/include/images/MYA001.png --->
[![phpMyAdmin](/images/MYA001.png)](#)
<!--- section image STOP from tools/include/images/MYA001.png --->

__Edit:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/MYA001-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/MYA001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://www.phpmyadmin.net/docs/)  

~~~ custombash
armbian-config --cmd MYA001
~~~


~~~ bash title="移除 phpMyAdmin:"
armbian-config --cmd MYA002
~~~


~~~ bash title="清除 phpMyAdmin 及数据文件夹:"
armbian-config --cmd MYA003
~~~



## PostgreSQL


PostgreSQL 安装


<!--- section image START from tools/include/images/PGSQL1.png --->
[![PostgreSQL](/images/PGSQL1.png)](#)
<!--- section image STOP from tools/include/images/PGSQL1.png --->


<!--- header START from tools/include/markdown/PGSQL1-header.md --->
PostgreSQL 是一个强大的开源对象关系数据库系统，以其健壮性、功能丰富性和可靠性而闻名。

它适合所有人使用，包括：

- 需要高级 SQL 支持和可扩展性的开发人员。
- 需要为关键任务应用程序提供可靠数据存储的系统管理员。
- 寻求高性能、符合标准的关系数据库的企业。

PostgreSQL 提供强大的 ACID 合规性、并发性、丰富的数据类型、全文搜索、JSON 支持以及通过存储过程和自定义函数实现的可扩展性。  
它在金融、政府和 Web 规模应用中受到全球信任。

得益于其经过验证的架构和开源性质，PostgreSQL 可以无缝融入各种规模的项目。

<!--- header STOP from tools/include/markdown/PGSQL1-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/PGSQL1-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/PGSQL1-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://www.postgresql.org/docs/)  

~~~ custombash
armbian-config --cmd PGSQL1
~~~


<!--- footer START from tools/include/markdown/PGSQL1-footer.md --->
=== "访问数据库"

    PostgreSQL 可通过端口 **5432** 访问：

    - 主机：`postgresql://<your.IP>:5432`
    - 默认用户：`armbian`
    - 默认密码：`armbian`
    - 默认数据库：`armbian`

=== "目录"

    - 数据目录：`/armbian/postgres/data`

=== "查看日志"

    ```sh
    docker logs -f postgres
    ```

<!--- footer STOP from tools/include/markdown/PGSQL1-footer.md --->


~~~ bash title="移除 PostgreSQL:"
armbian-config --cmd PGSQL2
~~~


~~~ bash title="清除 PostgreSQL 及数据文件夹:"
armbian-config --cmd PGSQL3
~~~



## Redis


Redis 安装


<!--- section image START from tools/include/images/REDIS1.png --->
[![Redis](/images/REDIS1.png)](#)
<!--- section image STOP from tools/include/images/REDIS1.png --->


<!--- header START from tools/include/markdown/REDIS1-header.md --->
Redis 是一个开源的内存数据结构存储，用作数据库、缓存和消息代理。  
它支持多种数据结构，如字符串、哈希、列表、集合和有序集合。

**主要功能：**
- 内存存储的极快性能
- 持久化选项（快照和 AOF）
- 发布/订阅消息功能
- 内置复制和高可用性
- 简单的 API 和广泛的客户端支持

Redis 广泛用于实时应用程序、缓存层、会话存储和跨行业和平台的轻量级队列。

<!--- header STOP from tools/include/markdown/REDIS1-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/REDIS1-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/REDIS1-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://redis.io/docs/)  

~~~ custombash
armbian-config --cmd REDIS1
~~~


<!--- footer START from tools/include/markdown/REDIS1-footer.md --->
=== "访问服务"

    Redis 服务器可通过端口 **6379** 访问：

    - 主机：`redis://<your.IP>:6379`

=== "目录"

    - 数据目录：`/armbian/redis/data`

=== "查看日志"

    ```sh
    docker logs -f redis
    ```

<!--- footer STOP from tools/include/markdown/REDIS1-footer.md --->


~~~ bash title="移除 Redis:"
armbian-config --cmd REDIS2
~~~


~~~ bash title="清除 Redis 及数据文件夹:"
armbian-config --cmd REDIS3
~~~


