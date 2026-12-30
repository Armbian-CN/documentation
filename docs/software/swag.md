---
title: "SWAG"
seo_title: "在 Armbian 上安装 SWAG"
description: "在 Armbian 上安装和运行 SWAG。设置 Nginx 反向代理并自动签发和续订证书。适用于 ARM64 和 x86 单板计算机。"
image: /images/SWAG01.png
category: "WebHosting"
comments: true
---
# SWAG


<!--- section image START from tools/include/images/SWAG01.png --->
![SWAG](/images/SWAG01.png){ .app-logo }
<!--- section image STOP from tools/include/images/SWAG01.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://github.com/linuxserver/docker-swag) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:443`


<!--- header START from tools/include/markdown/SWAG01-header.md --->
SWAG（Secure Web Application Gateway）会设置支持 PHP 的 Nginx Web 服务器和反向代理，并内置 Certbot 客户端，用于自动申请和续订免费的 Let's Encrypt 服务器证书。它还包含 fail2ban，可防范入侵。

输入所需信息后，服务器将通过自动续订的证书保护网站。可以将多个服务接入网站，例如让 https://my.server.com/netdata 提供 [Netdata](https://www.netdata.cloud/) 实例。

=== "部署要求"

    - 此计算机的 80 和 443 端口须可从互联网访问。
    - 域名（myserver.mydomain.com）的 DNS 记录应指向路由器的 WAN 地址。
    - 为 `.htpasswd` 设置用户名和密码，避免将未受密码保护的服务暴露出去。

=== "目录"

    - 配置目录 `/armbian/swag/config/`
    - 网站根目录 `/armbian/swag/config/www/`
    - 反向代理配置示例 `/armbian/swag/config/nginx/proxy-confs/`

=== "进阶设置"

    - 完整指南见 <https://github.com/linuxserver/docker-swag>。

<!--- header STOP from tools/include/markdown/SWAG01-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Web Hosting → SWAG**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://github.com/linuxserver/docker-swag)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd SWAG01
~~~


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_swag install` |
| 移除 SWAG | `armbian-config --api module_swag remove` |
| 彻底清除 SWAG及数据目录 | `armbian-config --api module_swag purge` |
| 查看状态 | `armbian-config --api module_swag status` |
| 设置 SWAG 反向代理的 .htpasswd | `armbian-config --api module_swag password` |
| 查看帮助 | `armbian-config --api module_swag help` |

---

_本应用归入 Armbian [网站托管](/software/web-hosting/) 分类。_
