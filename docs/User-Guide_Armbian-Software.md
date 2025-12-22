# Armbian Software

轻量级、安全且优化的嵌入式系统服务

## 概述

**Armbian Software**，可通过 `armbian-config` 实用程序访问，使您能够快速部署各种**预配置应用程序和高级服务**——从诊断工具和媒体服务器到仪表板和容器编排平台。大多数服务作为** Docker 容器**提供，专门针对 Armbian OS 和支持的硬件进行了优化，而一部分可作为**本机安装**用于轻量级或性能关键设置。

## 安装和维护

每次安装都是隔离的，并考虑了**干净的设置和拆除**。主要功能包括：

- **一键安装**，具有合理的默认值  
- 卸载后**没有残留文件或悬空容器**  
- 通过 Docker 网络和卷映射实现**服务隔离**  
- **支持手动和自动更新**，[包括容器镜像刷新](/User-Guide_Armbian-Config/System/#docker-images)
- 每日测试的 [CI 管道](https://github.com/armbian/configng/actions/workflows/unit-tests.yml) 确保软件定义保持可靠并与最新系统更改兼容  

所有配置都经过简化，可以**开箱即用**，减少手动干预或深度技术知识的需求。

## 安全和管理

每个服务都在**专用 Docker 网络桥接**上运行，隔离应用程序流量以提高**安全性和性能**。主要管理优势包括：

- 可选的自动重启和镜像更新  
- 与 `journalctl` 或 Docker 日志的本机日志集成  
- 干净的回滚和轻松故障排除  
- 支持加密卷和 HTTPS 反向代理

这些功能使平台适合**原型设计**和**长期部署**。但是，一些特定服务——通常需要低级硬件访问或高级网络功能的服务——可能仍需要在主机网络上直接运行，而不是在隔离的 Docker 桥接内运行。

## 硬件支持

| 架构 | 支持级别 | 说明 |
|--------------|----------------|-------|
| <span style="background-color:#d0ebff; color:#003865; padding:3px 6px; border-radius:4px; font-size:90%;">x86_64</span>       | ✅ 完整         | 适合服务器、迷你 PC |
| <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>        | ✅ 完整         | 适合服务器和 SBC |
| <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span>        | ⚠️ 部分      | 受上游容器支持限制 |
| <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>      | ⚠️ 部分      | 实验性，不断增长的生态系统 |

安装可能包括针对最佳性能的硬件特定调整。

## 为什么使用它

- 🚀 **一键部署**流行的容器化应用程序  
- 🔒 **精选、测试和安全**的软件，由 Armbian 社区维护  
- 🔁 **干净的安装和轻松移除**——没有系统混乱或依赖地狱  
- 📦 **针对 Armbian 支持的硬件进行了优化**，具有微调配置  
- ⚙️ **最小开销**，适合嵌入式、无头或远程系统  
- 🛠️ **易于维护**，具有集成的更新和监控工具  
- 🌐 **互联网就绪服务**，包括反向代理和网络桥接
