---
title: "Duplicati"
seo_title: "在 Armbian 上安装 Duplicati"
description: "在 Armbian 上安装和运行 Duplicati。通过网页安排、加密与恢复备份。适用于 ARM64 和 x86 单板计算机。"
image: /images/DPL001.png
category: "Backup"
comments: true
---
# Duplicati


<!--- section image START from tools/include/images/DPL001.png --->
![Duplicati](/images/DPL001.png){ .app-logo }
<!--- section image STOP from tools/include/images/DPL001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://prev-docs.duplicati.com/en/latest/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8200`


<!--- header START from tools/include/markdown/DPL001-header.md --->
Duplicati 是一款通用的安全备份工具，适合以下用户。

- 刚开始使用备份系统，需要简单可靠方案的用户。
- 希望自行管理加密备份和存储位置的有经验用户。
- 需要在多个平台上执行自动加密备份的系统管理员。

Duplicati 支持 AES-256 加密、定时备份及多种存储目标，包括本地目录、NAS、Google Drive、Dropbox、S3 等。
用户可通过浏览器配置、监控和恢复备份。

Duplicati 使用标准协议并支持容器部署，可用于个人设备和企业基础设施等不同环境。

<!--- header STOP from tools/include/markdown/DPL001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Backup → Duplicati**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://prev-docs.duplicati.com/en/latest/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd DPL001
~~~


<!--- footer START from tools/include/markdown/DPL001-footer.md --->
=== "目录"

    - 安装目录 `/armbian/duplicati`
    - 配置目录 `/armbian/duplicati/config`
    - 备份目标目录 `/armbian/duplicati/backups`

=== "查看日志"

    ```sh
    docker logs -f duplicati
    ```

<!--- footer STOP from tools/include/markdown/DPL001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_duplicati install` |
| 移除 Duplicati | `armbian-config --api module_duplicati remove` |
| 彻底清除 Duplicati 及数据目录 | `armbian-config --api module_duplicati purge` |
| 查看状态 | `armbian-config --api module_duplicati status` |
| 查看帮助 | `armbian-config --api module_duplicati help` |

---

_本应用归入 Armbian [数据备份工具](/software/backup/) 分类。_
