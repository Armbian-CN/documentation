---
title: "Immich"
seo_title: "在 Armbian 上安装 Immich"
description: "在 Armbian 上安装和运行 Immich。自托管照片和视频备份。适用于 ARM64 和 x86 单板计算机。"
image: /images/IMM001.png
category: "Media"
comments: true
---
# Immich


<!--- section image START from tools/include/images/IMM001.png --->
![Immich](/images/IMM001.png){ .app-logo }
<!--- section image STOP from tools/include/images/IMM001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://immich.app/docs) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8077`


<!--- header START from tools/include/markdown/IMM001-header.md --->
[**Immich**](https://immich.app/) 是一款面向个人和家庭的自托管照片与视频备份方案，适用于以下需求。

- 寻找 Google Photos 或 iCloud 等云服务的替代方案。
- 私密、安全地存储、浏览及共享照片和视频。
- 使用移动设备自动上传、人脸识别和搜索等功能。
- 通过现代、自适应的网页界面和移动应用访问内容。

Immich 采用 NestJS、TypeScript 和机器学习等技术，为媒体库提供流畅的操作和智能功能。无论是备份手机照片，还是在多台设备间管理媒体，都可在自己的服务器上获得云服务般的灵活性，并掌握数据。

**概览**

- **Immich** 适合重视隐私、开源灵活性和数据控制权的用户。
- **Google Photos** 使用方便、体验成熟，大规模使用时需要考虑隐私和费用。
- **Synology Photos** 适合已使用群晖 NAS 的家庭或小型办公室，性能良好，功能与设备集成。

<!--- header STOP from tools/include/markdown/IMM001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Media → Immich**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://immich.app/docs)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd IMM001
~~~


<!--- footer START from tools/include/markdown/IMM001-footer.md --->
=== "默认凭据"

    - 电子邮件地址在初次配置时设置。
    - 密码在初次配置时设置。

=== "目录"

    - 上传文件 `/armbian/immich/photos/upload/`
    - 缩略图 `/armbian/immich/photos/thumbs/`
    - 用户头像 `/armbian/immich/photos/profile/`
    - 媒体库 `/armbian/immich/photos/library/`
    - 转码后的视频 `/armbian/immich/photos/encoded-video/`
    - 备份 `/armbian/immich/photos/backups/`

=== "查看日志"

    ```sh
    docker logs -f immich
    ```

=== "Immich、Google Photos 与 Synology Photos 对比"

    | 对比项 | **Immich** | **Google Photos** | **Synology Photos** |
    |-------------------------------|-------------------------------------------|---------------------------------------------|---------------------------------------------|
    | **托管方式** | 自托管 | 云端（Google 基础设施） | 在群晖 NAS 上自托管 |
    | **隐私与控制** | 完全控制，私有数据存储 | 由 Google 存储和分析数据 | 在自己的 NAS 上完全控制 |
    | **自动上传** | 支持（通过移动应用） | 支持（通过移动应用） | 支持（通过移动应用或 Synology Drive） |
    | **人脸识别** | 支持（在设备上运行） | 支持（云端） | 支持（在设备上运行） |
    | **物体与场景识别** | 支持（功能有限，仍在改进） | 支持（高级 AI） | 支持（基础功能） |
    | **网页界面** | 支持（现代、自适应） | 支持 | 支持 |
    | **移动应用** | 支持（iOS 和 Android） | 支持（iOS 和 Android） | 支持（iOS 和 Android） |
    | **相册与共享** | 支持（公开和私密共享） | 支持（高级共享选项） | 支持 |
    | **多用户支持** | 支持 | 有限（主要面向单用户） | 支持（与 NAS 用户关联） |
    | **按原始质量备份** | 支持（无压缩） | 仅限付费存储 | 支持（取决于 NAS） |
    | **离线访问** | 有限（取决于应用配置） | 支持（通过同步） | 支持 |
    | **开源** | 是 | 否 | 否 |
    | **硬件要求** | 支持 Docker 的服务器或 NAS | 无（运行在 Google 云端） | 需要群晖 NAS |
    | **价格** | 软件免费，自托管需自备硬件 | 受限免费方案或付费存储 | 软件随 NAS 提供，需购买硬件 |

<!--- footer STOP from tools/include/markdown/IMM001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_immich install` |
| 移除 Immich | `armbian-config --api module_immich remove` |
| 彻底清除 Immich及数据目录 | `armbian-config --api module_immich purge` |
| 查看状态 | `armbian-config --api module_immich status` |
| 查看帮助 | `armbian-config --api module_immich help` |

---

_本应用归入 Armbian [媒体服务器、整理与编辑工具](/software/media/) 分类。_
