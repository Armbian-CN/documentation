---
title: 登录后的配置
seo_title: "安装 Armbian 后的初始配置"
description: "使用 armbian-config 配置新安装系统的语言、键盘、SSH、升级和网络，并安装预配置的软件。"
---
# 登录后的配置 { #first-steps }

将 Armbian 安装到设备硬盘之前或之后，都可以按需调整系统。你可以先设置键盘布局、时区等基本选项，方便日后重新使用这张 SD 卡。也可以继续[调整系统或硬件配置](../config/index.md)，或[安装预配置的应用和服务](../software/index.md)。

这些操作通常通过 [`armbian-config`](../config/index.md) 完成。需要深入了解操作系统的任务，参见[高级配置](../user-guide/advanced-configuration.md)。


## 系统配置 { #configuration }

常见操作包括：

- 设置默认语言和键盘布局。
- 启用或禁用 root 登录、SSH，或两者一起配置。
- 管理和配置系统及固件升级。
- 配置网络。


## 软件应用 { #software-titles }

可以安装针对 Armbian 优化的软件。以下是常见分类：

- 桌面环境（Desktops）：安装桌面环境。
- 网络工具（Netconfig）：网络配置与诊断工具。
- 开发工具（DevTools）：软件开发工具。
- Benchy：系统基准测试与诊断。
- 容器（Containers）：容器与虚拟机。
- 影音媒体（Media）：媒体服务器与编辑工具。
- 管理工具（Management）：远程管理工具。


<!-- TODO:
      * first customize: armbian-config, install software -> show some examples
      * ...
      * then deploy to one or all systems to get the same installation with armbian-install (reboot and check if everything works)
      * how to test if everything is working well?
 -->

---

**上一篇：** [首次启动与登录](first-boot-and-login.md)

**下一篇：** [安装到内部存储](install-to-internal-storage.md)

返回[入门指南](index.md)概览。
