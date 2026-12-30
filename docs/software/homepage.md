---
title: "Homepage"
seo_title: "在 Armbian 上安装 Homepage"
description: "在 Armbian 上安装和运行 Homepage。部署自托管应用仪表板。适用于 ARM64 和 x86 单板计算机。"
image: /images/HPG001.png
category: "Management"
comments: true
---
# Homepage


<!--- section image START from tools/include/images/HPG001.png --->
![Homepage](/images/HPG001.png){ .app-logo }
<!--- section image STOP from tools/include/images/HPG001.png --->


<span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://gethomepage.dev/configs/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:3021`


<!--- header START from tools/include/markdown/HPG001-header.md --->
[gethomepage](https://gethomepage.dev/) 是一款快速、完全静态且可高度定制的应用仪表板，面向自托管环境。它采用**全代理**架构，**无需服务端运行时**，便于快速、安全地整理和访问各项服务。

它支持 **100 多种服务集成**和**多种语言**，可直接显示实时状态和资源用量。可以通过 **YAML 文件**配置，也可借助 **Docker 标签自动发现**服务。

*主要功能*

- **静态前端**。响应快，无需服务端运行时。
- **安全代理**。可访问内部服务，无需将其直接暴露。
- **服务集成**。原生支持 Docker、Kubernetes、Grafana、Proxmox、Home Assistant 等。
- **配置简单**。通过 YAML 或 Docker 标签管理布局和服务。
- **国际化**。提供多种语言的译文。
- **灵活的主题**。可自定义主题、布局和样式。
- **部署简单**。可通过 Docker、Kubernetes 或任何静态托管平台部署。

---

从小型家庭实验室到大型服务器集群，**gethomepage** 都可以作为访问和管理服务的入口。

<!--- header STOP from tools/include/markdown/HPG001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Management → Homepage**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://gethomepage.dev/configs/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd HPG001
~~~


<!--- footer START from tools/include/markdown/HPG001-footer.md --->
=== "访问网页界面"

    - 未设置用户名和密码。

    配置方法见官方手册 <https://gethomepage.dev/configs/>。

=== "目录"

    - 安装目录 `/armbian/homepage`
    - 站点配置目录 `/armbian/homepage/config`

=== "查看日志"

    ```sh
    docker logs -f homepage
    ```

<!--- footer STOP from tools/include/markdown/HPG001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_homepage install` |
| 移除 Homepage | `armbian-config --api module_homepage remove` |
| 彻底清除 Homepage 及数据目录 | `armbian-config --api module_homepage purge` |
| 查看状态 | `armbian-config --api module_homepage status` |
| 查看帮助 | `armbian-config --api module_homepage help` |

---

_本应用归入 Armbian [远程文件与系统管理工具](/software/management/) 分类。_
