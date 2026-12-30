---
title: "WireGuard"
seo_title: "在 Armbian 上安装 WireGuard"
description: "在 Armbian 上安装和运行 WireGuard。配置 WireGuard VPN 服务端或客户端。适用于 ARM64 和 x86 单板计算机。"
image: /images/WRG001.png
category: "VPN"
comments: true
---
# WireGuard


<!--- section image START from tools/include/images/WRG001.png --->
![WireGuard](/images/WRG001.png){ .app-logo }
<!--- section image STOP from tools/include/images/WRG001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://docs.linuxserver.io/images/docker-wireguard/#server-mode) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:51820`


<!--- header START from tools/include/markdown/WRG001-header.md --->
WireGuard 是一款轻量、快速的现代 VPN，采用现代密码技术，设计目标包括简化 IPsec 的使用和提供比 OpenVPN 更好的性能。它是通用 VPN，适合从嵌入式接口到超级计算机等多种场景。它最初面向 Linux 内核发布，现在支持 Windows、macOS、BSD、iOS 和 Android 等平台，以安全、易用和配置简洁著称。
<!--- header STOP from tools/include/markdown/WRG001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → VPN → WireGuard**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://docs.linuxserver.io/images/docker-wireguard/#server-mode)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd WRG001
~~~


<!--- footer START from tools/include/markdown/WRG001-footer.md --->
=== "服务端"

    1. 运行 `armbian-config --api module_wireguard server`。

    2. 按提示输入逗号分隔的对等端名称，例如 laptop,phone,router。

    3. 对等端配置文件将写入下列路径。

        ```
        /armbian/wireguard/config/wg_confs/peer_laptop.conf
        ```
    4. 在移动端扫描二维码，或将 `.conf` 文件传到客户端系统。

    5. 使用该配置连接客户端。

=== "客户端"

    1. 运行 `armbian-config --api module_wireguard client`。

    2. 按提示编辑或粘贴有效的 WireGuard 配置。

    3. 按以下格式提供客户端配置。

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

    4. 配置将保存到以下位置。

        ```
        /armbian/wireguard/config/wg_confs/client.conf
        ```

    5. 按提示输入要通过 VPN 路由的本地局域网子网，例如 `10.0.10.0/24,192.168.0.0/16`。

    6. 系统会启动 VPN 容器并生成相应的路由规则。

    7. 启动时由 systemd 服务自动恢复路由。

=== "从互联网访问服务端"

    在路由器上打开或通过 NAT 转发 UDP 51820 端口。
    
=== "目录"

    - 安装目录 `/armbian/wireguard`
    - 站点配置目录 `/armbian/wireguard/config`

=== "查看日志"

    ```sh
    docker logs -f wireguard
    ```
<!--- footer STOP from tools/include/markdown/WRG001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_wireguard install` |
| WireGuard VPN 客户端 | `armbian-config --api module_wireguard client` |
| WireGuard VPN 服务端 | `armbian-config --api module_wireguard server` |
| 移除 WireGuard | `armbian-config --api module_wireguard remove` |
| 彻底清除 WireGuard及数据目录 | `armbian-config --api module_wireguard purge` |
| 生成 WireGuard VPN 客户端二维码 | `armbian-config --api module_wireguard qrcode` |
| 查看状态 | `armbian-config --api module_wireguard status` |
| 查看帮助 | `armbian-config --api module_wireguard help` |

---

_本应用归入 Armbian [虚拟专用网络工具](/software/vpn/) 分类。_
