---
title: 入门指南
seo_title: "Armbian 入门：写入镜像、启动与更新"
description: "了解如何在单板计算机上运行 Armbian，包括选择和写入镜像、首次启动和登录、安装以及更新系统。"
---
# Armbian 入门指南 { #armbian-getting-started-guide }

开始之前，请准备：

- 符合开发板厂商要求的电源。 <!-- TODO: link to power issues -->
- 可靠的 SD 卡，至少达到 Class 10 和 A1 等级。参见[如何选择 SD 卡](sd-cards.md)。

还需要一台已有操作系统的电脑，以及 SD 卡写入工具。推荐使用官方的 **[Armbian Imager](https://imager.armbian.com/)**。

![Armbian Imager 操作流程](../images/armbian-imager-ani.gif)

Armbian Imager 是一款轻量的原生写入工具。你可以用它选择并下载镜像后直接写入，也可以写入已下载的镜像。

!!! warning

    据上游文档估计，超过 95% 的启动和稳定性问题与 **SD 卡**或**电源**有关。请选择可靠的高速卡并在使用前验证。参见[**选择 SD 卡**](sd-cards.md)，了解 A1/A2 等级、选购建议、假卡辨别，以及如何用 F3 或 H2testw 测试。


!!! tip "新用户"

    可以结合下面的视频教程学习。

    <iframe width="607" height="342" src="https://www.youtube.com/embed/hFrdyLc4g50" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

    视频录制时间较早，界面和本站目前的内容可能有所不同。遇到差异时，请对照下列步骤。


## 操作步骤 { #the-steps }

可以按顺序完成各步骤，也可以直接跳到所需小节。

1. **[选择镜像](choosing-an-image.md)**：选择 Debian 或 Ubuntu、镜像类型和内核分支。
2. **[写入镜像](writing-the-image.md)**：使用 Armbian Imager 写入 SD 卡，或直接写入 eMMC、UFS 或 SPI 存储。
3. **[首次启动与登录](first-boot-and-login.md)**：开机，设置 root 密码，创建用户并连接网络。
4. **[登录后的配置](first-steps.md)**：使用 `armbian-config` 配置系统并安装预配置的软件。
5. **[安装到内部存储](install-to-internal-storage.md)**：用 `armbian-install` 将系统从 SD 卡迁移到内部存储。
6. **[更新系统](updating.md)**：使用 `armbian-upgrade` 更新系统软件包，使用 `armbian-install` 更新引导加载程序。
7. **[遇到问题怎么办](troubleshooting.md)**：了解如何排查故障、报告缺陷。

请从**[选择镜像](choosing-an-image.md)**开始。

如果手边还没有开发板，可以[先在 QEMU 中试用镜像](/build-framework/testing-with-qemu/)，确认能启动后再写入设备。
