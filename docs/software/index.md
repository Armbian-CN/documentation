---
seo_title: "Armbian 软件：在单板计算机上安装应用和服务"
description: "使用 armbian-config 在运行 Armbian 的单板计算机上安装自托管应用和服务，包括媒体服务器、仪表板和 VPN 等。应用以 Docker 容器或原生软件包形式提供。"
---

# Armbian 软件应用 { #armbian-software }

适用于嵌入式系统的轻量、安全、经过优化的服务。

<a id="how-to-install-an-app"></a>

!!! info "如何安装应用"

    应用随已安装的系统运行。请先安装 Armbian 系统镜像，再在系统中安装应用。

    1. 为你的开发板[选择 Armbian 系统镜像](../getting-started/choosing-an-image.md)，并[写入 SD 卡](../getting-started/writing-the-image.md)。
    2. [启动开发板并登录](../getting-started/first-boot-and-login.md)。
    3. 运行 `armbian-config`。选择 **Software（软件）**，然后选择分类和应用。

    有关应用本身的用法，请查阅该应用的文档。各应用页面都提供了相应链接。

## 概览 { #overview }

通过 `armbian-config` 中的 **Armbian 软件应用**，可以快速部署各种**预配置的应用和高级服务**，包括诊断工具、媒体服务器、仪表板和容器编排平台。大部分服务以 **Docker 容器**提供，针对 Armbian 系统和受支持硬件进行了优化。部分服务支持**原生安装**，适合轻量或对性能要求较高的场景。

## 安装与维护 { #installation-maintenance }

各应用独立安装，便于部署和彻底卸载。主要功能如下。

- **一条命令即可安装**，并提供合理的默认配置。
- 卸载后**无残留文件或闲置容器**。
- 通过 Docker 网络和卷映射**隔离服务**。
- **支持手动和自动更新**，[包括刷新容器镜像](/config/updates/#docker-images)。
- 通过每天运行的 [CI 流水线](https://github.com/armbian/configng/actions/workflows/unit-tests.yml)测试软件定义，确保它们稳定可靠，并与系统的最新变更兼容。

配置经过简化，可**开箱即用**，减少手动操作和所需的技术知识。

## 安全与管理 { #security-and-management }

服务使用**专用 Docker 网桥**隔离应用流量，以提高安全性和性能。主要管理功能如下。

- 可选择自动重启和更新镜像。
- 通过 `journalctl` 或 Docker 日志查看运行记录。
- 支持干净回退，便于故障排除。
- 支持加密卷和 HTTPS 反向代理。

这些功能适用于**原型验证**和**长期部署**。少数服务需要访问底层硬件或使用高级网络特性，可能需要直接使用宿主机网络。

## 硬件支持 { #hardware-support }

| 架构 | 支持程度 | 说明 |
|--------------|----------------|-------|
| <span style="background-color:#d0ebff; color:#003865; padding:3px 6px; border-radius:4px; font-size:90%;">x86_64</span>       | ✅ 完整支持 | 适用于服务器和迷你电脑 |
| <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>        | ✅ 完整支持 | 适用于服务器和单板计算机 |
| <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span>        | ⚠️ 部分支持 | 受上游容器支持范围限制 |
| <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>      | ⚠️ 部分支持 | 实验性支持，生态仍在发展 |

安装时可能会针对具体硬件进行调优，以获得更好的性能。

## 适用场景 { #why-use-it }

- **一键部署**常用的容器化应用。
- 由 Armbian 社区筛选、测试并维护，**注重安全性**。
- **安装干净、卸载方便**，减少系统残留和依赖冲突。
- 针对 **Armbian 支持的硬件**优化配置。
- **资源开销小**，适合嵌入式、无显示器和远程系统。
- **便于维护**，集成更新和监控工具。
- **可联网提供服务**，支持反向代理和网桥。
