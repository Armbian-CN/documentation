---
title: "Actual Budget"
seo_title: "在 Armbian 上安装 Actual Budget"
description: "在 Armbian 上安装和运行 Actual Budget。使用信封预算法管理个人财务。适用于 ARM64 和 x86 单板计算机。"
image: /images/ABU001.png
category: "Finance"
comments: true
---
# Actual Budget


<!--- section image START from tools/include/images/ABU001.png --->
![Actual Budget](/images/ABU001.png){ .app-logo }
<!--- section image STOP from tools/include/images/ABU001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://actualbudget.org/docs) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:5443`


<!--- header START from tools/include/markdown/ABU001-header.md --->
[Actual Budget](https://actualbudget.org/) 是一款基于**信封预算法**的**免费开源个人财务应用**。

- **注重隐私**。可以自行托管数据，或使用加密云同步。
- **主要功能**
  - 跟踪多个账户
  - 导入交易
  - 自定义财务报告
  - 可选择通过 PikaPods 等服务同步
- **适用人群**。希望使用透明、可自托管的工具替代专有预算软件的用户。

<!--- header STOP from tools/include/markdown/ABU001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Finance → Actual Budget**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://actualbudget.org/docs)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd ABU001
~~~


<!--- footer START from tools/include/markdown/ABU001-footer.md --->
!!! danger "需要 HTTPS 证书"

    初次安装 Actual 服务端后，可能会停在下面的提示。
    **"Initializing the connection to the local database..."（正在初始化本地数据库连接）**

    原因是服务端没有 **HTTPS 证书**。
    为 Actual 服务端启用 HTTPS 证书后，通常可恢复正常。

    配置 HTTPS 后仍有问题，可前往 [Actual Budget Discord 服务器](https://discord.gg/actualbudget)向开发者和社区求助。


<!--- footer STOP from tools/include/markdown/ABU001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_actualbudget install` |
| 移除 Actual Budget | `armbian-config --api module_actualbudget remove` |
| 彻底清除 Actual Budget及数据目录 | `armbian-config --api module_actualbudget purge` |
| 查看状态 | `armbian-config --api module_actualbudget status` |
| 查看帮助 | `armbian-config --api module_actualbudget help` |

---

_本应用归入 Armbian [财务](/software/finance/) 分类。_
