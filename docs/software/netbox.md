---
title: "NetBox"
seo_title: "在 Armbian 上安装 NetBox"
description: "在 Armbian 上安装和运行 NetBox。记录网络和数据中心的基础设施资源。适用于 ARM64 和 x86 单板计算机。"
image: /images/NBOX01.png
category: "Management"
comments: true
---
# NetBox


<!--- section image START from tools/include/images/NBOX01.png --->
![NetBox](/images/NBOX01.png){ .app-logo }
<!--- section image STOP from tools/include/images/NBOX01.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://netbox.readthedocs.io/en/stable/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8222`


<!--- header START from tools/include/markdown/NBOX01-header.md --->
**NetBox** 是一款开源的基础设施资源建模（IRM）工具，用于管理和记录网络与数据中心资产。

依赖项（自动安装）

- [Redis](/software/redis/)
- [PostgreSQL](/software/postgresql/)

主要功能

- **IP 地址管理（IPAM）**。跟踪 IP 网络、地址和 VRF。
- **数据中心基础设施管理（DCIM）**。为机架、设备和连接等资源建模。
- **机密信息管理**。安全存储凭据和其他敏感数据。
- **可扩展的 API 与 Webhook**。与外部系统集成。
- **自定义字段和脚本**。按组织需要调整 NetBox。

NetBox 最初由 DigitalOcean 开发，网络工程师和系统管理员广泛用它维护自动化所需的权威数据。

[官方网站](https://netbox.dev/)

<!--- header STOP from tools/include/markdown/NBOX01-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Management → NetBox**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://netbox.readthedocs.io/en/stable/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd NBOX01
~~~


<!--- footer START from tools/include/markdown/NBOX01-footer.md --->
=== "默认凭据"

    - 用户名 `admin`
    - 密码在安装配置过程中设置。
    - API 令牌可在网页界面或 Django shell 中生成。

=== "目录"

    - 配置 `/armbian/netbox/config/`
    - 脚本 `/armbian/netbox/scripts/`
    - 报告 `/armbian/netbox/reports/`

=== "查看日志"

    ```sh
    docker logs -f netbox
    ```

=== "管理服务"

    ```sh
    docker exec -it netbox bash
    ```

<!--- footer STOP from tools/include/markdown/NBOX01-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_netbox install` |
| 移除 NetBox | `armbian-config --api module_netbox remove` |
| 彻底清除 NetBox 及数据目录 | `armbian-config --api module_netbox purge` |
| 查看状态 | `armbian-config --api module_netbox status` |
| 查看帮助 | `armbian-config --api module_netbox help` |

---

_本应用归入 Armbian [远程文件与系统管理工具](/software/management/) 分类。_
