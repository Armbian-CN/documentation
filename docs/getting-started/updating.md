---
title: 更新 Armbian 系统
description: "使用 armbian-upgrade 更新 Armbian 软件包，使用 armbian-install 更新引导加载程序，并了解如何冻结内核和固件软件包。"
---
# 更新系统 { #keeping-the-system-up-to-date }

操作系统的软件包与引导加载程序需要分别更新。


## 更新 Armbian 软件包 { #update-the-armbian-os }

要更新基础操作系统，请运行：

    armbian-upgrade

`armbian-upgrade` 封装了 APT 的更新流程：刷新软件包列表、升级已安装的软件包、清理缓存，并移除不再需要的依赖（先执行 `apt-get update && apt-get upgrade`，再执行 `apt-get clean` 和 `apt-get autoremove`）。它会自动通过 `sudo` 提权，可以由普通用户启动。

**如果 SD 卡较旧、读写较慢，或系统负载较高，更新可能需要较长时间。**

在桌面版中，也可以使用图形工具更新软件包。

可以冻结 Armbian 的内核和固件软件包，在更新其他软件包时保留它们的版本，以免内核更新导致功能回退。要开启或关闭冻结，请在 [armbian-config](../config/index.md) 中查找以下选项：

    Enable Armbian kernel/firmware upgrades / Disable Armbian kernel upgrades



如果本次更新升级了内核，下次登录时会提示重启。

<!-- TODO: maybe move this to advanced? Definitely not for novice users -->

!!! danger "升级 Debian 或 Ubuntu 大版本"

    Debian 或 Ubuntu 发布新的主要版本后，建议从新的 Armbian 镜像开始。跨版本升级（`dist-upgrade`）主要由底层 Debian 或 Ubuntu 用户空间处理。[armbian-config](../config/index.md) 提供的 `Distribution upgrades` 功能属于实验性质。

    Armbian 未测试用户空间的跨版本升级，也不为这一过程中的故障提供支持。


## 更新引导加载程序 { #update-the-boot-loader }

引导加载程序应单独更新。

先按上一节更新所有软件包，再运行：

```bash
sudo armbian-install
```

然后选择：

    Install/Update the bootloader on SD/eMMC

---

**上一篇：** [安装到内部存储](install-to-internal-storage.md)

**下一篇：** [遇到问题怎么办](troubleshooting.md)

返回[入门指南](index.md)概览。
