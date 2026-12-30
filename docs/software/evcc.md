---
title: "EVCC"
seo_title: "在 Armbian 上安装 EVCC"
description: "在 Armbian 上安装和运行 EVCC。管理电动汽车充电和家庭能源。适用于 ARM64 和 x86 单板计算机。"
image: /images/EVCC01.png
category: "HomeAutomation"
comments: true
---
# EVCC


<!--- section image START from tools/include/images/EVCC01.png --->
![EVCC](/images/EVCC01.png){ .app-logo }
<!--- section image STOP from tools/include/images/EVCC01.png --->


<span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://docs.evcc.io/en) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:7070`


<!--- header START from tools/include/markdown/EVCC01-header.md --->
evcc 是一款面向电动出行的能源管理系统，可控制电动汽车充电器或智能插座，并与车辆、逆变器或家用储能设备通信，据此智能安排充电。软件为开源项目，由社区推动。

<!--- header STOP from tools/include/markdown/EVCC01-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Home Automation → EVCC**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://docs.evcc.io/en)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd EVCC01
~~~


<!--- footer START from tools/include/markdown/EVCC01-footer.md --->
=== "访问网页界面"

    - 首次登录网页界面时生成管理员密码。

=== "目录"

    - 安装目录 `/armbian/evcc`
    - 站点配置目录 `/armbian/evcc/evcc.yaml`

=== "查看日志"

    ```sh
    docker logs -f evcc
    ```

<!--- footer STOP from tools/include/markdown/EVCC01-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_evcc install` |
| 移除 EVCC 太阳能充电自动化工具 | `armbian-config --api module_evcc remove` |
| 彻底清除 EVCC及数据目录 | `armbian-config --api module_evcc purge` |
| 查看状态 | `armbian-config --api module_evcc status` |
| 查看帮助 | `armbian-config --api module_evcc help` |

---

_本应用归入 Armbian [智能家居](/software/home-automation/) 分类。_
