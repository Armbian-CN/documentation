---
title: 网络配置
seo_title: "Armbian 网络配置：静态 IP、Wi-Fi 与 Netplan"
description: "使用 Netplan、systemd-networkd 和 NetworkManager 配置单板计算机的网络，包含静态 IP 地址与 DHCP 示例。"
---

# 网络配置 { #networking }

Armbian 使用 [**Netplan.io**](https://netplan.io/) 描述网络配置。Netplan 采用声明式方法配置 Linux 网络。
手动配置网络时，可以创建或编辑 Netplan 的 YAML 文件。语法请参阅 [Netplan 配置参考](https://netplan.readthedocs.io/en/stable/netplan-yaml/)。

从 24.05 版开始，**所有** Armbian 镜像都使用 Netplan 配置网络，包括 Debian 和 Ubuntu 的精简版、命令行版及桌面版。精简版与其他版本使用不同的网络后端。

## 精简版镜像 { #minimal-images }

!!! tip "Netplan 渲染器：networkd"

精简版使用占用资源较少的 `systemd-networkd` 后端，其他版本使用 NetworkManager。这个系统守护进程会检测并配置出现的网络设备，也可以创建虚拟网络设备。它适用于简单连接，也能处理复杂的网络配置。

### Armbian 默认配置 { #armbian-defaults }

所有以太网接口默认启用 DHCP，会自动从路由器获取 IP 地址。

[`/etc/netplan/10-dhcp-all-interfaces.yaml`](https://github.com/armbian/build/blob/main/extensions/network/config-networkd/netplan/10-dhcp-all-interfaces.yaml):

```yaml
network:
  version: 2
  renderer: networkd
  ethernets:
    all-eth-interfaces:
      match:
        name: "e*"
      dhcp4: yes
      dhcp6: yes
      ipv6-privacy: yes
```

### 配置示例 { #configuration-examples }

#### 设置静态 IP 地址 { #setting-a-fixed-ip-address }

Netplan 会按文件名顺序合并配置。默认文件 `/etc/netplan/10-dhcp-all-interfaces.yaml` 的匹配规则也可能命中要配置静态地址的接口。使用下方示例前，请将默认文件备份到 Netplan 配置目录之外，或调整其匹配规则以排除该接口。如果其他接口仍需使用 DHCP，请保留它们的 DHCP 配置。参见 [Netplan 配置合并规则](https://netplan.readthedocs.io/en/stable/structure-id/#general-structure)。

以下示例为 `eth0` 接口配置静态 IP 地址 `192.168.1.199`。请根据实际网络调整参数。


!!! question "如何查看设备的以太网接口？"

    运行以下命令：

    ```sh
    ip addr
    ```
    接口名通常类似 `eth0`、`enp4s3` 或 `lan`。

`/etc/netplan/20-static-ip.yaml`:

```yaml
network:
  version: 2
  renderer: networkd
  ethernets:
    eth0: # Change this to your ethernet interface
      addresses:
      - 192.168.1.199/24
      routes:
      - to: default
        via: 192.168.1.1
      nameservers:
       addresses:
         - 9.9.9.9
         - 1.1.1.1
```

另请参阅 [Netplan 文档](https://netplan.readthedocs.io/en/latest/using-static-ip-addresses/)。

#### 连接 Wi-Fi 网络 { #connecting-to-wifi-network }


!!! tip "建议为无线网络单独创建配置文件。"

创建以下文件：

`sudo nano /etc/netplan/30-wifis-dhcp.yaml`:

```yaml
network:
  version: 2
  renderer: networkd
  wifis:
    wlan0:
      dhcp4: true
      dhcp6: true
      access-points:
        "Your-SSID":
          password: "your-password"
```

将示例中的 `Your-SSID` 和 `your-password` 替换为无线网络名称和密码，将 `wlan0` 替换为系统实际使用的无线接口名。

!!! question "如何查看设备的 Wi-Fi 接口？"

    运行以下命令：

    ```sh
    iw dev | awk '$1=="Interface"{print $2}'
    ```
    接口名通常类似 `wlan0`、`wlo1` 或 `wlx12334c47dec3`。如果没有输出，内核可能不支持该无线设备或 USB 无线网卡。


另请参阅 [Netplan 文档](https://netplan.readthedocs.io/en/latest/examples/#how-to-configure-your-computer-to-connect-to-your-home-wi-fi-network)。

### 应用配置 { #applying-your-configuration }

网络配置写好后，先检查语法和连通性，再应用设置。

#### 设置文件权限 { #fix-file-permissions }

按照 [Netplan 文档](https://netplan.readthedocs.io/en/stable/security/)，应将配置文件的访问权限限制给 `root` 用户。

```bash
sudo chmod 600 /etc/netplan/*.yaml
```

#### 检查语法 { #test-syntax }

以下命令会试用网络配置。运行后请验证网络连通性，并在提示的时限内确认：

```bash
sudo netplan try
```
确认网络正常后，按提示按 Enter 保留配置，可以跳过下一步。如果未确认，Netplan 会尝试回退。若超时或取消，请核对配置是否确实恢复。参见 [Netplan try 文档](https://netplan.readthedocs.io/en/stable/netplan-try/)。

#### 应用网络配置 { #apply-the-configuration }

```bash
sudo netplan apply
```

## 命令行版和桌面版镜像 { #cli-and-desktop-images }

!!! tip "Netplan 渲染器：NetworkManager"

命令行版服务器镜像和桌面版镜像使用 NetworkManager 后端。配置方法与精简版的 `networkd` 类似。

### 设置静态 IP 地址 { #setting-a-fixed-ip-address_1 }

以下示例为 `eth0` 接口配置静态 IP 地址 `192.168.1.199`。请根据实际网络调整参数。

!!! question "如何查看设备的以太网接口？"

    运行以下命令：

    ```sh
    ip addr
    ```
    接口名通常类似 `eth0`、`enp4s3` 或 `lan`。

`/etc/netplan/20-static-ip.yaml`:

```yaml
network:
  version: 2
  renderer: NetworkManager # Different than 'networkd'
  ethernets:
    eth0: # Change this to your ethernet interface
      addresses:
      - 192.168.1.199/24
      routes:
      - to: default
        via: 192.168.1.1
      nameservers:
       addresses:
         - 9.9.9.9
         - 1.1.1.1
```

另请参阅 [Netplan 文档](https://netplan.readthedocs.io/en/latest/using-static-ip-addresses/)。

也可以直接使用 NetworkManager 的命令行工具或桌面图形界面：

```bash
nmtui-edit eth0
```
??? note "查看截图"
    ![在终端界面编辑网络连接](../images/edit-connection.png)

将 `eth0` 替换为实际的以太网接口名。

### 连接 Wi-Fi 网络 { #connecting-to-wifi-network_1 }

可以沿用[精简版镜像](#minimal-images)的无线网络配置方法，将 `renderer: networkd` 换成 `renderer: NetworkManager`。

也可以直接使用 NetworkManager 的命令行工具或桌面图形界面：

```bash
nmtui-connect SSID
```

??? note "查看截图"
    ![选择要连接的 Wi-Fi 网络](../images/wifi-connect.png)

使用 `nmtui-connect` 时，将命令中的 `SSID` 替换为无线网络名称。
