---
title: "Proxmox VE"
seo_title: "在 Armbian 上安装 Proxmox VE"
description: "在 Armbian 上安装和运行 Proxmox VE。部署保留 Armbian 内核的虚拟化平台。适用于 ARM64 和 x86 单板计算机。"
image: /images/PVE001.png
category: "Management"
comments: true
---
# Proxmox VE


<!--- section image START from tools/include/images/PVE001.png --->
![Proxmox VE](/images/PVE001.png){ .app-logo }
<!--- section image STOP from tools/include/images/PVE001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · :material-book-open-variant:{ title="文档" } [文档](https://pve.proxmox.com/wiki/Install_Proxmox_VE_on_Debian_13_Trixie) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8006`


<!--- header START from tools/include/markdown/PVE001-header.md --->
[Proxmox VE](https://www.proxmox.com/en/proxmox-virtual-environment) 是一个开源服务器虚拟化平台，可在统一的网页界面运行 **KVM 虚拟机**和 **LXC 容器**。它集成计算、存储和软件定义网络工具，可通过浏览器管理整台主机或一个集群。

此模块在 **amd64 或 arm64** 的 **Debian 13（trixie）** 上，通过官方 *no-subscription* 仓库安装 Proxmox VE 9，并**保留正在运行的 Armbian 内核**。

*主要功能*

- **KVM 虚拟机**。通过支持 KVM 的 Armbian 内核运行硬件加速的虚拟机。
- **LXC 容器**。在虚拟机之外运行轻量、快速的系统容器。
- **网页管理**。在 `https://<ip>:8006` 管理来宾系统、存储、备份及网络。
- **ZFS 存储**。通过 DKMS 针对 Armbian 内核构建并安装 ZFS，可创建用于虚拟机和容器存储的 ZFS 池及数据集。
- **保留内核**。安装无需依赖内核的 `pve-manager`，因此会保留现有的 Armbian 内核和 DTB。上游的元软件包为 `proxmox-ve`。
- **无需订阅**。使用公开的 `pve-no-subscription` 仓库。

---

可将 Armbian 开发板用作轻量虚拟化主机，并继续使用原有内核及其硬件支持。

<!--- header STOP from tools/include/markdown/PVE001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Management → Proxmox VE**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://pve.proxmox.com/wiki/Install_Proxmox_VE_on_Debian_13_Trixie)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd PVE001
~~~


<!--- footer START from tools/include/markdown/PVE001-footer.md --->
=== "访问网页界面"

    - 用户名 `root`，密码为系统的 root 密码。

    官方文档 <https://pve.proxmox.com/pve-docs/>。

=== "在 Armbian 内核上运行"

    此安装方式使用开发板的 Armbian 内核。


    - 正在运行的内核须支持 KVM（`/dev/kvm`）及容器所需的 cgroup 和命名空间，才能运行 KVM 虚拟机和 LXC 容器。
      上述架构上的 Armbian 内核通常提供这些功能。

    - 此模块通过 DKMS 针对 Armbian 内核构建并**安装 ZFS**，安装后即可使用 ZFS 存储池。
      将 **根文件系统**放在 ZFS 上引导启动超出此模块的范围。


=== "系统要求"

    - **amd64** 或 **arm64** 的 **Armbian Trixie**（Debian 13），安装器会检查。
    - **建议**在 `/etc/hosts` 中将主机名解析到非回环 IP，例如下面所示。


        ```
        192.168.1.50   pve.local pve
        ```

        如果主机名只能解析到回环地址（`127.x` 或 IPv6 `::1`），安装器会发出警告，并允许继续。
        修正 `/etc/hosts` 前，网页界面或集群功能可能无法使用。


=== "目录"

    - 配置目录 `/etc/pve`
    - 集群数据 `/var/lib/pve-cluster`

<!--- footer STOP from tools/include/markdown/PVE001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_proxmox install` |
| 移除 Proxmox VE | `armbian-config --api module_proxmox remove` |
| 彻底清除 Proxmox VE 及集群数据 | `armbian-config --api module_proxmox purge` |
| 查看状态 | `armbian-config --api module_proxmox status` |
| 查看帮助 | `armbian-config --api module_proxmox help` |

---

_本应用归入 Armbian [远程文件与系统管理工具](/software/management/) 分类。_
