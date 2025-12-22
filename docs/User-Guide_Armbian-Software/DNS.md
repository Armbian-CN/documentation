---
comments: true
---

# 全网广告拦截服务器

## AdGuardHome


AdGuardHome DNS 黑洞


<!--- section image START from tools/include/images/ADG001.png --->
[![AdGuardHome](/images/ADG001.png)](#)
<!--- section image STOP from tools/include/images/ADG001.png --->


<!--- header START from tools/include/markdown/ADG001-header.md --->
AdGuard Home 是一个全网软件，作为 DNS 服务器和广告拦截器。它在 DNS 级别拦截广告、跟踪器和恶意网站，这意味着它会过滤连接到网络的所有设备的内容。它还提供其他功能，如家长控制、日志记录和隐私保护。本质上，它充当设备和互联网之间的网关，在不需要的内容到达设备之前就将其拦截。

<!--- header STOP from tools/include/markdown/ADG001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/ADG001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/ADG001-header.md)  
__Status:__ Stable  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://github.com/AdguardTeam/AdGuardHome/wiki)  

~~~ custombash
armbian-config --cmd ADG001
~~~


<!--- footer START from tools/include/markdown/ADG001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **3000** 访问：

    - URL: `https://<your.IP>:3000`
    - 用户名/密码：admin / 首次 Web 界面登录时生成

=== "目录"

    - 安装目录：`/armbian/adguardhome/`
    - 配置目录：`/armbian/adguardhome/confdir`
    - 工作目录：`/armbian/adguardhome/workdir`

=== "使用方法"

    - 安装此服务的服务器会自动切换到此 DNS
    - 在您的桌面 PC 上，将此服务器的 IP 地址设置为 DNS
    - 全网范围：在路由器的 DNS 上设置此服务器的 IP 地址

=== "黑白名单"

    网络上有许多网站提供 AdGuard Home 的阻止列表和白名单。当您想要比标准安装提供更多拦截时，可以使用它们。以下是一些示例：

    - [WaLLy3K 的大阻止列表集合](https://firebog.net/)
    - [Phishing Army 阻止列表](https://phishing.army/)
    - [anudeepND 的白名单集合](https://github.com/anudeepND/whitelist)

=== "查看日志"

    ```sh
    docker logs -f adguardhome
    ```

<!--- footer STOP from tools/include/markdown/ADG001-footer.md --->


~~~ bash title="移除 AdGuardHome:"
armbian-config --cmd ADG002
~~~


~~~ bash title="清除 AdGuardHome 及数据文件夹:"
armbian-config --cmd ADG003
~~~





## Pi-hole


Pi-hole DNS 广告拦截器，支持 Unbound


<!--- section image START from tools/include/images/PIH001.png --->
[![Pi-hole](/images/PIH001.png)](#)
<!--- section image STOP from tools/include/images/PIH001.png --->


<!--- header START from tools/include/markdown/PIH001-header.md --->
**Pi-hole** 是一个全网广告拦截器，作为 DNS（域名系统）黑洞。它拦截对已知广告服务器、跟踪器和恶意域名的连接，覆盖网络中的所有设备，无需任何浏览器扩展或客户端软件。

## Pi-hole 说明

- **基于 DNS 的过滤**
Pi-hole 拦截网络上设备发出的 DNS 查询。当请求域名时，Pi-hole 会对照一组阻止列表进行检查。如果域名已知用于提供广告或跟踪用户活动，Pi-hole 会阻止该请求，防止不需要的内容加载。

- **可自定义的阻止列表**
您可以从各种社区维护的阻止列表中选择或添加自己的列表。这些列表包含与广告、跟踪器、恶意软件或其他不需要内容相关的域名。

- **全网保护**
一旦 Pi-hole 配置为网络的 DNS 服务器，所有设备（智能手机、笔记本电脑、智能电视和 IoT 设备）都会自动受到保护。单个设备上不需要额外的配置或软件。

- **内置递归 DNS（Unbound）**
为了增强隐私和完全控制 DNS 解析，在 Pi-hole 安装期间默认安装并启用 [Unbound](#unbound)。Unbound 作为本地递归 DNS 解析器，直接从权威 DNS 服务器获取响应，而不是依赖上游提供商。这最大限度地减少了第三方暴露，并可以提高查询性能。

- **Web 界面**
Pi-hole 包含一个基于 Web 的仪表板，提供 DNS 活动的实时可见性。该界面允许您查看统计信息、管理阻止列表、将域名加入白名单，并轻松配置设置。

- **隐私和性能优势**
通过在 DNS 级别阻止不需要的域名，Pi-hole 减少了页面加载时间，降低了带宽使用，并通过防止跟踪脚本和广告到达客户端设备来增强用户隐私。

- **平台兼容性**
Pi-hole 可以安装在各种平台上。它在轻量级系统（如 **Armbian Minimal**）上运行良好，但也作为 Docker 容器提供，并支持在大多数基于 Linux 的环境中部署。

Pi-hole 提供了一种有效且集中的方式来增强隐私并减少整个网络中不需要的内容。

<!--- header STOP from tools/include/markdown/PIH001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/PIH001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/PIH001-header.md)  
__Status:__ Stable  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://docs.pi-hole.net/)  

~~~ custombash
armbian-config --cmd PIH001
~~~


<!--- footer START from tools/include/markdown/PIH001-footer.md --->
=== "访问 Web 界面"

    Pi-hole 的 Web 界面可通过以下方式访问：

    - URL = `http://<your.IP>:8811/admin`
    - 密码在安装时设置，可以从 `armbian-config` 调整
<!--- footer STOP from tools/include/markdown/PIH001-footer.md --->


~~~ bash title="更改 Pi-hole Web 管理员密码:"
armbian-config --cmd PIH002
~~~


~~~ bash title="移除 Pi-hole:"
armbian-config --cmd PIH003
~~~


~~~ bash title="清除 Pi-hole 及数据文件夹:"
armbian-config --cmd PIH004
~~~





## Unbound


Unbound 缓存 DNS 解析器


<!--- section image START from tools/include/images/UNB001.png --->
[![Unbound](/images/UNB001.png)](#)
<!--- section image STOP from tools/include/images/UNB001.png --->


<!--- header START from tools/include/markdown/UNB001-header.md --->
Unbound 是一个高性能的开源 DNS 解析器。它主要用于将域名解析为网络上设备的 IP 地址。与常规 DNS 服务器不同，Unbound 直接且安全地执行 DNS 查找，提供 DNSSEC 验证（确保数据完整性）和隐私保护等功能。它通常用于通过本地解析查询而不是依赖外部 DNS 服务来提高速度、安全性和隐私性。
<!--- header STOP from tools/include/markdown/UNB001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/UNB001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/UNB001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://unbound.docs.nlnetlabs.nl/en/latest/)  

~~~ custombash
armbian-config --cmd UNB001
~~~


<!--- footer START from tools/include/markdown/UNB001-footer.md --->
=== "默认 DNS 端口"

    - 默认 DNS 端口：8053

=== "目录"

    - 安装目录：`/armbian/unbound/`
    - 配置目录：`/armbian/unbound/`

=== "查看日志"

    ```sh
    docker logs -f unbound
    ```

<!--- footer STOP from tools/include/markdown/UNB001-footer.md --->


~~~ bash title="移除 Unbound:"
armbian-config --cmd UNB002
~~~


~~~ bash title="清除 Unbound 及数据文件夹:"
armbian-config --cmd UNB003
~~~


