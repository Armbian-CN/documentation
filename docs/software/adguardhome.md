---
title: "AdGuardHome"
seo_title: "在 Armbian 上安装 AdGuardHome"
description: "在 Armbian 上安装和运行 AdGuardHome。为整个网络提供 DNS 过滤。适用于 ARM64 和 x86 单板计算机。"
image: /images/ADG001.png
category: "DNS"
comments: true
---
# AdGuardHome


<!--- section image START from tools/include/images/ADG001.png --->
![AdGuardHome](/images/ADG001.png){ .app-logo }
<!--- section image STOP from tools/include/images/ADG001.png --->


<span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://github.com/AdguardTeam/AdGuardHome/wiki) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:3000`


<!--- header START from tools/include/markdown/ADG001-header.md --->
AdGuard Home 为整个网络提供 DNS 服务和广告拦截。它在 DNS 层拦截广告、跟踪器和恶意网站，对接入网络的所有设备生效。它也支持家长控制、日志和隐私保护，可在不需要的内容到达设备之前将其拦截。

<!--- header STOP from tools/include/markdown/ADG001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → DNS → AdGuardHome**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://github.com/AdguardTeam/AdGuardHome/wiki)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd ADG001
~~~


<!--- footer START from tools/include/markdown/ADG001-footer.md --->
=== "访问网页界面"

    - 用户名为 admin，密码在首次登录网页界面时生成。

=== "目录"

    - 安装目录 `/armbian/adguardhome/`
    - 配置目录 `/armbian/adguardhome/confdir`
    - 工作目录 `/armbian/adguardhome/workdir`

=== "使用方式"

    - 安装后，本机将自动改用此 DNS 服务。
    - 在桌面电脑上，将此服务器的 IP 地址设为 DNS 服务器。
    - 若要让整个网络使用此服务，将路由器的 DNS 服务器设为此服务器的 IP 地址。

=== "拦截列表与允许列表"

    网上有许多可供 AdGuard Home 使用的拦截列表和允许列表。你可以在默认安装规则的基础上按需补充，例如以下列表。

    - [WaLLy3K 的拦截列表合集](https://firebog.net/)
    - [Phishing Army 拦截列表](https://phishing.army/)
    - [anudeepND 的允许列表合集](https://github.com/anudeepND/whitelist)

=== "查看日志"

    ```sh
    docker logs -f adguardhome
    ```

<!--- footer STOP from tools/include/markdown/ADG001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_adguardhome install` |
| 移除 AdGuard Home（上游标签注明包含数据目录） | `armbian-config --api module_adguardhome remove` |
| 彻底清除 | `armbian-config --api module_adguardhome purge` |
| 查看状态 | `armbian-config --api module_adguardhome status` |
| 查看帮助 | `armbian-config --api module_adguardhome help` |

---

_本应用归入 Armbian [全网 DNS 广告拦截与解析工具](/software/dns/) 分类。_
