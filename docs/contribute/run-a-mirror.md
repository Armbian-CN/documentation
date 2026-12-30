---
seo_title: "运行 Armbian 镜像站：rsync 同步与注册"
description: "了解如何提供 Armbian 镜像服务，包括配置 HTTPS 主机、通过 rsync 同步镜像和软件包，以及将服务器登记到重定向网络。"
---
# 运行镜像站 { #run-a-mirror }

Armbian 通过重定向服务和社区镜像站网络提供下载。如果你能托管镜像站，可按以下步骤操作。状态页列出了[当前镜像站和系统工作原理](/status/mirrors/)。

## 1. 配置 HTTP(S) 主机 { #1-set-up-an-https-host }

镜像站必须能通过 HTTPS 访问，也接受纯 HTTP。开始同步前，先将一个主机名指向该服务器。

## 2. 使用 `rsync` 同步 { #2-sync-with-rsync }

从官方模块拉取你打算提供的内容，并通过 cron 每 **2–4 小时**执行一次。

| 内容 | 命令 | 所需空间 |
|---------|---------|---------------:|
| 当前镜像 | `rsync -av rsync://rsync.armbian.com/dl` | 556G |
| 软件包 | `rsync -av rsync://rsync.armbian.com/apt` | 84G |
| 归档镜像 | `rsync -av rsync://rsync.armbian.com/archive` | 1.9T |
| 更早的镜像 | `rsync -av rsync://rsync.armbian.com/oldarchive` | 5.4T |

## 3. 登记镜像站 { #3-tell-us-about-it }

服务器运行后，请通过[联系表单](https://www.armbian.com/contact/)联系我们，以便将其加入官方重定向服务。

感谢你帮助全球用户快速、可靠地下载 Armbian。
