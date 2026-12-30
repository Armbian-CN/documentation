---
title: "Docker"
seo_title: "在 Armbian 上安装 Docker"
description: "在 Armbian 上安装和运行 Docker。构建、共享、运行和验证容器应用。适用于 ARM64 和 x86 单板计算机。"
image: /images/CON001.png
category: "Containers"
comments: true
---
# Docker


Docker 帮助开发者在不同环境中构建、共享、运行和验证应用，减少配置和管理环境的工作。


<!--- section image START from tools/include/images/CON001.png --->
![Docker](/images/CON001.png){ .app-logo }
<!--- section image STOP from tools/include/images/CON001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://docs.docker.com)


安装入口为 **[armbian-config](/config/) → Software → Containers → Docker**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://docs.docker.com)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd CON001
~~~


<!--- footer START from tools/include/markdown/CON001-footer.md --->
Docker 是什么？它让开发者可以在不同环境中构建、共享、运行和验证应用，无需繁琐地配置或管理环境。

<!--- footer STOP from tools/include/markdown/CON001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_docker install` |
| 移除 Docker | `armbian-config --api module_docker remove` |
| 彻底清除 Docker 及其所有镜像、容器和卷 | `armbian-config --api module_docker purge` |
| 查看状态 | `armbian-config --api module_docker status` |
| 查看帮助 | `armbian-config --api module_docker help` |

---

_本应用归入 Armbian [Docker 容器与 KVM 虚拟机](/software/containers/) 分类。_
