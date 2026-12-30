---
title: 遇到问题怎么办
seo_title: "Armbian 首次启动故障排查"
description: "遇到 Armbian 入门步骤失败时，了解如何使用 armbian-debug 收集日志、查阅故障排除与恢复指南，以及报告缺陷。"
---
# 遇到问题怎么办 { #if-something-goes-wrong }

如果入门指南中的某一步失败，请先阅读[故障排除与恢复](../user-guide/troubleshooting.md)。

## 收集调试信息 { #collecting-debug-information }

在[论坛](https://forum.armbian.com/)发帖、提交缺陷报告或在聊天中求助时，维护者通常需要调试日志。可以用 Armbian 自带的工具一次收集所需信息：

```bash
sudo armbian-debug
```

工具会收集内核环形缓冲区（`dmesg`）、硬件监控日志、板型和用户空间标识、已安装的 Armbian 和内核软件包、已加载的模块、安装日志及当前系统状态，然后将报告上传到 `paste.armbian.com` 并显示链接。请将链接发到要求提供调试信息的地方。报告会在离开开发板前遮蔽 IPv4 地址。

- 以 `root` 运行。需要时，工具会通过 `sudo` 重新运行。
- 在终端运行时会短暂倒计时。**按任意键可在屏幕上显示报告，取消上传。** 开发板离线时，可以自行复制报告。上传失败时，工具也会显示报告。
- 非交互运行时（例如通过管道），工具只输出报告，不会上传。

!!! note "`armbian-debug: command not found`"
    较旧镜像如果没有 `armbian-debug`，可用 `sudo armbianmonitor -u` 收集同样的日志。在较新镜像中，该命令仍可用，并会调用 `armbian-debug`。

<!--
      * community / search forum || how to get help
      * FAQ (maybe feature is not developed)
-->

## 如何报告缺陷 { #how-to-report-bugs }

如果确认遇到了缺陷，请填写[缺陷报告表](https://armbian.com/bugs/)，按照不同问题类型的要求收集信息并提交到相应位置。缺少基本诊断信息的报告可能无法处理。

---

**上一篇：** [更新系统](updating.md)

返回[入门指南](index.md)概览。
