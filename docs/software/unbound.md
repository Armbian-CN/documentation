---
title: "Unbound"
seo_title: "在 Armbian 上安装 Unbound"
description: "在 Armbian 上安装和运行 Unbound。使用支持缓存的递归 DNS 解析器。适用于 ARM64 和 x86 单板计算机。"
image: /images/UNB001.png
category: "DNS"
comments: true
---
# Unbound


<!--- section image START from tools/include/images/UNB001.png --->
![Unbound](/images/UNB001.png){ .app-logo }
<!--- section image STOP from tools/include/images/UNB001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://unbound.docs.nlnetlabs.nl/en/latest/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:5335`


<!--- header START from tools/include/markdown/UNB001-header.md --->
Unbound 是一款高性能开源 DNS 解析器，主要为网络内的设备将域名解析为 IP 地址。它可以直接、安全地执行 DNS 查询，支持通过 DNSSEC 验证数据完整性，并提供隐私保护。在本地解析查询可以减少对外部 DNS 服务的依赖，并有助于改善速度、安全性和隐私。
<!--- header STOP from tools/include/markdown/UNB001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → DNS → Unbound**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://unbound.docs.nlnetlabs.nl/en/latest/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd UNB001
~~~


<!--- footer START from tools/include/markdown/UNB001-footer.md --->
=== "默认 DNS 端口"

    - 默认 DNS 端口为 8053。

=== "目录"

    - 安装目录 `/armbian/unbound/`
    - 配置目录 `/armbian/unbound/`

=== "查看日志"

    ```sh
    docker logs -f unbound
    ```

<!--- footer STOP from tools/include/markdown/UNB001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_unbound install` |
| 移除 Unbound | `armbian-config --api module_unbound remove` |
| 彻底清除 Unbound 及数据目录 | `armbian-config --api module_unbound purge` |
| 查看状态 | `armbian-config --api module_unbound status` |
| 查看帮助 | `armbian-config --api module_unbound help` |

---

_本应用归入 Armbian [全网 DNS 广告拦截与解析工具](/software/dns/) 分类。_
