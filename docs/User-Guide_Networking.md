## 网络

Armbian 使用 [**Netplan.io**](https://netplan.io/) 来描述网络配置。Netplan 是一个使用声明式方法轻松配置 Linux 网络的实用程序。
如果您想手动配置网络，只需编辑和创建 Netplan yaml 文件即可（请参阅 [Netplan 文档](https://netplan.readthedocs.io/en/stable/netplan-yaml/) 中的 yaml 配置参考）。

自 24.05 版本发布以来，_Netplan_ 用于配置**所有** Armbian 镜像的网络，无论是 minimal、CLI 还是 desktop，Debian 还是 Ubuntu。但是，根据您是否选择 _minimal_ 镜像，网络后端是不同的。

## Minimal 镜像

!!! tip "Netplan renderer: networkd"

_Minimal_ 镜像使用 `systemd-networkd` 后端，与所有非 minimal 镜像中使用的 `Network-Manager` 相比，它具有**更小的占用空间**。`systemd-networkd` 是一个管理网络配置的系统守护进程。它检测并配置出现的网络设备；它还可以创建虚拟网络设备。此服务非常适合简单连接，但对于设置复杂的网络配置也很有用。

### Armbian 默认值

所有以太网接口都配置为 DHCP，并将自动从路由器接收 IP 地址。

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

### 配置示例

####  设置固定 IP 地址

创建额外的 .yaml 文件时，请确保删除默认文件（/etc/netplan/10-dhcp-all-interfaces.yaml），因为默认文件会覆盖。

以下示例为 `eth0` 接口配置静态 IP `192.168.1.199`。请根据需要进行调整。


!!! question "如何查找设备的以太网接口？"

    使用命令：

    ```sh
    ip addr
    ```
    通常是 `eth0`、`enp4s3` 或 `lan` 之类的名称。

`/etc/netplan/20-static-ip.yaml`:

```yaml
network:
  version: 2
  renderer: networkd
  ethernets:
    eth0: # 将此更改为您的以太网接口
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

另请参阅 [Netplan 文档](https://netplan.readthedocs.io/en/latest/using-static-ip-addresses/) 作为参考。

#### 连接到 WiFi 网络


!!! tip "建议为无线网络创建单独的配置文件。"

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

将 `SSID` 替换为您要连接的网络名称，将 `wlan0` 替换为系统上使用的 wifi 接口。

!!! question "如何查找设备的 WiFi 接口？"

    使用命令：

    ```sh
    iw dev | awk '$1=="Interface"{print $2}'
    ```
    通常是 `wlan0`、`wlo1` 或 `wlx12334c47dec3` 之类的名称。如果您得到空白响应，这意味着您的 WiFi 设备/适配器不受内核支持。


另请参阅 [Netplan 文档](https://netplan.readthedocs.io/en/latest/examples/#how-to-configure-your-computer-to-connect-to-your-home-wi-fi-network) 作为参考。

### 应用您的配置

配置完网络后，是时候测试语法并应用它了。

#### 修复文件权限

根据 [Netplan 文档](https://netplan.readthedocs.io/en/stable/security/)，权限必须限制为 `root` 用户。

```bash
sudo chmod 600 /etc/netplan/*.yaml
```

#### 测试语法

这将验证语法并测试您的设备是否可以连接

```bash
sudo netplan try
```
如果没有警告或错误，并且您按照建议按 ENTER，则将进行更改，可以跳过下一步 netplan apply。

#### 应用配置

```bash
sudo netplan apply
```

# CLI 和桌面镜像

!!! tip "Netplan renderer: Network Manager"

服务器 CLI 和桌面镜像使用 `Network-Manager` 后端。您可以使用与 minimal 镜像上使用的 `networkd` 后端类似的方法来配置网络。

### 设置固定 IP 地址

以下示例为 `eth0` 接口配置静态 IP `192.168.1.199`。请根据您的喜好调整示例。

!!! question "如何查找设备的以太网接口？"

    使用命令：

    ```sh
    ip addr
    ```
    通常是 `eth0`、`enp4s3` 或 `lan` 之类的名称。

`/etc/netplan/20-static-ip.yaml`:

```yaml
network:
  version: 2
  renderer: NetworkManager # 与 'networkd' 不同
  ethernets:
    eth0: # 将此更改为您的以太网接口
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

另请参阅 [Netplan 文档](https://netplan.readthedocs.io/en/latest/using-static-ip-addresses/) 作为参考。

或者，您也可以通过命令行或桌面上的 GUI 工具直接使用 Network-Manager：

```bash
nmtui-edit eth0
```
??? note "显示截图"
    ![](images/edit-connection.png)

将 `eth0` 替换为您的以太网接口名称。

### 连接到 WiFi 网络

要连接到无线网络，您可以使用与 [minimal 镜像上](#minimal-images) 使用的 `networkd` 相同的方法。只需确保将 `renderer: networkd` 替换为 `renderer: NetworkManager`。

或者，您也可以通过命令行或桌面上的 GUI 工具直接使用 Network-Manager：

```bash
nmtui-connect SSID
```

??? note "显示截图"
    ![](images/wifi-connect.png)

将 `SSID` 替换为您的无线网络名称。
