---
title: "openHAB"
seo_title: "在 Armbian 上安装 openHAB"
description: "在 Armbian 上安装和运行 openHAB。使用 openHAB 管理智能家居。适用于 ARM64 和 x86 单板计算机。"
image: /images/HAB001.png
category: "HomeAutomation"
comments: true
---
# openHAB


使用 openHAB 控制智能家居设备。


<!--- section image START from tools/include/images/HAB001.png --->
![openHAB](/images/HAB001.png){ .app-logo }
<!--- section image STOP from tools/include/images/HAB001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://www.openhab.org/docs/tutorial) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:2080`


安装入口为 **[armbian-config](/config/) → Software → Home Automation → openHAB**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://www.openhab.org/docs/tutorial)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd HAB001
~~~


<!--- footer START from tools/include/markdown/HAB001-footer.md --->
=== "访问网页界面"

    - 首次登录网页界面时设置用户名和密码。

=== "目录"

    - 安装目录 `/armbian/openhab`
    - 站点配置目录 `/armbian/openhab/conf`
    - 用户数据目录 `/armbian/openhab/userdata`
    - 附加组件目录 `/armbian/openhab/addons`

    另见 [openHAB 文件位置](https://www.openhab.org/docs/installation/linux.html#file-locations)。

=== "查看日志"

    ```sh
    docker logs -f openhab
    ```

<!--- footer STOP from tools/include/markdown/HAB001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_openhab install` |
| 移除 openHAB | `armbian-config --api module_openhab remove` |
| 彻底清除 openHAB及数据目录 | `armbian-config --api module_openhab purge` |
| 查看状态 | `armbian-config --api module_openhab status` |
| 查看帮助 | `armbian-config --api module_openhab help` |

---

_本应用归入 Armbian [智能家居](/software/home-automation/) 分类。_
