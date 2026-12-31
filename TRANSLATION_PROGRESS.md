# Armbian 中文翻译进度

翻译分支为 `main-cn-v2`，上游基线为 `7078ced`。

共 **181** 篇，未开始 **0** 篇，进行中 **0** 篇，待校对 **0** 篇，已完成 **181** 篇。

> 本批五轮目标为新增 58 篇，完成后累计 135/181 篇。
>
> - 第一轮完成软件应用首页和全部 17 个软件分类页。
> - 第二轮完成 Docker、Portainer、Cockpit、Samba、Webmin、Code-server、Git CLI、NetBox 和 iperf3。
> - 第三轮完成 AdGuard Home、Pi-hole、Unbound、Duplicati、MariaDB、MySQL、phpMyAdmin、PostgreSQL 和 Redis。
> - 第四轮完成影音媒体分类下的 12 篇应用指南，涵盖媒体服务、文件协作与同步。
> - 第五轮完成监控分类下的 7 篇应用指南，以及 avahi-daemon、iptraf-ng 和 nload。

开始翻译时，将对应页面标为「进行中」并填写开始日期。交付初稿后标为「待校对」。完成技术校对与构建验证后标为「已完成」，填写完成日期。每次修改后同步更新汇总。

同步上游时，按各页对应的上游版本查看差异，并在备注里记录待补译的内容。页面移动时，更新链接并保留该页的进度记录。

翻译术语、文风、同步和验收约定见[翻译指南](TRANSLATION_GUIDE.md)。

页面按 MkDocs 网站导航的栏目和顺序排列。没有单独导航入口的页面集中列在末尾。

**栏目目录**

- [系统](#系统)
  - [入门指南](#入门指南)
  - [高级用法](#高级用法)
- [版本发布](#版本发布)
- [系统配置](#系统配置)
  - [系统](#系统-1)
- [软件应用](#软件应用)
  - [Armbian](#armbian)
  - [备份](#备份)
  - [容器](#容器)
  - [数据库](#数据库)
  - [开发工具](#开发工具)
  - [DNS 广告拦截](#dns-广告拦截)
  - [下载工具](#下载工具)
  - [财务](#财务)
  - [游戏](#游戏)
  - [智能家居](#智能家居)
  - [管理工具](#管理工具)
  - [影音媒体](#影音媒体)
  - [监控](#监控)
  - [网络工具](#网络工具)
  - [打印](#打印)
  - [VPN](#vpn)
  - [网站托管](#网站托管)
- [构建框架](#构建框架)
  - [构建命令](#构建命令)
  - [构建选项](#构建选项)
  - [扩展](#扩展)
- [项目状态](#项目状态)
- [社区](#社区)
- [参与贡献](#参与贡献)
  - [贡献方式](#贡献方式)
  - [开发板维护者](#开发板维护者)
  - [成员访问](#成员访问)
- [未单独列在网站导航中的页面](#未单独列在网站导航中的页面)
  - [.](#)
  - [releases](#releases)
  - [software](#software)

---

## 系统

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`index.md`](docs/index.md) | Armbian OS | 简介 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已对照上游核对产品定位、支持等级和链接 |

### 入门指南

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`index.md`](docs/getting-started/index.md) | Armbian Getting Started Guide | 概览 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对入门顺序、术语和各步骤链接 |
| [`armbian-vs-debian-and-ubuntu.md`](docs/getting-started/armbian-vs-debian-and-ubuntu.md) | Armbian vs Debian & Ubuntu | Armbian 与 Debian、Ubuntu | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对技术术语、比较表和交叉链接，未重新跑硬件测试 |
| [`choosing-an-image.md`](docs/getting-started/choosing-an-image.md) | Choosing an image | 选择镜像 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已校对分支、版本和镜像校验说明，未下载镜像实测签名 |
| [`sd-cards.md`](docs/getting-started/sd-cards.md) | Choosing an SD card | 选择 SD 卡 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已校对速度等级与选卡建议，未做读写实测 |
| [`writing-the-image.md`](docs/getting-started/writing-the-image.md) | Writing the image to your media | 写入镜像 | 已完成 | 2026-12-30 | 2026-12-31 | `7078ced` | 术语和步骤已核对，EDL 线缆说明已按厂商文档修订，未做板卡实测 |
| [`first-boot-and-login.md`](docs/getting-started/first-boot-and-login.md) | First boot and login | 首次启动与登录 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已校对向导步骤、按键和命令，未在实机运行向导 |
| [`first-steps.md`](docs/getting-started/first-steps.md) | First steps | 登录后的配置 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已校对系统配置和软件分类，与中文版导航名称对照 |
| [`install-to-internal-storage.md`](docs/getting-started/install-to-internal-storage.md) | Installing to internal storage | 安装到内部存储 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对擦除警告、目标盘、双启动、加密、恢复步骤和命令，未在实机执行 |
| [`updating.md`](docs/getting-started/updating.md) | Keeping the system up to date | 更新系统 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已校对更新、冻结与跨版本升级说明，未在实机执行 |
| [`troubleshooting.md`](docs/getting-started/troubleshooting.md) | If something goes wrong | 遇到问题怎么办 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对调试命令及上传说明，未实际上传日志 |

### 高级用法

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`advanced-configuration.md`](docs/user-guide/advanced-configuration.md) | Advanced features and tasks | 高级配置 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对命令、适用条件及旧版本提示，未执行实机配置 |
| [`networking.md`](docs/user-guide/networking.md) | CLI and desktop images | 网络配置 | 已完成 | 2026-12-30 | 2026-12-31 | `7078ced` | Netplan 合并与试用步骤已按官方文档校对，YAML 语法已检查，未做设备实测 |
| [`autoconfig.md`](docs/user-guide/autoconfig.md) | Automatic first boot configuration | 首次启动配置 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对指令表和默认行为，保留示例并补充安全传输提示，未运行首次启动配置 |

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`troubleshooting.md`](docs/user-guide/troubleshooting.md) | Hardware troubleshooting guide | 故障排除与恢复 | 已完成 | 2026-12-30 | 2026-12-31 | `7078ced` | 已更正 NetworkManager 路径并统一写入工具建议，旧版恢复命令未实测 |
| [`faq.md`](docs/user-guide/faq.md) | Frequently asked questions | 常见问题 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对支援等级、日志、更新与跨版本升级说明 |

---

## 版本发布

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`index.md`](docs/releases/index.md) | Armbian releases | 发布说明 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对版本、发布日期、摘要和历史发布说明链接；构建及预览通过。 |
| [`release-model.md`](docs/releases/release-model.md) | Release model | 发布模式 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对滚动发布目标、季度安排、分支和发布步骤；保留原命令，未执行发布。 |

---

## 系统配置

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`index.md`](docs/config/index.md) | Armbian Config | 概览 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对命令用法和仓库安装示例，未在其他发行版实装 |

### 系统

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`kernel.md`](docs/config/kernel.md) | Hardware | 内核 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对内核切换、设备树与恢复提醒，未切换实机内核 |
| [`desktops.md`](docs/config/desktops.md) | Desktop | 桌面环境 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对各桌面档位、自动登录选项、命令编号和配图，未实机安装 |
| [`storage.md`](docs/config/storage.md) | Storage | 存储 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 按 OpenZFS 和内核文档核对 ARC 上限、强制导入和 ZRAM 容量解释，未实机调整存储 |
| [`access.md`](docs/config/access.md) | SSH daemon | 访问 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对 SSH 菜单与命令编号，未修改运行中的 SSH 服务 |
| [`user.md`](docs/config/user.md) | Shell and MOTD | 用户 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对 Shell 与登录提示的菜单和命令编号，未更改现有账户 |
| [`updates.md`](docs/config/updates.md) | OS Updates | 更新 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对冻结、滚动仓库与升级警告，修正 FAQ 锚点，未执行升级 |

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`network.md`](docs/config/network.md) | Fixed and wireless network settings | 网络 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对地址字段、示例命令和网卡检查，未更改实机网络配置 |
| [`localisation.md`](docs/config/localisation.md) | Localisation | 区域与语言 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对设置对应的命令编号，未改动实机配置 |

---

## 软件应用

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`index.md`](docs/software/index.md) | Armbian Software | 概览 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对安装顺序、Software 菜单、架构与支持范围，并保留安装说明锚点；未安装应用。 |

### Armbian

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`cdn-router.md`](docs/software/cdn-router.md) | CDN router | CDN router | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`gh-runners.md`](docs/software/gh-runners.md) | GH runners | GH runners | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对运行器权限、参数、退出状态及命令；修复原页三个标签页的内容缩进，未实际注册运行器。 |
| [`rsyncd-server.md`](docs/software/rsyncd-server.md) | Rsyncd server | Rsyncd server | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |

### 备份

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`duplicati.md`](docs/software/duplicati.md) | Duplicati | Duplicati | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对备份方式、加密说明、目录及清除命令；未执行备份或恢复。 |

### 容器

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`docker.md`](docs/software/docker.md) | Docker | Docker | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对安装入口、架构、清除操作和命令；未安装或清除容器数据。 |
| [`portainer.md`](docs/software/portainer.md) | Portainer | Portainer | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 9000 端口和操作表；上游 remove 标签注明包含数据目录，未执行验证。 |

### 数据库

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`mariadb.md`](docs/software/mariadb.md) | Mariadb | Mariadb | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 3307 端口、初始化步骤、配置目录和命令；上游有一句截断，译文保留可确定的内容。 |
| [`mysql.md`](docs/software/mysql.md) | MySQL | MySQL | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 3306 端口、首次安装设置、数据卷和命令；未实际安装。 |
| [`phpmyadmin.md`](docs/software/phpmyadmin.md) | phpMyAdmin | phpMyAdmin | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 8071 端口与安装、移除、彻底清除命令；未实际安装。 |
| [`postgresql.md`](docs/software/postgresql.md) | PostgreSQL | PostgreSQL | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 5432 端口、上游默认凭据、数据目录和命令；未实际安装。 |
| [`redis.md`](docs/software/redis.md) | Redis | Redis | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 6379 端口、持久化说明、数据目录和命令；未实际安装。 |

### 开发工具

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`code-server.md`](docs/software/code-server.md) | Code-server | Code-server | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对目录及变量；上游地址使用 HTTP，正文称默认 HTTPS，已保留并标明正文来源；未实际部署。 |
| [`git-cli.md`](docs/software/git-cli.md) | Git CLI | Git CLI | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对安装入口与命令；未实际执行命令。 |

### DNS 广告拦截

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`adguardhome.md`](docs/software/adguardhome.md) | AdGuardHome | AdGuardHome | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对端口、DNS 配置和目录；原 remove 标签注明包含数据目录，未验证数据清除行为。 |
| [`pi-hole.md`](docs/software/pi-hole.md) | Pi-hole | Pi-hole | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 DNS 过滤、管理入口和清除命令；补上同页 #unbound 缺失锚点，未实际部署。 |
| [`unbound.md`](docs/software/unbound.md) | Unbound | Unbound | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 上游访问地址显示 5335，正文列默认 DNS 端口 8053。按原文分别保留，未验证端口映射。 |

### 下载工具

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`bazarr.md`](docs/software/bazarr.md) | Bazarr | Bazarr | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`deluge.md`](docs/software/deluge.md) | Deluge | Deluge | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`jellyseerr.md`](docs/software/jellyseerr.md) | Jellyseerr | Jellyseerr | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`lidarr.md`](docs/software/lidarr.md) | Lidarr | Lidarr | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`medusa.md`](docs/software/medusa.md) | Medusa | Medusa | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`prowlarr.md`](docs/software/prowlarr.md) | Prowlarr | Prowlarr | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`qbittorrent.md`](docs/software/qbittorrent.md) | qBittorrent | qBittorrent | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`radarr.md`](docs/software/radarr.md) | Radarr | Radarr | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`sabnzbd.md`](docs/software/sabnzbd.md) | SABnzbd | SABnzbd | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`sonarr.md`](docs/software/sonarr.md) | Sonarr | Sonarr | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`transmission.md`](docs/software/transmission.md) | Transmission | Transmission | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |

### 财务

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`actual-budget.md`](docs/software/actual-budget.md) | Actual Budget | Actual Budget | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 HTTPS 证书要求、英文错误提示和求助入口；未实际部署。 |
| [`wallos.md`](docs/software/wallos.md) | Wallos | Wallos | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 8282 端口、首次配置、持久化目录及排错命令；未实际部署。 |

### 游戏

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`heroic-launcher.md`](docs/software/heroic-launcher.md) | Heroic Launcher | Heroic Launcher | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`steam.md`](docs/software/steam.md) | Steam | Steam | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对两种架构的安装路径、签名仓库、兼容工具和移除范围；未安装或运行游戏。 |

### 智能家居

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`domoticz.md`](docs/software/domoticz.md) | Domoticz | Domoticz | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`evcc.md`](docs/software/evcc.md) | EVCC | EVCC | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`home-assistant.md`](docs/software/home-assistant.md) | Home Assistant | Home Assistant | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 Supervised 支持范围、介质建议和配置路径；上游对照表存在多出的标记列，保留原数据；未实际部署。 |
| [`openhab.md`](docs/software/openhab.md) | openHAB | openHAB | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |

### 管理工具

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`apt-cacher-ng.md`](docs/software/apt-cacher-ng.md) | apt-cacher-ng | apt-cacher-ng | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`cockpit.md`](docs/software/cockpit.md) | Cockpit | Cockpit | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 9890 端口、系统凭据和虚拟机清除说明；未实际部署。 |
| [`git-cdn.md`](docs/software/git-cdn.md) | git_cdn | git_cdn | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`homepage.md`](docs/software/homepage.md) | Homepage | Homepage | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`netbox.md`](docs/software/netbox.md) | NetBox | NetBox | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 8222 端口、依赖软件、目录及命令；保留上游功能说明，未实际部署。 |
| [`proxmox-ve.md`](docs/software/proxmox-ve.md) | Proxmox VE | Proxmox VE | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 Debian 13、架构、原有内核、ZFS 和主机名条件；未实际部署。 |
| [`registry-cache.md`](docs/software/registry-cache.md) | registry-cache | registry-cache | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 5000 端口、缓存有效期、监听范围及明文访问限制；未实际部署。 |
| [`samba.md`](docs/software/samba.md) | Samba | Samba | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 Linux、Unix、Windows 共享说明及安装命令；未搭建文件共享。 |
| [`webmin.md`](docs/software/webmin.md) | Webmin | Webmin | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对系统登录凭据及安装命令；未实际部署。 |

### 影音媒体

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`emby.md`](docs/software/emby.md) | Emby | Emby | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对媒体类型、配置和媒体目录、移除及清除命令；未实际部署。 |
| [`filebrowser.md`](docs/software/filebrowser.md) | Filebrowser | Filebrowser | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对文件管理功能、目录和上游默认凭据；未实际部署。 |
| [`hastebin.md`](docs/software/hastebin.md) | Hastebin | Hastebin | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对文本分享用途、容器安装入口和清除命令；未实际部署。 |
| [`immich.md`](docs/software/immich.md) | Immich | Immich | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对照片目录、初始配置及三款应用对照表；产品功能与价格沿用上游基线，未实测。 |
| [`jellyfin.md`](docs/software/jellyfin.md) | Jellyfin | Jellyfin | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 Web 登录和剧集、电影目录及清除命令；未实际部署。 |
| [`navidrome.md`](docs/software/navidrome.md) | Navidrome | Navidrome | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 Subsonic/Airsonic 兼容性描述及清除命令；未实际部署。 |
| [`nextcloud.md`](docs/software/nextcloud.md) | Nextcloud | Nextcloud | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对首次登录、数据目录及清除命令；未实际部署。 |
| [`obs-studio.md`](docs/software/obs-studio.md) | OBS Studio | OBS Studio | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对架构、内核条件、软件包、硬件编码与回退路径；未实测硬件加速。 |
| [`omv.md`](docs/software/omv.md) | OMV | OMV | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 Debian bookworm 安装限制、首次改密及插件说明；未实际部署。 |
| [`owncloud.md`](docs/software/owncloud.md) | Owncloud | Owncloud | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对共享功能、上游默认凭据、数据目录和清除命令；未实际部署。 |
| [`stirling.md`](docs/software/stirling.md) | Stirling | Stirling | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 PDF 操作、安装目录与清除命令；未实际部署。 |
| [`syncthing.md`](docs/software/syncthing.md) | Syncthing | Syncthing | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对默认登录状态、设置凭据的菜单、同步目录和清除命令；未实际部署。 |

### 监控

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`dozzle.md`](docs/software/dozzle.md) | Dozzle | Dozzle | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对日志查看、套接字挂载、故障排除与访问限制；认证能力沿用上游说明，未实际部署。 |
| [`grafana.md`](docs/software/grafana.md) | Grafana | Grafana | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对数据源前提、安装目录及清除命令；未实际安装。 |
| [`netalertx.md`](docs/software/netalertx.md) | NetAlertX | NetAlertX | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对局域网设备检测、通知说明、配置目录和清除命令；未扫描网络。 |
| [`netdata.md`](docs/software/netdata.md) | Netdata | Netdata | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对指标类型、安装入口及清除命令；未实际部署。 |
| [`prometheus.md`](docs/software/prometheus.md) | Prometheus | Prometheus | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对指标采集、告警、安装目录及命令；未实际部署。 |
| [`solidping.md`](docs/software/solidping.md) | SolidPing | SolidPing | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 4000 端口、上游默认登录值和数据目录；未实际部署。 |
| [`uptime-kuma.md`](docs/software/uptime-kuma.md) | Uptime Kuma | Uptime Kuma | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对首登流程、检查间隔、通知和监控类型；未实际部署。 |

### 网络工具

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`avahi-daemon.md`](docs/software/avahi-daemon.md) | avahi-daemon | avahi-daemon | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 mDNS 用途和安装命令；未实际安装。 |
| [`iperf3.md`](docs/software/iperf3.md) | iperf3 | iperf3 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 上游示例地址、文档链接和命令表指向 NetBox，译页已标注。保留 IPR001 安装命令，未实际安装。 |
| [`iptraf-ng.md`](docs/software/iptraf-ng.md) | iptraf-ng | iptraf-ng | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对局域网流量监控说明和安装命令；未实际安装。 |
| [`nload.md`](docs/software/nload.md) | nload | nload | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对终端流量显示说明和安装命令；未实际安装。 |

### 打印

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`octoprint.md`](docs/software/octoprint.md) | OctoPrint | OctoPrint | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |

### VPN

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`wireguard.md`](docs/software/wireguard.md) | WireGuard | WireGuard | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对客户端与服务端顺序、配置路径、子网及 UDP 端口；未建立 VPN 或修改路由。 |
| [`zerotier.md`](docs/software/zerotier.md) | ZeroTier | ZeroTier | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |

### 网站托管

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`ghost.md`](docs/software/ghost.md) | Ghost | Ghost | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`hedgedoc.md`](docs/software/hedgedoc.md) | HedgeDoc | HedgeDoc | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`shlink.md`](docs/software/shlink.md) | Shlink | Shlink | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照原文核对安装、参数、链接及命令；严格构建和预览通过，未实际部署。 |
| [`swag.md`](docs/software/swag.md) | SWAG | SWAG | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对域名解析、80/443 端口、证书和密码设置；未修改实际网络或部署代理。 |

---

## 构建框架

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`index.md`](docs/build-framework/index.md) | Build framework overview | 概览 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已对照上游核对框架结构、比较表及参考链接 |
| [`how-a-build-runs.md`](docs/build-framework/how-a-build-runs.md) | How a build runs | 构建流程 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对构建阶段、缓存、根文件系统和产物路径，未执行镜像构建 |
| [`getting-started.md`](docs/build-framework/getting-started.md) | Getting started | 入门指南 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对主机要求、参数与 GitHub Actions 示例，未运行容器构建或工作流 |

### 构建命令

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`index.md`](docs/build-framework/commands/index.md) | Build commands | 概览 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对命令入口、参数优先级和示例，未运行构建 |
| [`basic.md`](docs/build-framework/commands/basic.md) | Basic commands | 基础 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对构建产物、命令和用途，未编译内核或 U-Boot |
| [`advanced.md`](docs/build-framework/commands/advanced.md) | Advanced commands | 高级 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对烧录覆盖警告、构建及补丁示例，未执行写盘或降级 |

### 构建选项

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`index.md`](docs/build-framework/switches/index.md) | Build switches | 概览 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |
| [`target.md`](docs/build-framework/switches/target.md) | Target | 构建目标 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |
| [`image-type.md`](docs/build-framework/switches/image-type.md) | Image | 镜像类型 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |
| [`image-contents.md`](docs/build-framework/switches/image-contents.md) | Contents | 镜像内容 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |
| [`branding.md`](docs/build-framework/switches/branding.md) | Branding | 品牌定制 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |
| [`kernel-uboot.md`](docs/build-framework/switches/kernel-uboot.md) | Kernel | 内核 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |
| [`filesystem.md`](docs/build-framework/switches/filesystem.md) | Filesystem | 文件系统 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对加密和分区选项，按 Dropbear 手册更正公钥说明，未实测加密镜像 |
| [`host-docker.md`](docs/build-framework/switches/host-docker.md) | Host | 构建主机 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |
| [`proxies-mirrors.md`](docs/build-framework/switches/proxies-mirrors.md) | Mirrors | 镜像站 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |
| [`apt-cache.md`](docs/build-framework/switches/apt-cache.md) | Apt | Apt | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |
| [`performance.md`](docs/build-framework/switches/performance.md) | Performance | 性能 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |
| [`patching.md`](docs/build-framework/switches/patching.md) | Patching | 补丁 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对补丁选项，修复用户补丁小节链接，未执行补丁流程 |
| [`diagnostics.md`](docs/build-framework/switches/diagnostics.md) | Diagnostics | 诊断 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`user-configurations.md`](docs/build-framework/user-configurations.md) | User configurations | 用户配置 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对用户补丁优先级、配置路径和示例，未执行定制构建 |

### 扩展

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`index.md`](docs/build-framework/extensions/index.md) | Extensions | 概览 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |
| [`hooks.md`](docs/build-framework/extensions/hooks.md) | Extension Hooks | 钩子 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对生成内容的钩子名、变量和代码，标注两处上游描述疑点，未执行钩子 |
| [`list.md`](docs/build-framework/extensions/list.md) | Extensions Reference | 参考 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对扩展名、配置项和支持范围，标注一条不完整的上游描述，未运行扩展 |
| [`kernel-rust.md`](docs/build-framework/extensions/kernel-rust.md) | Extension: kernel-rust | kernel-rust | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已按上游核对术语、参数、代码和旧锚点，未执行实际构建或配置 |
| [`ccache-remote.md`](docs/build-framework/extensions/ccache-remote.md) | Extension: ccache-remote | ccache-remote | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对缓存配置、发现顺序与认证提醒，未部署缓存服务 |

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`desktops.md`](docs/build-framework/desktops.md) | Desktops | 桌面环境 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对 YAML、桌面档位、权限通配符和旧锚点，未运行安装流程或审计工作流 |
| [`board-configuration.md`](docs/build-framework/board-configuration.md) | Board configuration | 开发板配置 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对变量、默认值、单位、示例和旧锚点，未在板卡上验证配置 |
| [`bootscript-templating.md`](docs/build-framework/bootscript-templating.md) | Bootscript templating | 启动脚本模板 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对模板变量、加载步骤和链接，未在板卡上运行 |
| [`adding-a-board.md`](docs/build-framework/adding-a-board.md) | Adding a new board or board family | 添加开发板 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对板型配置字段、后缀和构建示例，未构建板卡镜像 |
| [`testing-with-qemu.md`](docs/build-framework/testing-with-qemu.md) | Testing with QEMU | 使用 QEMU 测试 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已核对 QEMU 参数和端口转发说明，未启动虚拟机 |

---

## 项目状态

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`index.md`](docs/status/index.md) | Project status | 概览 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照上游校对报告说明及卡片链接；构建及预览通过。 |
| [`wifi-performance.md`](docs/status/wifi-performance.md) | Wi-Fi performance | Wi-Fi 性能 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对测试步骤、方向、单位与测量数据；未重跑吞吐量测试。 |
| [`board-tests.md`](docs/status/board-tests.md) | Tested boards | 已测试的开发板 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对测试图例、板型、表格数值与功耗图数据；测试结果沿用上游快照，未重跑。 |
| [`boards.md`](docs/status/boards.md) | Datacenter boards | 数据中心开发板 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对清单说明、状态数量、板型和表格行；沿用上游快照，未重新扫描。 |
| [`mirrors.md`](docs/status/mirrors.md) | Mirrors | 镜像站 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分发流程、各站点地址和服务标记；未实测镜像站性能。 |
| [`download-images.md`](docs/status/download-images.md) | Download images | 镜像下载 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对镜像渠道、版本、异常分类及计数；沿用上游快照，未重新抓取。 |
| [`package-repository.md`](docs/status/package-repository.md) | Package repository | 软件包仓库 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对发行套件、内核版本、表格及头文件包异常；沿用上游快照，未重新查询仓库。 |
| [`build-machinery.md`](docs/status/build-machinery.md) | Build machinery | 构建基础设施 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对按需启动说明、服务器标识及容量；沿用上游快照，未验证在线状态。 |

---

## 社区

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`forums.md`](docs/community/forums.md) | forums | 论坛 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对论坛入口和截图，汉化页面元信息及图片说明；预览通过。 |
| [`chat.md`](docs/community/chat.md) | Social media | 聊天与社交 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 对照 IRC 端口、NickServ 注册、频道转发和常见问题；未实际加入频道。 |
| [`github.md`](docs/community/github.md) | Main project repositories | GitHub | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对各项目仓库、每日及每周构建入口和应用清单；预览通过。 |

---

## 参与贡献

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`index.md`](docs/contribute/index.md) | Get involved | 加入项目 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分叉、拉取请求流程、角色与权限；保留旧锚点，未实际申请权限。 |

### 贡献方式

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`armbian-config.md`](docs/contribute/armbian-config.md) | Adding software title to Armbian config | 添加 armbian-config 应用 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对菜单字段、模块路径与单元测试退出状态；原表 RELEASE 示例末尾多一个引号，代码块内用成对引号，此处沿用原表；未执行示例。 |
| [`run-a-mirror.md`](docs/contribute/run-a-mirror.md) | Run a mirror | 运行镜像站 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对同步模块、容量与 cron 间隔；未实际同步镜像。 |
| [`run-a-build-server.md`](docs/contribute/run-a-build-server.md) | Run a build server | 运行构建服务器 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对硬件要求、带宽与 SSH 授权示例；未配置实际服务器。 |

### 开发板维护者

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`board-support-rules.md`](docs/contribute/board-support-rules.md) | Board Support Rules | 开发板支持规则 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对支持资格和降级条件；上游本页写社区维护镜像每日构建，发布模式和发布自动化写每周，保留各页原意。 |
| [`board-maintainer.md`](docs/contribute/board-maintainer.md) | Become a board maintainer | 成为开发板维护者 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对申请资格、签署候选版本及问题优先级；未实际申请或执行硬件测试。 |

### 成员访问

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`storage.md`](docs/contribute/storage.md) | Member storage | 成员存储 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 SFTP 端口、SSH 认证和公开范围；未连接上游存储。 |
| [`datacenter.md`](docs/contribute/datacenter.md) | Datacenter access | 数据中心访问 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对 VPN 认证顺序、SSH 密钥与板型清单链接；未连接上游实验室或重写镜像。 |

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`automation.md`](docs/contribute/automation.md) | Release automation | 发布自动化（CI） | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对清单来源、调度 UTC 时间、角色权限和发布选项；未运行上游 CI 或发布工作流。 |

---

## 未单独列在网站导航中的页面

### `.`

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`Development-Code_Review_Procedures_and_Guidelines.md`](docs/Development-Code_Review_Procedures_and_Guidelines.md) | Development-Code_Review_Procedures_and_Guidelines | 开发代码审查流程与指南 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 逐段核对贡献权限、审查与合并要求；保留原 HTML 结构、锚点和链接；严格构建及预览通过。 |
| [`Quick_facts.md`](docs/Quick_facts.md) | Quick Facts | 快速了解 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对项目定位、硬件范围和主要特点；沿用历史基线的数据与定位，预览通过。 |
| [`README.md`](docs/README.md) | README | 文档说明 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 已翻译目录占位说明；该源码文件按 mkdocs.yml 排除，未生成网页。 |

### `releases`

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`25.11.md`](docs/releases/25.11.md) | Armbian 25.11.1 | Armbian 25.11.1 发布说明 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对版本、日期、作者、链接、代码片段和旧锚点；变更标题由离线模型初译，经规则校验和抽查修订。 |
| [`25.2.md`](docs/releases/25.2.md) | Armbian 25.2.2 | Armbian 25.2.2 发布说明 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对版本、日期、作者、链接、代码片段和旧锚点；变更标题由离线模型初译，经规则校验和抽查修订。 |
| [`25.5.md`](docs/releases/25.5.md) | Armbian 25.5.1 | Armbian 25.5.1 发布说明 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对版本、日期、作者、链接、代码片段和旧锚点；变更标题由离线模型初译，经规则校验和抽查修订。 |
| [`25.8.md`](docs/releases/25.8.md) | Armbian 25.8.1 | Armbian 25.8.1 发布说明 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对版本、日期、作者、链接、代码片段和旧锚点；变更标题由离线模型初译，经规则校验和抽查修订。 |
| [`26.11.md`](docs/releases/26.11.md) | Armbian 26.11.3 | Armbian 26.11.3 发布说明 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对版本、日期、作者、链接、代码片段和旧锚点；变更标题由离线模型初译，经规则校验和抽查修订。 |
| [`26.2.md`](docs/releases/26.2.md) | Armbian 26.2.1 | Armbian 26.2.1 发布说明 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对版本、日期、作者、链接、代码片段和旧锚点；变更标题由离线模型初译，经规则校验和抽查修订。 |
| [`26.5.md`](docs/releases/26.5.md) | Armbian 26.5.1 | Armbian 26.5.1 发布说明 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对版本、日期、作者、链接、代码片段和旧锚点；变更标题由离线模型初译，经规则校验和抽查修订。 |
| [`26.8.md`](docs/releases/26.8.md) | Armbian 26.8.3 | Armbian 26.8.3 发布说明 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对版本、日期、作者、链接、代码片段和旧锚点；变更标题由离线模型初译，经规则校验和抽查修订。 |
| [`history.md`](docs/releases/history.md) | Armbian release history | Armbian 发布历史 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对版本、日期、作者、链接、代码片段和旧锚点；变更标题由离线模型初译，经规则校验和抽查修订。保留原文信息不足的专名和片段。 |

### `software`

| 页面 | 原文标题 | 中文标题 | 状态 | 开始日期 | 完成日期 | 对应上游版本 | 备注 |
|---|---|---|---|---|---|---|---|
| [`armbian.md`](docs/software/armbian.md) | Armbian infrastructure services | Armbian 基础设施服务 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`backup.md`](docs/software/backup.md) | Backup solutions for your data | 备份工具 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`containers.md`](docs/software/containers.md) | Docker containerization and KVM virtual machines | 容器与虚拟机 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`database.md`](docs/software/database.md) | SQL database servers and web interface managers | 数据库 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`dev-tools.md`](docs/software/dev-tools.md) | Applications and tools for development | 开发工具 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`dns.md`](docs/software/dns.md) | Network-wide ad blockers servers | DNS 广告拦截 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`downloaders.md`](docs/software/downloaders.md) | Download apps for movies, TV shows, music and subtitles | 下载工具 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`finance.md`](docs/software/finance.md) | Manage your finances | 财务 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`gaming.md`](docs/software/gaming.md) | Game clients and compatibility tools | 游戏 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`home-automation.md`](docs/software/home-automation.md) | Home Automation for control home appliances | 智能家居 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`management.md`](docs/software/management.md) | Remote File & Management tools | 管理工具 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`media.md`](docs/software/media.md) | Media servers, organizers and editors | 影音媒体 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`monitoring.md`](docs/software/monitoring.md) | Real-time monitoring, collecting metrics, up-time status | 监控 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`netconfig.md`](docs/software/netconfig.md) | Console network tools for measuring load and bandwidth | 网络工具 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`printing.md`](docs/software/printing.md) | Tools for printing and 3D printing | 打印 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`vpn.md`](docs/software/vpn.md) | Virtual Private Network tools | 虚拟专用网络 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
| [`web-hosting.md`](docs/software/web-hosting.md) | Web server, LEMP, reverse proxy, Let's Encrypt SSL | 网站托管 | 已完成 | 2026-12-31 | 2026-12-31 | `7078ced` | 核对分类说明、应用条目及链接；严格构建和预览通过。 |
