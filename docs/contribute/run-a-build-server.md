---
seo_title: "为 Armbian 提供构建服务器：CI 运行器硬件"
description: "Armbian 正在寻找可托管 CI 运行器的构建服务器，至少需要 16 核和 64 GB 内存，理想配置为 32 核和 128 GB 内存。了解提供设备的方式和设备用途。"
---
# 运行构建服务器 { #run-a-build-server }

![Armbian 构建服务器](../images/build-server.png)

Armbian 的每个镜像、内核和 U-Boot 软件包都由项目的构建服务器集群编译。
你可以[查看集群现状](../status/build-machinery.md)，包括服务器、线程数、内存和每台机器托管的运行器数量。

集群大部分由 **Armbian 自有硬件和租用的算力组成，由项目经费支付**。另有一部分机器由企业和个人提供托管。

**现有容量仍然不足。**
Armbian 每多支持一款开发板，构建需求就会增加，而项目现有资源难以满足社区需求。
构建队列影响修复送达用户的速度，目前排队时间偏长。

因此，我们正在寻求帮助。
每多一台由社区托管的服务器，项目就能减少采购或租用算力的成本，并缩短构建等待时间。

## 硬件要求 { #what-we-are-looking-for }

| | 最低配置 | 理想配置 |
|:--|:--|:--|
| CPU | 16 核 | **32 核** |
| 内存 | 64 GB | **128 GB** |
| 存储 | 512 GB | **1 TB** |
| 上传带宽 | 50 Mbit/s | **1 Gbit/s** |

`x86-64` 和 `arm64` 都能使用。集群已有相当一部分设备采用 ARM 架构。

这类服务器可**同时托管多个运行器**，每个运行器都需使用存储空间保存各自的源码、构建缓存和输出。
存储速度与容量同样重要。内核构建的 I/O 负载较高，请使用 NVMe 固态盘。

带宽主要看上传速度。
每个构建完成的内核、软件包和镜像都要传到构建产物缓存。上行速度较慢会使运行器在构建结束后仍被长时间占用。

## 服务器用途 { #what-it-will-be-used-for }

服务器将作为一个或多个**自托管 GitHub 运行器**加入集群，处理流水线任务，包括编译内核和 U-Boot、构建根文件系统以及组装镜像。
服务器仅用于这些任务。

## 如何提供服务器 { #how-to-offer-one }

在机器上安装**最新的 Ubuntu LTS**，与集群其余机器保持一致，然后为 `root` 授权项目的密钥。

```bash
mkdir -p /root/.ssh
curl -fsSL https://github.com/igorpecovnik.keys >> /root/.ssh/authorized_keys
chmod 700 /root/.ssh
chmod 600 /root/.ssh/authorized_keys
```

通过[联系表单](https://www.armbian.com/contact/)告知我们机器地址、配置和所在位置。
后续工作由我们负责。

托管贡献将与集群中的其他服务器一起列在[构建基础设施页面](../status/build-machinery.md)上。

感谢你帮助 Armbian 持续构建。
