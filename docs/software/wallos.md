---
title: "Wallos"
seo_title: "在 Armbian 上安装 Wallos"
description: "在 Armbian 上安装和运行 Wallos。跟踪订阅及其他周期性开支。适用于 ARM64 和 x86 单板计算机。"
image: /images/WAL001.png
category: "Finance"
comments: true
---
# Wallos


<!--- section image START from tools/include/images/WAL001.png --->
![Wallos](/images/WAL001.png){ .app-logo }
<!--- section image STOP from tools/include/images/WAL001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://forum.armbian.com/)


<!--- header START from tools/include/markdown/WAL001-header.md --->
Wallos 是一款自托管财务跟踪和订阅管理应用，可以在同一处跟踪订阅、查看周期性支出并管理付款计划。你可以查看消费趋势、设置续订提醒，管理定期付款。

这一基于 Docker 的应用以轻量网页服务运行，提供易用的界面来管理订阅和周期性支出。数据存放在本地 SQLite 数据库，由你掌控。

=== "功能"

    **订阅跟踪**

    - 添加和管理 Netflix、Spotify、云服务等订阅。
    - 跟踪每月、每年或一次性付款。
    - 按流媒体、软件、公用事业等类型分类。
    - 设置自定义续订日期和提醒。

    **财务概览**

    - 在可视化仪表板查看月度或年度总支出。
    - 按类别和服务提供商查看明细。
    - 为跨国订阅进行货币换算。
    - 导出 CSV 数据，便于进一步分析。

    **数据管理**

    - 上传自定义服务商标志。
    - 本地 SQLite 存储，无需云服务。
    - 通过 Docker 卷挂载进行自动备份。
    - 支持导入和导出，便于迁移数据。

=== "访问 Wallos"

    安装后，请通过以下地址访问 Wallos。

    **http://your-server-ip:8282**

    首次访问时，按引导完成以下设置。
    1. 创建管理员账号。
    2. 配置货币偏好。
    3. 设置默认类别。
    4. 开始添加订阅。

=== "数据持久化"

    Wallos 使用 Docker 卷持久保存数据。

    - **数据库卷** `/var/www/html/db`，对应 `${config_dir}/db`。
    - **标志文件卷** `/var/www/html/images/uploads/logos`，对应 `${config_dir}/logos`。

=== "故障排除"

    **容器无法启动**

    - 使用 `docker ps -a | grep wallos` 检查端口冲突。
    - 确认卷挂载存在且权限正确。
    - 使用 `docker logs wallos` 查看日志。

    **无法访问网页界面**

    - 使用 `docker ps | grep wallos` 确认容器正在运行。
    - 检查防火墙规则是否允许访问 8282 端口。
    - 远程访问时确认 IP 地址正确。

    **重启后数据丢失**

    - 确认 Docker 卷已正确挂载。
    - 检查持久化目录是否在重启时被清理。
    - 修改前确认已备份 `${config_dir}`。

=== "查看日志"

    ```sh
    docker logs -f wallos
    ```

<!--- header STOP from tools/include/markdown/WAL001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Finance → Wallos**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://forum.armbian.com/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd WAL001
~~~


<!--- footer START from tools/include/markdown/WAL001-footer.md --->
**主要使用场景**

个人财务管理

- **掌握订阅情况**。在同一处跟踪所有周期性付款。
- **制定预算**。查看每月订阅的实际支出。
- **续订提醒**。及时付款或取消不再需要的服务。
- **优化成本**。找出可以取消的闲置或重复订阅。

家庭财务

- **共享仪表板**。多个家庭成员可访问同一实例。
- **分类**。按成员或类别整理开支。
- **了解总支出**。查看家庭周期性开支的全貌。

小型企业

- **服务跟踪**。监控软件订阅、SaaS 工具和业务服务。
- **支出分类**。区分个人与企业订阅。
- **财务规划**。预测周期性开支，便于安排预算。

<!--- footer STOP from tools/include/markdown/WAL001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_wallos install` |
| 移除 Wallos 订阅跟踪工具 | `armbian-config --api module_wallos remove` |
| 彻底清除 Wallos 订阅跟踪工具 | `armbian-config --api module_wallos purge` |

---

_本应用归入 Armbian [财务](/software/finance/) 分类。_
