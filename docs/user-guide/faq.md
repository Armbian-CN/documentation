---
seo_title: "Armbian 常见问题：开发板、镜像与支持"
description: "了解什么是 Armbian、为什么没有通用镜像，以及 WIP、CSC、EOS 等支持状态的含义。"
---

# 常见问题 { #frequently-asked-questions }

## 什么是 Armbian？ { #what-is-armbian }

Armbian 是面向单板计算机（SBC）优化的轻量 Linux 发行版，为多种 ARM 设备提供可靠、标准化的 Debian 或 Ubuntu 环境。参见 [Armbian 与 Debian、Ubuntu](../getting-started/armbian-vs-debian-and-ubuntu.md)。

除预构建镜像外，Armbian 还提供[构建框架](https://github.com/armbian/build)，可按需选择内核版本、桌面环境和其他系统组件。

## 为什么没有通用镜像？ { #why-no-universal-image }

x86 设备借助 BIOS 或 UEFI 提供标准化启动接口，多数单板计算机的实现则各不相同。ARM ServerReady 和 SystemReady 认证推动了标准化，但采用范围有限，许多厂商的预算和工程资源只够实现基本启动功能。

厂商通常会派生自己的 U-Boot 分支，只做让开发板启动所需的改动。

## 为什么 Armbian 需要帮助？ { #why-does-armbian-need-help }

适配和维护多种定制硬件需要大量时间、基础设施与专业经验，投入与商业软件开发相似，却没有许可收入。Armbian 支持众多 ARM 板型，厂商协助和用户贡献通常有限，项目团队需要负责硬件适配、补丁、测试和后续维护，费用多由自己承担。

团队还要维护论坛、文档和用户支持。项目由约 10 至 15 名志愿者利用业余时间维持。部分项目重新打包和发布成果，核心维护仍由 Armbian 团队承担。

也有商业机构使用项目成果，但有时只贡献少量表层改动。项目资源有限，欢迎大家支持 Armbian 的维护和发展。

## 为什么有些功能后来无法使用？ { #why-things-stop-working }

厂商软件往往依赖固定的厂商 LTS 内核和定制的 U-Boot 分支，可能没有长期上游维护，也可能未公开源代码。

Armbian 跟踪主线内核并为其贡献代码，以获得新功能和安全改进。如果驱动没有合入上游或未正确移植，某些硬件功能可能无法使用，也可能在更新后失效。

开发重点是成熟度和稳定性足以日常使用的 **current** 分支。**edge** 跟踪更新的上游内核，有时包括候选发布版，仅适用于开发或尝鲜。它更容易发生功能回退，不适合生产环境。

受资源限制，Armbian 优先验证基本功能和集成情况，无法逐板验证所有功能。一些已知问题可能需要数月甚至数年才能解决。

## 如何收集支持请求所需的日志？ { #how-do-i-collect-logs-for-a-support-request }

在有问题的开发板上运行 **`sudo armbian-debug`**。工具会收集内核日志、硬件和软件包信息及当前系统状态，遮蔽 IPv4 地址，将报告上传至 `paste.armbian.com` 并输出链接。请在求助的位置提供该链接。也可以在终端倒计时期间按键查看报告而不上传。参见[收集调试信息](../getting-started/troubleshooting.md#collecting-debug-information)。较旧镜像可以使用 `armbianmonitor -u`。

## WIP、EOS 和 CSC 分别是什么？ { #what-do-wip-eos-csc-mean }

这些缩写表示[开发板支持状态](https://docs.armbian.com/User-Guide_Board-Support-Rules)：

- **.conf**（Official Configuration，官方配置）：由 Armbian 团队支持，具体按厂商参与、稳定性和维护资源划入**标准支持**或**白金支持**。
- **WIP**（Work In Progress，开发中）：处于早期开发阶段，不适合生产环境。
- **CSC**（Community Supported Configuration，社区支持配置）：由社区维护。
- **EOS**（End of Support，支持终止）：停止更新和维护。

## 不懂技术也能帮忙吗？ { #can-i-help-without-tech-skills }

可以。维护基础设施、运营论坛、回答用户问题、管理合作和筹款，都需要社区支持。

<https://www.armbian.com/contact/>

你可以参与文档、论坛管理、翻译、联络、筹款或宣传，让开发者有更多时间投入开发。

## 为什么不支持旧版操作系统？ { #why-no-support-for-old-os }

Armbian 的资源有限。继续支持 Ubuntu Focal 或 Debian Buster 等可能已缺少上游维护的版本，会挤占用于维护当前版本的资源。

项目重点支持 [Debian](https://www.debian.org/releases/stable/) 和 [Ubuntu](https://wiki.ubuntu.com/Releases) 的最新稳定版。

## 为什么不支持电视盒子？ { #why-no-support-for-tv-boxes }

少数厂商提供原理图、上游支持和技术协助。多数电视盒子缺少文档，可能不经通知便更换硬件，还会使用闭源引导加载程序。

这类设备的 Armbian 镜像几乎都来自非官方社区移植。设备虽多，持续维护的成本却很高，愿意长期承担维护的人较少，因此小团队难以提供持续支持。

## 我的开发板会获得支持吗？ { #will-my-board-be-supported }

能否获得官方支持取决于文档是否齐全、SoC 厂商是否公开必要信息、能否获取测试设备，以及是否有愿意维护的人。最后一项尤其重要。

厂商与 Armbian 合作会显著增加获得支持的机会。

## 哪些 Wi-Fi 设备可以直接使用？ { #which-wifi-works-right-away }

Wi-Fi 兼容性取决于 Linux 内核的驱动支持。使用 Intel、Atheros 或 Realtek 芯片的适配器通常更容易直接使用。

性能及兼容性详情见：
<https://docs.armbian.com/WifiPerformance/>

供电限制、USB 或 PCI 的兼容性差异和驱动成熟度，都可能影响不同板型上的结果。

## 为什么列表中没有我要的镜像？ { #why-is-my-image-not-listed }

无法为所有板型维护所有内核、用户空间和桌面组合。项目为各板型提供[选定的默认镜像组合](https://github.com/armbian/os/blob/main/userpatches/targets-release-standard-support.yaml)。

有一定经验的用户可以按照 [Armbian 构建框架指南](https://docs.armbian.com/build-framework/getting-started/)制作所需的自定义镜像。

如果很多用户需要某种配置，项目可能调整构建目标。

## 可以更新到新的 Armbian 版本吗？ { #can-i-upgrade-to-a-new-armbian-release }

可以。运行 `armbian-upgrade` 会通过 APT 刷新软件包列表、升级已安装的软件包、清理缓存并移除不再需要的依赖（先执行 `apt-get update && apt-get upgrade`，再执行 `apt-get clean` 和 `apt-get autoremove`）。普通用户可以执行，它会自动通过 `sudo` 提权。Armbian 的固件、内核、板级支持包（BSP）和底层发行版的软件包都会升级到可用版本。如果冻结了 Armbian 固件升级，内核、U-Boot 和固件软件包会保留当前版本，参见[固件升级](../config/updates.md)。

## 可以跨版本升级用户空间吗，例如 Bookworm → Trixie 或 Noble → Resolute？ { #can-i-upgrade-my-userspace-flavor-like-bookworm-trixie-or-noble-resolute }

Debian 或 Ubuntu 的大版本升级不在 Armbian 支持范围内，升级遇到问题时项目无法提供协助。

[armbian-config](https://docs.armbian.com/config/updates/#stable-distro-upgrade) 提供试验性的跨版本升级选项，按现状提供，不承诺支持。

请留意以下两点：

- 跨版本升级通常会更新全部系统软件包，其中绝大部分来自上游 Debian 或 Ubuntu。
- 此过程不涉及 Armbian 固件、内核和 U-Boot，因此通常较少影响硬件支持。

如果打算尝试，请先完整备份系统，以便升级失败时恢复。
