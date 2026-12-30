---
seo_title: "快速了解 Armbian Linux：宗旨与特点"
description: "了解 Armbian Linux 的宗旨、挑战和主要特点，以及为 100 多种 ARM 单板计算机优化的 Debian 和 Ubuntu 镜像。"
---

# 快速了解 { #quick-facts }

## 什么是 Armbian Linux { #what-is-armbian-linux }

Armbian Linux 为基于 ARM 的单板计算机（SBC）提供经过优化的 Debian 和 Ubuntu Linux 镜像。许多性能出色的小型计算平台可以作为 Raspberry Pi 的替代选择。Armbian 的使命是提供统一、可信的系统，让数十款缺少操作系统支持的 ARM 单板计算机都能可靠运行。

## 面临的挑战 { #challenges }

### 与 Raspbian 的开发规模不同 { #armbian-is-the-opposite-of-raspbian }

Raspbian 有数十名贡献者专注于一种单板计算机平台。Armbian 有十余名贡献者，要覆盖分布在 30 个平台上的 100 多种单板计算机。

### 平衡开发与支持 { #balancing-development-and-support }

项目资源有限，Armbian 开发者必须专注于维护 [Armbian 构建平台](https://github.com/armbian/build)这项核心任务。许多支持依赖社区成员相互帮助。Armbian 提供多种[易用功能](https://github.com/armbian/config)，主要面向有一定经验的用户。如果使用单板计算机时遇到较大困难，可以先在 Raspberry Pi 上熟悉 Raspbian Linux。

### 新的单板计算机不断上市 { #more-sbcs-continuously-coming-to-market }

单板计算机和电视盒子厂商不断设计并推出新产品。许多厂商对软件投入较少，依赖 Armbian 等社区项目弥补这一缺口。

## 主要特点 { #benefits }

### 简单 { #simple }

提供 Bash 或 Zsh，以及标准 Debian 或 Ubuntu 工具。常用和专用功能可以通过简洁的菜单工具使用。支持通过串口、HDMI 或 VGA，以及 SSH 登录。

### 轻量 { #light }

无臃肿软件或间谍软件，各类专用工具均可选装。适合新手和专业用户。

### 体积优化 { #optimized }

发布镜像会按实际数据量压缩，基础体积约为 1 GB，适合写入 SD 卡。容量充足的卡更合适。SD 卡的设计用途有限，后续安装和运行应用可能显著缩短卡的使用寿命。

### 运行快速 { #fast }

Armbian 在内核和用户空间针对开发板进行了优化，包括调整 DVFS、在内存中缓存日志和浏览器配置、调优交换空间使用，以及延迟提交清理变更。系统运行时写入很少，在许多开发板的大多数使用场景中提供出色的 Linux 性能。

### 安全 { #secure }

默认安全水平与原版 Debian 或 Ubuntu 相当，并可通过配置工具进一步加固，适合作为工业或家用环境的起点。社区专业人员会定期检查系统，每个官方稳定构建都会经过充分测试。这些镜像也可直接作为第三方构建的基础。

### 维护与支持 { #supported }

提供长期更新、安全修复、文档与用户支持。

### 专业积累 { #smart }

团队了解开发板与操作系统的工作原理，也了解如何改进硬件设计以提高运行效果，并参与开发板设计。团队自 20 世纪 90 年代初接触 Linux，自 2013 年起专注 ARM 开发板。

### 开放 { #open }

提供开源构建脚本，并参与开发、维护和分发 [30 多种 ARM 和 ARM64 Linux 内核](https://www.armbian.com/kernel/)。构建与软件开发工具支持完全并行运行，也可在 Docker 中运行。
