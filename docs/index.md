---
title: Armbian：面向 ARM 单板计算机的 Linux
description: "Armbian 是基于 Debian 和 Ubuntu 的轻量 Linux，面向 ARM 和 RISC-V 单板计算机。文档涵盖安装、配置及自行构建镜像。"
image: /images/armbian-logo.png
---

# Armbian OS

## 前言 { #preface }

欢迎阅读 Armbian Linux 官方文档。Armbian 是针对单板计算机（SBC）优化的基础操作系统，并提供功能丰富的构建框架。


### 如何阅读这份文档？ { #how-is-the-documentation-structured }

通过页面侧栏和顶部导航，可以直接进入所需的主题。

如果你是 **Armbian 新用户**，请先阅读本简介和[入门指南](getting-started/index.md)，了解如何查找板型资源、启动系统并完成初始配置。

有经验的用户可以阅读[高级配置](user-guide/advanced-configuration.md)，了解如何手动配置系统和网络、在首次启动时自动配置设备，以及如何用 [Armbian 构建框架](/build-framework/)制作自定义镜像。手动配置无需通过 [`armbian-config`](config/index.md) 操作。

如果遇到问题，请查阅[故障排除与恢复](user-guide/troubleshooting.md)。

<!-- TODO: Changelog, Relases, Model, FAQ appendixes -->


### 在哪里获取更多帮助？ { #where-to-find-additional-help }

如果这里没有找到答案，请访问 [Armbian 论坛](https://forum.armbian.com/)。你的反馈也能帮助我们改进文档。


### 如何报告文档问题？ { #how-to-report-a-problem-in-this-documentation }

发现文档有误时，可以[提交问题](https://github.com/armbian/documentation/issues)，也可以按照[项目说明](https://github.com/armbian/documentation/blob/main/README.md)提出修改。


## 什么是 Armbian？ { #what-is-armbian }

> **Armbian 扩展了 Debian 和 Ubuntu 对嵌入式硬件的支持**，在熟悉的用户空间之上提供开发板支持、内核、引导加载程序和性能调优。参见 [Armbian 与 Debian、Ubuntu](getting-started/armbian-vs-debian-and-ubuntu.md)。

Armbian 旨在为单板计算机提供经过优化的**基础操作系统**，兼顾轻量的硬件支持、熟悉的 Debian 系用户空间和功能丰富的构建框架，可用于工业和家庭场景。

Armbian 以 Debian GNU/Linux 和 Ubuntu Linux 为基础制作可下载、可部署的镜像。我们为各板型构建针对性优化的内核，并提供可定制的框架来构建、调整和配置这些镜像。这套框架是项目的核心。

![Armbian 的组成](images/whatisarmbian.png)

### 主要特性 { #key-features }

普通用户可以直接下载镜像，在单板计算机上部署运行。有经验的用户、制造商和服务商也可以为自己的开发板或产品制作完整配置的定制镜像。

主要特点包括：

- 使用轻量、标准的 **Debian** 或 **Ubuntu** 用户空间和熟悉的 APT 软件包管理器。
- 独立开发和维护内核，提供**长期支持**。
- 提供功能丰富的[构建框架](https://github.com/armbian/build)，可通过混合构建方式快速组装完整操作系统。
- 通过内置的 [armbian-config](config/index.md) 配置硬件和操作系统，并安装软件。
- 支持一些缺少其他系统支持的少见硬件。
- 以稳定版本和滚动版本提供更新与系统镜像。
- 提供覆盖中国大陆的全球下载基础设施。
- 以构建基础设施支持 CI 自动化。
- 每天在重点硬件平台运行自动化压力测试和升级测试。
- 与嵌入式 Linux 生态保持紧密联系。

???+ note "其他功能与性能优化"

    - 镜像经过高度压缩，首次启动时自动扩展到启动介质的可用空间。
    - 预装 Bash、Zsh 等常用系统工具。
    - 支持通过串口、HDMI/VGA 或 SSH 登录。
    - 自定义登录提示（MOTD）会汇总重要信息。
    - `/var/log` 位于压缩设备上（zram、LZO），log2ram 每天以及关机时将日志写入磁盘。
    - 压缩交换缓存（zswap）的内存额度对应一半可用内存。
    - `/tmp` 挂载为 `tmpfs`，也可以按需压缩。
    - 桌面镜像启用了浏览器配置文件的内存缓存。
    - 优化了 I/O 调度器，详见 `/etc/init.d/armhwinfo`。
    - 启用日志数据回写，详见 `/etc/fstab`。
    - 以太网中断使用专用 CPU 核心。


### 与其他方案对比 { #comparison }

<!-- TODO: where to??? -->

下表把 Armbian 和两类方案放在一起比较：

- **下游**：开发板或 SoC 厂商为自有硬件发布的系统。
- **上游**：主线 Linux 和 U-Boot，以及只采用主线的发行版。

表中列出三类方案的典型做法。Armbian 的相关陈述附有证据链接，无法一概而论的做法标为「因厂商而异」。

| | Armbian | 下游 | 上游 |
| -------- | -------- | -------- | -------- |
| 硬件维护人员 | [按板型指定](https://armbian.com/authors) | 厂商维护自己的硬件 | [按子系统指定](https://github.com/torvalds/linux/blob/master/MAINTAINERS) |
| 构建框架 | 从源代码[构建完整操作系统](https://github.com/armbian/build) | 厂商为自己的硬件提供构建框架 | 提供内核和引导加载程序 |
| 维护方式 | 模块化并经过审查，`armbian-config` [每天运行单元测试](https://github.com/armbian/configng/actions/workflows/maintenance-unit-tests.yml) | 因厂商而异 | 在公开邮件列表审查 |
| 用户空间 | 基于 Debian 或 Ubuntu，包含 Armbian 软件包和配置 | 厂商自己的镜像 | 发行版默认用户空间 |
| 支持声明 | 标准支持要求有具名维护者，社区维护标为没有主动监督，详见[开发板支持规则](/contribute/board-support-rules/) | 因厂商而异 | 按 [`MAINTAINERS`](https://github.com/torvalds/linux/blob/master/MAINTAINERS) 条目说明 |


## 支持哪些硬件？ { #which-hardware-is-supported }

Armbian 为许多单板计算机分发稳定镜像。各板型的维护和支持程度取决于维护人手、厂商协作等因素，可以按以下等级查看：

[白金支持](https://armbian.com/boards?support=platinum){ .md-button .md-button--primary }

至少有一人持续维护并提供支持。

[标准支持](https://armbian.com/boards?support=standard){ .md-button }

整体支持良好，但持续支持没有保障。

[社区维护](https://armbian.com/boards?support=community){ .md-button }

大多数板型的镜像可以运行。Armbian 不跟踪其状态，因此无法提供保证。

标为「支持」或「维护」意味着该单板计算机的软件成熟度较高，并有具名维护者。受生态复杂程度和厂商协作影响，3D、视频引擎（VE）和 I²C 等特定功能仍可能不可用。

更多详情请参阅[开发板支持规则](/contribute/board-support-rules/)。


## 在哪里下载镜像和查看源代码？ { #where-to-find-images-and-sources }

[Armbian 主站](https://www.armbian.com/)提供镜像下载、各板型的支持状态，以及指向论坛和本文档的入口。

项目源代码按模块存放在 [GitHub](https://github.com/armbian) 的多个仓库中，供开发者和协助测试的用户使用。


## 如何参与贡献？ { #how-can-you-contribute }

如果你想参与项目，请阅读[贡献指南](/contribute/)。
