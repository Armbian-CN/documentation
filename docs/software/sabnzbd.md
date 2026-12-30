---
title: "SABnzbd"
seo_title: "在 Armbian 上安装 SABnzbd"
description: "在 Armbian 上安装和运行 SABnzbd。自动处理 Usenet 下载。适用于 ARM64 和 x86 单板计算机。"
image: /images/SABN01.png
category: "Downloaders"
comments: true
---
# SABnzbd


<!--- section image START from tools/include/images/SABN01.png --->
![SABnzbd](/images/SABN01.png){ .app-logo }
<!--- section image STOP from tools/include/images/SABN01.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://sabnzbd.org/wiki/faq) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8380`


<!--- header START from tools/include/markdown/SABN01-header.md --->
SABnzbd 通过自动化简化 Usenet 下载。添加 `.nzb` 文件后，它会自动下载、验证、修复、解压并归档文件，无需手动干预。

<!--- header STOP from tools/include/markdown/SABN01-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Downloaders → SABnzbd**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://sabnzbd.org/wiki/faq)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd SABN01
~~~


<!--- footer START from tools/include/markdown/SABN01-footer.md --->
=== "访问网页界面"

    - 用户名为 admin，密码在首次登录网页界面时生成。

=== "目录"

    - 安装目录 `/armbian/sabnzbd`
    - 站点配置目录 `/armbian/sabnzbd/config`
    - 下载目录 `/armbian/sabnzbd/downloads`
    - 未完成下载目录 `/armbian/sabnzbd/incomplete`

=== "查看日志"

    ```sh
    docker logs -f sabnzbd
    ```

<!--- footer STOP from tools/include/markdown/SABN01-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_sabnzbd install` |
| 移除 SABnzbd | `armbian-config --api module_sabnzbd remove` |
| 彻底清除 SABnzbd及数据目录 | `armbian-config --api module_sabnzbd purge` |
| 查看状态 | `armbian-config --api module_sabnzbd status` |
| 查看帮助 | `armbian-config --api module_sabnzbd help` |

---

_本应用归入 Armbian [下载工具](/software/downloaders/) 分类。_
