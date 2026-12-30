---
title: "Redis"
seo_title: "在 Armbian 上安装 Redis"
description: "在 Armbian 上安装和运行 Redis。部署可用作数据库、缓存和消息代理的内存数据存储。适用于 ARM64 和 x86 单板计算机。"
image: /images/REDIS1.png
category: "Database"
comments: true
---
# Redis


<!--- section image START from tools/include/images/REDIS1.png --->
![Redis](/images/REDIS1.png){ .app-logo }
<!--- section image STOP from tools/include/images/REDIS1.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://redis.io/docs/) · :material-lan-connect:{ title="访问端口" } `redis://<your.IP>:6379`


<!--- header START from tools/include/markdown/REDIS1-header.md --->
Redis 是开源的内存数据结构存储，可用作数据库、缓存和消息代理。
它支持字符串、哈希、列表、集合和有序集合等数据结构。

**主要功能**
- 使用内存存储，提供很高的访问速度
- 支持快照和 AOF 持久化
- 支持发布与订阅消息
- 内置复制和高可用机制
- API 简明，客户端支持广泛

Redis 广泛用于实时应用、缓存层、会话存储和轻量级队列。

<!--- header STOP from tools/include/markdown/REDIS1-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Database → Redis**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://redis.io/docs/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd REDIS1
~~~


<!--- footer START from tools/include/markdown/REDIS1-footer.md --->
=== "目录"

    - 数据目录 `/armbian/redis/data`

=== "查看日志"

    ```sh
    docker logs -f redis
    ```

<!--- footer STOP from tools/include/markdown/REDIS1-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_redis install` |
| 移除 Redis | `armbian-config --api module_redis remove` |
| 彻底清除 Redis 及数据目录 | `armbian-config --api module_redis purge` |
| 查看状态 | `armbian-config --api module_redis status` |
| 查看帮助 | `armbian-config --api module_redis help` |

---

_本应用归入 Armbian [SQL 数据库服务器与网页管理工具](/software/database/) 分类。_
