---
title: "Pi-hole"
seo_title: "在 Armbian 上安装 Pi-hole"
description: "在 Armbian 上安装和运行 Pi-hole。提供全网 DNS 广告拦截，支持 Unbound。适用于 ARM64 和 x86 单板计算机。"
image: /images/PIH001.png
category: "DNS"
comments: true
---
# Pi-hole


<!--- section image START from tools/include/images/PIH001.png --->
![Pi-hole](/images/PIH001.png){ .app-logo }
<!--- section image STOP from tools/include/images/PIH001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://docs.pi-hole.net/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8811`


<!--- header START from tools/include/markdown/PIH001-header.md --->
**Pi-hole** 是一款全网广告拦截工具，通过 DNS（域名系统）拦截已知广告服务器、跟踪器和恶意域名。网络内各设备均可使用，无需安装浏览器扩展或客户端软件。

### Pi-hole 工作原理 { #pi-hole-explained }

- **基于 DNS 的过滤**
Pi-hole 接收网络内设备发出的 DNS 查询，并在拦截列表中查找请求的域名。若域名用于投放广告或跟踪用户活动，Pi-hole 会拦截请求，阻止相应内容加载。

- **可自定义的拦截列表**
可以使用社区维护的拦截列表，也可以添加自己的规则。列表包含提供广告、跟踪功能、恶意软件或其他不需要内容的域名。

- **全网保护**
将 Pi-hole 设置为网络的 DNS 服务器后，智能手机、笔记本电脑、智能电视和物联网设备等都会受到保护。各设备无需额外配置或安装软件。

- <a id="unbound"></a>**通过 Unbound 进行递归 DNS 解析**
为提高隐私保护和 DNS 解析的可控性，安装 Pi-hole 时会默认安装并启用 [Unbound](#unbound)。Unbound 是本地递归 DNS 解析器，直接从权威 DNS 服务器获取响应，减少向第三方 DNS 服务商暴露查询内容，并可能提高查询性能。

- **网页界面**
Pi-hole 提供网页仪表板，实时显示 DNS 活动。可以查看统计数据、管理拦截列表、允许指定域名和调整设置。

- **隐私与性能**
在 DNS 层拦截不需要的域名，可以缩短页面加载时间、减少带宽占用，并阻止跟踪脚本和广告到达客户端设备。

- **平台兼容性**
Pi-hole 可安装在多种平台上，能在 **Armbian Minimal** 等轻量系统中运行，也可以 Docker 容器形式部署，支持大多数 Linux 环境。

通过 Pi-hole 可以集中保护整个网络内各设备的隐私，并减少不需要的内容。

<!--- header STOP from tools/include/markdown/PIH001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → DNS → Pi-hole**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://docs.pi-hole.net/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd PIH001
~~~


<!--- footer START from tools/include/markdown/PIH001-footer.md --->
=== "访问网页界面"

    - 密码在安装时设置，可以通过 `armbian-config` 修改。

<!--- footer STOP from tools/include/markdown/PIH001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_pi_hole install` |
| 移除 Pi-hole | `armbian-config --api module_pi_hole remove` |
| 彻底清除 Pi-hole 及数据目录 | `armbian-config --api module_pi_hole purge` |
| 更改 Pi-hole 网页管理员密码 | `armbian-config --api module_pi_hole password` |
| 查看状态 | `armbian-config --api module_pi_hole status` |
| 查看帮助 | `armbian-config --api module_pi_hole help` |

---

_本应用归入 Armbian [全网 DNS 广告拦截与解析工具](/software/dns/) 分类。_
