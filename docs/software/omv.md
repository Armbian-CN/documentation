---
title: "OMV"
seo_title: "在 Armbian 上安装 OMV"
description: "在 Armbian 上安装和运行 OMV。部署基于 Debian 的 OpenMediaVault 网络附加存储。适用于 ARM64 和 x86 单板计算机。"
image: /images/OMV001.png
category: "Media"
comments: true
---
# OMV


<!--- section image START from tools/include/images/OMV001.png --->
![OMV](/images/OMV001.png){ .app-logo }
<!--- section image STOP from tools/include/images/OMV001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">amd64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">i386</span> · :material-book-open-variant:{ title="文档" } [文档](https://docs.openmediavault.org/en/stable/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:80`


<!--- header START from tools/include/markdown/OMV001-header.md --->
OpenMediaVault（OMV）是基于 Debian Linux 的开源网络附加存储（NAS）系统。它提供易用的网页界面管理存储设备与网络服务，适合家庭、小型办公室，以及需要可定制、高效 NAS 的进阶用户。

OMV 支持 EXT4、XFS、BTRFS 等文件系统，以及软件 RAID、定时备份、用户和组管理。它支持 SMB/CIFS（Windows 文件共享）、NFS、FTP 和 SSH 等常用协议，便于跨平台访问文件。

OpenMediaVault 采用模块化设计，可通过插件添加 Docker 支持、媒体服务器、云同步工具和 BitTorrent 客户端等功能。系统注重稳定性与易用性，定期更新，并由社区协助开发和排查问题。

可在专用服务器、Raspberry Pi 或虚拟化环境上使用 OMV，搭建自定义 NAS。

**警告**。此安装方式仅适用于基于 Debian（bookworm）的 Armbian 镜像。
<!--- header STOP from tools/include/markdown/OMV001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Media → OMV**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://docs.openmediavault.org/en/stable/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd OMV001
~~~


<!--- footer START from tools/include/markdown/OMV001-footer.md --->
=== "访问网页界面"

    - 用户名为 admin，密码为 openmediavault。首次登录后请修改密码。

=== "目录"

    - 默认配置目录 `/etc/openmediavault/`
    - 共享文件夹基础路径 `/srv/dev-disk-by-.../`
    - 插件的数据目录因服务而异，例如 Docker、SMB。

=== "使用方式"

    - 使用网页界面配置存储、用户、服务和插件。
    - 创建共享文件夹，并启用 SMB 或 NFS 以通过网络访问文件。
    - 在仪表板查看系统状态、性能和日志。

=== "插件和扩展"

    OpenMediaVault 支持多种社区插件。

    - 通过 `openmediavault-compose` 或 `omv-extras` 支持 Docker
    - 媒体服务器，例如 Plex、Jellyfin
    - 备份工具，例如 rsync、USB 备份
    - 云同步，例如 Rclone

    启用 OMV-Extras 后，通过网页界面安装插件。

=== "查看日志"

    ```sh
    journalctl -u openmediavault-engined
    tail -f /var/log/syslog
    ```

<!--- footer STOP from tools/include/markdown/OMV001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_omv install` |
| 移除 OpenMediaVault | `armbian-config --api module_omv remove` |
| 查看状态 | `armbian-config --api module_omv status` |
| 查看帮助 | `armbian-config --api module_omv help` |

---

_本应用归入 Armbian [媒体服务器、整理与编辑工具](/software/media/) 分类。_
