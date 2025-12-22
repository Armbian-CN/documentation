---
comments: true
---

# 虚拟专用网络工具

## WireGuard


WireGuard VPN 服务器


<!--- section image START from tools/include/images/WRG001.png --->
[![WireGuard](/images/WRG001.png)](#)
<!--- section image STOP from tools/include/images/WRG001.png --->


<!--- header START from tools/include/markdown/WRG001-header.md --->
WireGuard is an extremely simple yet fast and modern VPN that utilizes state-of-the-art cryptography. It aims to be faster, simpler, leaner, and more useful than IPsec, while avoiding the massive headache. It intends to be considerably more performant than OpenVPN. WireGuard is designed as a general purpose VPN for running on embedded interfaces and super computers alike, fit for many different circumstances. Initially released for the Linux kernel, it is now cross-platform (Windows, macOS, BSD, iOS, Android) and widely deployable. Regarded as the most secure, easiest to use, and simplest VPN solution in the industry.
<!--- header STOP from tools/include/markdown/WRG001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/WRG001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/WRG001-header.md)  
__Status:__ Enabled  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://docs.linuxserver.io/images/docker-wireguard/#server-mode)  

~~~ custombash
armbian-config --cmd WRG001
~~~


<!--- footer START from tools/include/markdown/WRG001-footer.md --->
=== "服务器"

    1. 启动 `armbian-config --cmd WRG001`。

    2. 当提示时，输入以逗号分隔的对等体名称列表 (e.g., laptop,phone,router).

    3. 对等体配置文件将创建在

        ```
        /armbian/wireguard/config/wg_confs/peer_laptop.conf
        ```
    4. 扫描二维码（用于移动设备）或将 .conf 传输到您的客户端系统。

    5. 使用配置连接客户端。

=== "客户端"

    1. Launch `armbian-config --cmd WRG002`.

    2. 系统将要求您编辑或粘贴有效的 WireGuard 配置。

    3. 以以下格式提供客户端配置：

    ```sh
    [Interface]
    Address = 10.13.13.2/32
    PrivateKey = <your-private-key>
    DNS = 1.1.1.1

    [Peer]
    PublicKey = <server-public-key>
    Endpoint = your.server.com:51820
    AllowedIPs = 0.0.0.0/0
    PersistentKeepalive = 25
    ```

    4. 配置将保存到：

        ```
        /armbian/wireguard/config/wg_confs/client.conf
        ```

    5. 当提示时，输入您希望通过 VPN 路由的本地 LAN 子网 (e.g., `10.0.10.0/24,192.168.0.0/16`).

    6. VPN 容器将启动，路由规则将相应生成。

    7. 路由将通过 systemd 服务在启动时自动恢复。

=== "从互联网访问服务器"

    记住在路由器上通过 NAT 打开/转发端口 51820 (UDP)。
    
=== "目录"

    - 安装目录： `/armbian/wireguard`
    - 站点配置目录： `/armbian/wireguard/config`

=== "查看日志"

    ```sh
    docker logs -f wireguard
    ```
<!--- footer STOP from tools/include/markdown/WRG001-footer.md --->


~~~ bash title="WireGuard VPN 客户端："
armbian-config --cmd WRG002
~~~


~~~ bash title="移除 WireGuard:"
armbian-config --cmd WRG003
~~~


~~~ bash title="WireGuard VPN 服务器客户端二维码："
armbian-config --cmd WRG004
~~~


~~~ bash title="清除 WireGuard 及数据文件夹:"
armbian-config --cmd WRG005
~~~






## ZeroTier


ZeroTier 通过您自己的全球私有网络连接设备。


<!--- section image START from tools/include/images/ZTR001.png --->
[![ZeroTier](/images/ZTR001.png)](#)
<!--- section image STOP from tools/include/images/ZTR001.png --->

__Edit:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/ZTR001-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/ZTR001-header.md)  
__Status:__ Stable  

~~~ custombash
armbian-config --cmd ZTR001
~~~

