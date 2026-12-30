---
title: "Portainer"
seo_title: "在 Armbian 上安装 Portainer"
description: "在 Armbian 上安装和运行 Portainer。通过网页管理 Docker 容器。适用于 ARM64 和 x86 单板计算机。"
image: /images/POR001.png
category: "Containers"
comments: true
---
# Portainer


<!--- section image START from tools/include/images/POR001.png --->
![Portainer](/images/POR001.png){ .app-logo }
<!--- section image STOP from tools/include/images/POR001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://docs.portainer.io/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:9000`


<!--- header START from tools/include/markdown/POR001-header.md --->
Portainer 提供网页界面，简化 Docker 容器管理，加快应用部署，并实时显示运行状态。

<!--- header STOP from tools/include/markdown/POR001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Containers → Portainer**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://docs.portainer.io/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd POR001
~~~


<!--- footer START from tools/include/markdown/POR001-footer.md --->


<!--- footer STOP from tools/include/markdown/POR001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_portainer install` |
| 移除 Portainer（上游标签注明包含数据目录） | `armbian-config --api module_portainer remove` |
| 彻底清除 | `armbian-config --api module_portainer purge` |
| 查看状态 | `armbian-config --api module_portainer status` |
| 查看帮助 | `armbian-config --api module_portainer help` |

---

_本应用归入 Armbian [Docker 容器与 KVM 虚拟机](/software/containers/) 分类。_
