---
seo_title: "armbian-config：单板计算机配置工具"
description: "使用每个 Armbian 镜像预装的 armbian-config，以交互或脚本方式配置网络、内核、存储、用户和软件。"
---

# Armbian Config { #armbian-config }

**Armbian Config**（`armbian-config`）是一款轻量的配置工具，支持**交互操作与脚本调用**，可自动执行 Armbian 系统的常见设置和维护任务。它预装在每个 Armbian 镜像中，便于在单板计算机上完成初始配置，无需手动编辑配置文件。

## 功能 { #what-it-can-do }

- **初始配置与个性化**：主机名、时区、区域设置、键盘、用户和登录提示（MOTD）。
- **网络**：Wi-Fi、VPN、静态 IP，以及网桥等高级配置。
- **内核和固件**：选择、切换和管理内核、内核头文件、设备树覆盖层和固件。
- **硬件功能**：启用和管理板型专用选项。
- **存储**：安装到内部存储、配置 ZFS、NFS、只读根文件系统等。
- **软件**：以沙箱方式安装第三方应用和服务，更新系统和底层发行版。
- **桌面环境**：安装 XFCE、GNOME、KDE Plasma、MATE、Cinnamon 等桌面环境，并管理安装档位。

## 快速开始 { #quick-start }

打开本机终端或通过 SSH 连接，运行：

~~~ bash
armbian-config
~~~

菜单中的每个操作也支持以**非交互方式**执行，用于脚本和自动化：

~~~ bash
armbian-config --cmd <ID>        # run a menu command
armbian-config --api <helper>    # call a module helper directly
~~~

## 兼容性 { #compatibility }

Armbian Config 针对 [Armbian Linux](https://www.armbian.com) 优化。理论上也可在使用 systemd 且兼容 APT 的系统上运行，包括 Linux Mint、Elementary OS、Kali Linux、MX Linux、Parrot OS、Proxmox 和 Raspberry Pi OS。项目会持续在当前版本的 Debian 和 Ubuntu 上运行自动化测试。

<details><summary>在其他发行版上安装</summary>

~~~ bash
wget -qO - https://apt.armbian.com/armbian.key | gpg --dearmor | \
sudo tee /usr/share/keyrings/armbian.gpg > /dev/null
cat << EOF | sudo tee /etc/apt/sources.list.d/armbian-config.sources > /dev/null
Types: deb
URIs: https://github.armbian.com/configng
Suites: stable
Components: main
Signed-By: /usr/share/keyrings/armbian.gpg
EOF
sudo apt update
sudo apt -y install armbian-config
~~~
</details>

## 参与贡献 { #contribute }

欢迎为 Armbian Config 新增功能、软件条目或配置模块，参见[贡献指南](/contribute/armbian-config/)。请让改动保持模块化、易于维护，方便审查和合并。

## 源代码 { #sources }

<https://github.com/armbian/configng>
