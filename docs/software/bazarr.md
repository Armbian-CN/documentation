---
title: "Bazarr"
seo_title: "在 Armbian 上安装 Bazarr"
description: "在 Armbian 上安装和运行 Bazarr。为 Sonarr 和 Radarr 自动管理字幕。适用于 ARM64 和 x86 单板计算机。"
image: /images/BAZ001.png
category: "Downloaders"
comments: true
---
# Bazarr


<!--- section image START from tools/include/images/BAZ001.png --->
![Bazarr](/images/BAZ001.png){ .app-logo }
<!--- section image STOP from tools/include/images/BAZ001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://wiki.bazarr.media/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:6767`


<!--- header START from tools/include/markdown/BAZ001-header.md --->
Bazarr 是 Sonarr 和 Radarr 的配套应用，可按需管理和下载字幕。可以为每部剧集或影片设置偏好，由 Bazarr 处理后续工作。

<!--- header STOP from tools/include/markdown/BAZ001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Downloaders → Bazarr**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://wiki.bazarr.media/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd BAZ001
~~~


<!--- footer START from tools/include/markdown/BAZ001-footer.md --->
=== "访问网页界面"

    - 用户名为 admin，密码在首次登录网页界面时生成。

=== "目录"

    - 安装目录 `/armbian/bazarr`
    - 站点配置目录 `/armbian/bazarr/config`
    - 下载目录 `/armbian/bazarr/movies` `/armbian/bazarr/tv`

=== "查看日志"

    ```sh
    docker logs -f bazarr
    ```

<!--- footer STOP from tools/include/markdown/BAZ001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_bazarr install` |
| 移除 Bazarr | `armbian-config --api module_bazarr remove` |
| 彻底清除 Bazarr及数据目录 | `armbian-config --api module_bazarr purge` |
| 查看状态 | `armbian-config --api module_bazarr status` |
| 查看帮助 | `armbian-config --api module_bazarr help` |

---

_本应用归入 Armbian [下载工具](/software/downloaders/) 分类。_
