---
title: Armbian 与 Debian、Ubuntu
description: "在单板计算机上比较 Armbian、Debian 和 Ubuntu，了解 Armbian 如何在熟悉的用户空间之上提供按板型优化的内核、可直接写入的镜像、armbian-config 和每日实机测试。"
---

# Armbian 与 Debian、Ubuntu { #armbian-vs-debian-ubuntu }

> **Armbian 扩展了 Debian 和 Ubuntu 对嵌入式硬件的支持**，在熟悉的用户空间之上提供开发板支持、内核、引导加载程序和性能调优。

**简而言之：** Armbian 以 Debian 和 Ubuntu 为基础，将它们带到更多嵌入式设备上。在笔记本、服务器或云虚拟机上，可以直接使用 Debian 或 Ubuntu。在 **ARM 或 RISC-V 单板计算机（SBC）**上，Armbian 保留熟悉的用户空间，并为特定板型提供通用发行版往往缺少的内核优化、引导加载程序、设备树和可直接写入的镜像。面向开发板的内核是项目的重点，会持续在实际硬件上验证。

!!! tip "熟悉的发行版与针对板型的支持"
    可以把 Armbian 理解为由内核工程师维护的 Debian 或 Ubuntu 镜像。你可以沿用 Debian 或 Ubuntu 和 `apt`，并获得针对单板计算机的硬件支持、预设优化与工具。下载时可以选择镜像所基于的发行版。

## 对比概览 { #at-a-glance }

| | **Debian** | **Ubuntu** | **Armbian** |
| --- | --- | --- | --- |
| 用户空间与软件包管理 | Debian，`apt` | Ubuntu，`apt` | 可选 **Debian 或 Ubuntu**，均使用 `apt` |
| 主要使用场景 | 服务器、桌面、x86 及官方 ARM 移植版 | 云、桌面、x86 及认证的 ARM 设备 | **以单板计算机为主**，覆盖[约 400 款 ARM/RISC-V 开发板](https://www.armbian.com/download/)，提供服务器版、桌面版，以及 [x86-64](https://www.armbian.com/uefi-x86/)/[arm64](https://www.armbian.com/uefi-arm64/) 云端 UEFI 镜像 |
| 板型内核 | 通用内核，在单板计算机上往往不可用或缺少加速 | 通用内核，仅为少数板型提供官方镜像 | [按板型系列优化的内核](../status/package-repository.md#kernel-families)，`current` 跟随 Linux LTS，另有 `vendor`、`legacy` 和 `edge` |
| Wi-Fi 和蓝牙驱动 | 主线内核提供的驱动 | 主线内核和少量补充驱动 | 将大量主线之外的驱动编入内核，[可直接使用](../status/wifi-performance.md)，无需 DKMS |
| 引导加载程序、设备树及开发板适配 | 自行适配 | 自行适配 | 为受支持板型提供和维护，具体见[支持等级](/contribute/board-support-rules/) |
| 板型专用镜像 | 很少提供 | 仅适用于选定板型 | 压缩镜像可直接写入，并在[首次启动时自动扩展](../index.md#key-features) |
| 单板计算机预设优化 | 无 | 无 | [zram 日志压缩、I/O 调度和交换空间调优、DVFS，以及以读取为主的根文件系统](../index.md#key-features) |
| 硬件和软件配置向导 | 标准工具 | 标准工具 | 菜单式 [`armbian-config`](../config/index.md) 工具 |
| 持续硬件验证 | 无逐板测试 | 无逐板测试 | [每晚运行自动化实机测试](../status/board-tests.md)，覆盖升级、重启、性能、DVFS 和网络 |
| 构建自定义镜像 | `debootstrap` 或自行制作 | 自行制作 | [完整构建框架](https://github.com/armbian/build)，支持混合构建，可在 Docker 中运行 |
| 各发行版覆盖较少的硬件 | 不支持 | 不支持 | 为部分少见硬件提供支持 |
| 下载方式 | 社区镜像站 | 社区镜像站 | 覆盖中国大陆的[全球镜像网络](../status/mirrors.md)，提供多镜像种子下载 |
| 费用 | 免费 | 免费，另有商业服务 Ubuntu Pro | **对所有用户免费** |

## 为什么在单板计算机上使用 Armbian？ { #why-armbian-on-an-sbc }

### 沿用熟悉的发行版 { #keep-the-distribution-you-already-know }

Armbian 镜像采用轻量、标准的 Debian 或 Ubuntu 用户空间和熟悉的 `apt` 软件包管理器。系统不依赖专有底座，也没有厂商锁定，可以沿用已有脚本、软件包和使用习惯。参见[主要特性](../index.md#key-features)。

### 以内核为核心 { #kernel-first-by-design }

通用发行版往往把内核作为通用软件包提供。多数单板计算机没有可直接使用的主线镜像，即使有通用内核，也可能无法使用加速器、网络、视频或外设。Armbian 对[多个内核系列](../status/package-repository.md#kernel-families)独立开发和维护，提供长期支持，并负责相应的引导加载程序、设备树和板级补丁。可按板型在 **vendor、current、edge 和 legacy** 间选择，见[选择镜像](choosing-an-image.md#vendor-current-edge-or-legacy)。用户空间沿用标准 Debian 或 Ubuntu。

### 无线设备和网络支持 { #wireless-and-networking-that-just-work }

原版 Debian 或 Ubuntu 内核不支持部分单板计算机和 USB 外设上的 **Wi-Fi 与蓝牙**芯片，通常需要查找主线之外的驱动，并在每次更新内核后通过 DKMS 重新构建。Armbian 将多种无线驱动直接编入内核，随内核版本移植维护，并在实际硬件上验证，参见 [Wi-Fi 性能](../status/wifi-performance.md)。内核还保留了 netfilter/NAT、桥接、VLAN、IP 隧道和策略路由等网络功能，便于用开发板搭建路由器、网关或 VPN 端点。

### 为单板计算机和闪存调优 { #optimized-before-you-even-log-in }

镜像紧凑，**首次启动时会扩展到启动介质的可用空间**。系统用压缩的 zram 保存 `/var/log` 并定期回写，zswap 的内存额度对应一半可用内存。系统还对 I/O 调度器和日志功能作了调优，运行时尽量减少对根文件系统的写入。完整说明见[主要特性](../index.md#key-features)。

### 通过一个工具配置设备 { #configuration-made-for-embedded-in-one-tool }

菜单式工具 [`armbian-config`](../config/index.md) 可以配置内核、存储、网络、访问权限、地区和语言，也可以一键[安装软件](../software/index.md)。该工具[每天运行单元测试](https://github.com/armbian/configng/actions/workflows/maintenance-unit-tests.yml)。

### 持续进行实机验证 { #continuously-validated-on-real-hardware }

通用发行版往往不对较少见的单板计算机逐板测试。Armbian 使用[专用自动化测试设备](../status/board-tests.md)，每晚测试系统升级、重启、硬件性能、DVFS 和网络吞吐量，并发布[最新通过或失败结果](../status/board-tests.md)及实际硬件上的 [Wi-Fi 性能](../status/wifi-performance.md)测试结果。

### 维护人员和支持规则 { #backed-by-people-and-rules }

官方稳定版本会经过测试，并由[各板型的维护人员](https://www.armbian.com/authors)维护。[开发板支持规则](/contribute/board-support-rules/)规定了标准支持与社区维护的区别。不少第三方也使用 Armbian 镜像作为构建基础。

### 从使用镜像到构建镜像 { #grow-from-user-to-builder }

官方镜像所用的[构建框架](https://github.com/armbian/build)也可以用来为你的开发板或产品制作配置完整的镜像。框架支持在 Docker 中并行构建，适用于制造商、集成商和 CI 自动化。

### 全球下载 { #delivered-everywhere }

[全球镜像网络](../status/mirrors.md)覆盖中国大陆，方便不同地区下载镜像和更新。镜像也提供种子，可同时从多个镜像站下载，减少单一服务器限速造成的影响。

### 面向云环境的 UEFI 镜像 { #not-just-sbcs-cloud-optimized-uefi-images }

Armbian 也提供适用于 **x86-64 和 arm64 的通用 UEFI 镜像**，沿用轻量的 Debian 或 Ubuntu 用户空间。项目自己的云端和构建基础设施也使用这些镜像，包括托管在 [netcup](https://www.netcup.de/) 的 x86-64 和 arm64 云服务器。UEFI 镜像和开发板镜像使用同一套[夜间硬件测试流程](../status/board-tests.md)。

## 如何选择？ { #when-each-one-is-the-right-choice }

- 如果你希望在熟悉的 Debian 或 Ubuntu 用户空间上使用优化后的内核、调校、[`armbian-config`](../config/index.md) 和持续实机测试，可以选择 Armbian：
    - **ARM 或 RISC-V 单板计算机**，尤其适用于比较少见的板型。
    - **x86-64 和 arm64 设备**，包括笔记本、桌面、服务器和云虚拟机。通用 UEFI 镜像也采用优化后的内核与设置，有助于减少系统开销。
- 如果明确需要直接使用原版发行版，或需要 Armbian 没有提供的发行版功能，可以直接选择 Debian 或 Ubuntu。

初次使用？请继续阅读[入门指南](index.md)和[选择镜像](choosing-an-image.md)，也可以直接前往[下载页](https://www.armbian.com/download/)。
