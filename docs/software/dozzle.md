---
title: "Dozzle"
seo_title: "在 Armbian 上安装 Dozzle"
description: "在 Armbian 上安装和运行 Dozzle。实时查看 Docker 容器日志。适用于 ARM64 和 x86 单板计算机。"
image: /images/DOZ001.png
category: "Monitoring"
comments: true
---
# Dozzle


<!--- section image START from tools/include/images/DOZ001.png --->
![Dozzle](/images/DOZ001.png){ .app-logo }
<!--- section image STOP from tools/include/images/DOZ001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://dozzle.dev/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8888`


<!--- header START from tools/include/markdown/DOZ001-header.md --->
Dozzle 是轻量级 Docker 实时日志查看器，可通过简洁的界面查看所有 Docker 容器日志，无需部署数据库，也避免了复杂日志系统的资源开销。

**主要功能**

- **实时日志串流**。查看所有 Docker 容器新产生的日志，支持自动更新和滚动。

- **搜索与筛选**。内置搜索可快速定位日志条目，还可按名称或状态筛选容器。

- **按日志级别着色**。自动按级别区分颜色，便于发现错误和警告。

- **多容器视图**。使用分屏同时监控多个容器，方便关联不同服务中的事件。

- **自适应网页界面**。可使用桌面电脑、平板或手机查看日志。

- **资源占用低**。Dozzle 使用 Go 编写并注重效率，资源占用比复杂的日志系统低。

- **部署简单**。上游本页说明无需配置复杂认证，生产环境可考虑使用带认证的反向代理。

Dozzle 直接连接 Docker 套接字读取容器日志，无需修改现有容器或应用。适合需要快速查看日志的开发者和系统管理员。

更多信息和用法示例见 [Dozzle 官方文档](https://dozzle.dev/)。

<!--- header STOP from tools/include/markdown/DOZ001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Monitoring → Dozzle**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://dozzle.dev/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd DOZ001
~~~


<!--- footer START from tools/include/markdown/DOZ001-footer.md --->
=== "查看日志"

    实时查看 Dozzle 容器日志。

    ```sh
    docker logs -f dozzle
    ```

=== "安全注意事项"

    上游本页说明 Dozzle 未内置认证。用于生产环境时，可考虑以下措施。

    - 使用带认证的反向代理，例如 SWAG 或 Nginx。
    - 配置防火墙规则，仅允许受信任的网络访问。
    - 通过 VPN 远程查看日志。

=== "故障排除"

    如果 Dozzle 无法显示某些容器的日志，请检查以下项目。

    - 确认 Docker 套接字已正确挂载。
    - 检查容器是否有可用日志 `docker logs <container_name>`。
    - 确认 Dozzle 容器正在运行 `docker ps | grep dozzle`。

<!--- footer STOP from tools/include/markdown/DOZ001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_dozzle install` |
| 移除 Dozzle | `armbian-config --api module_dozzle remove` |
| 彻底清除 Dozzle | `armbian-config --api module_dozzle purge` |
| 查看状态 | `armbian-config --api module_dozzle status` |
| 查看帮助 | `armbian-config --api module_dozzle help` |

---

_本应用归入 Armbian [实时监控、指标采集与在线状态](/software/monitoring/) 分类。_
