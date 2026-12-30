---
seo_title: "Armbian 首次启动配置：预设密码、IP 和 Wi-Fi"
description: "通过 .not_logged_in_yet 文件或远程配置，自动设置设备首次启动时的 root 密码、IP 地址和 Wi-Fi。"
---

# 首次启动自动配置 { #automatic-first-boot-configuration }

## 从本地文件读取预设 { #reading-presets-from-local-config }

设备可以在首次启动时自动设置 root 密码、IP 地址和无线网络等信息。

将镜像写入启动介质后，挂载其文件系统，把配置写入 `/root/.not_logged_in_yet`。

???+ tip
    也可在写入镜像前先挂载镜像并编辑该文件。

## 加载远程配置 { #loading-a-remote-config }

也可以从远程服务器加载预设。这种情况下，本地配置文件**只应包含**以下指令。实际部署时请使用可信的 HTTPS 地址，避免通过明文 HTTP 传输密码等信息。

```bash title="/root/.not_logged_in_yet"
PRESET_CONFIGURATION="http://path/to/config/file"
```

## 配置指令 { #configuration-directives }

- 配置文件中的指令采用 `key="value"` 格式。
- 在首次启动时，系统会在控制台自动登录 root 并应用预设。无显示器的设备也可完成配置，无需人工登录。
- 设置了 `PRESET_ROOT_PASSWORD` 或 `PRESET_USER_NAME` 后，首次登录将以**无人值守**方式运行。未设置的指令使用默认值（见下表），但缺少用户名、密码或姓名时仍会询问。完全无人值守至少要设置 `PRESET_ROOT_PASSWORD`、`PRESET_USER_NAME`、`PRESET_USER_PASSWORD` 和 `PRESET_DEFAULT_REALNAME`。
- 如果上述两项都没有设置，首次登录仍会交互进行。指令缺失或被注释时，向导会询问对应信息。
- [Armbian Imager](https://github.com/armbian/imager) 会根据首次启动设置生成此文件。

!!! caution
    本工具不会验证网络配置。参数错误可能导致设备无法联网。
    Armbian 支持 [Netplan](https://netplan.io)，并推荐优先使用它配置网络。
    配置示例见 [Netplan 指南](https://netplan.readthedocs.io/en/stable/examples/)。
    Netplan 配置保存在 `/etc/netplan/`。

| 配置指令 | `[默认值]` \| `选项` | 说明 |
| :---------------------- | :-------------- | :----------- |
| `PRESET_CONFIGURATION` | `http://path/to/config/file` | 参见[加载远程配置](#loading-a-remote-config)。 |
| `PRESET_NET_CHANGE_DEFAULTS` | `[0]` \| `1` | 更改默认网络设置，未设置时**不修改网络配置**。 |
| `PRESET_NET_ETHERNET_ENABLED` | `0` \| `1` | 启用以太网。如果启用了 Wi-Fi，则忽略此设置。 |
| `PRESET_NET_WIFI_ENABLED` | `0` \| `1` | 启用 Wi-Fi，**优先于以太网**。 |
| `PRESET_NET_WIFI_SSID` | `MySSID` | Wi-Fi 网络名称（SSID）。 |
| `PRESET_NET_WIFI_KEY` | `MyWPA-PSK` | Wi-Fi 预共享密钥（密码），**以明文保存**。 |
| `PRESET_NET_WIFI_COUNTRYCODE` | `CC` | Wi-Fi **必填**的国家或地区代码，如 `GB`、`US`、`DE`。参见 [ISO 3166-1 alpha-2 列表](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)。 |
| `PRESET_CONNECT_WIRELESS` | `Y` \| `n` | 首次登录未联网且有无线网卡时，回答「是否通过无线网络连接？」。`n` 跳过，无人值守时默认为 `n`。 |
| `PRESET_NET_USE_STATIC` | `[0]` \| `1` | 启用静态 IP，默认用 DHCP。<br>`PRESET_NET_WIFI_ENABLED=1` 时用于 Wi-Fi，以太网仍用 DHCP，否则用于以太网。只能给一个接口设置静态地址。<br>缺少任何必填的静态网络参数都会导致配置无效。 |
| `PRESET_NET_STATIC_IP` | `xxx.xxx.xxx.xxx` | 点分十进制静态 IPv4 地址。<br>须是网关同一子网内的主机地址，例如在 `/24` 中避开网络地址 `.0` 和广播地址 `.255`。 |
| `PRESET_NET_STATIC_MASK` | `xxx.xxx.xxx.xxx` | 子网掩码，常用值为 `255.255.255.0`。 |
| `PRESET_NET_STATIC_GATEWAY` | `xxx.xxx.xxx.xxx` | 默认网关地址。 |
| `PRESET_NET_STATIC_DNS` | `x.x.x.x x.x.x.x` | DNS 服务器，以空格或逗号分隔。例如 Cloudflare 的 `1.1.1.1 1.0.0.1` 或 Google 的 `8.8.8.8 8.8.4.4`。 |
| `SET_LANG_BASED_ON_LOCATION` | `Y` \| `n` | 是否按所在地设置用户语言，无人值守时默认为 `Y`。 |
| `PRESET_LOCALE` | `locale` | 区域设置，例如 `en_GB.UTF-8`、`de_DE.UTF-8`、`zh_TW.UTF-8`。未设置时，无人值守流程会选用检测到的地区中第一项可用的区域设置。 |
| `PRESET_TIMEZONE` | `timezone` | 时区，例如 `Etc/UTC`。未设置时使用检测到的时区，检测失败则保留镜像的时区。 |
| `PRESET_KEYBOARD_LAYOUT` | `layout` | XKB 键盘布局名，例如 `us`、`de`、`gb`，为控制台和 X11 写入 `/etc/default/keyboard`。未设置时，首次登录只在本地控制台询问，或在无人值守时保留镜像的布局。 |
| `PRESET_KEYBOARD_VARIANT` | `variant` | XKB 键盘布局变体，例如 `nodeadkeys`。仅与 `PRESET_KEYBOARD_LAYOUT` 配合使用。 |
| `PRESET_ROOT_PASSWORD` | `[1234]` \| `password` | `root` 的预设密码。**以明文保存**，建议使用 SSH 密钥。 |
| `PRESET_ROOT_KEY` | `https://path/to/key.file` | 从指定 URL 为 `root` 获取公钥。响应中必须包含公钥。下载失败时会告警，但首次登录流程会继续。 |
| `PRESET_DISABLE_ROOT_SSH_PASSWORD` | `yes` \| `[no]` | `yes`：`root` 只可通过 SSH 公钥登录，除非 `sshd_config` 的 `Match` 块对该客户端启用了 root 密码登录。必须有适用于 `root` 的有效公钥（来自 `PRESET_ROOT_KEY`、`PRESET_USER_KEY` 或从前已存在的密钥），并且公钥不能带 `from=`、`command=` 等选项。没有满足条件的公钥时会保留密码登录并告警。<br>不设置时不会更改 `root` 的 SSH 密码登录。图形和文本向导默认启用这一限制。 |
| `PRESET_USER_NAME` | `username` | 要创建的用户名。 |
| `PRESET_USER_PASSWORD` | `password` | 新用户的预设密码。**以明文保存**，建议使用 SSH 密钥。 |
| `PRESET_USER_KEY` | `https://path/to/key.file` | 获取新用户的公钥，也可用于登录 `root`。<br>支持 `file://` URL，首次启动向导会用此方式传入所查找账户的公钥。<br>响应中必须有公钥。下载失败时会告警，仍会创建用户，但不会安装该公钥。 |
| `PRESET_DOTFILES_URL` | `https://host/user/armbian-dotfiles.git` | 含 dotfiles 的公开 Git 仓库。`armbian-dotfiles init` 将其克隆到 `~/.armbian-dotfiles`，再把文件复制到新用户的主目录。需要 `git`。 |
| `PRESET_GIT_ACCOUNT` | `host/user` | 首次启动向导使用的 Git 账户，仅供参考。 |
| `PRESET_GIT_EMAIL` | `email` | 未登录 GitHub 时，用于设置新用户的 `git` `user.email`，并用姓名设置 `user.name`。dotfiles 中的设置会保留。对于查找到的账户，向导会使用其公开邮箱或 GitHub noreply 地址。 |
| `PRESET_GIT_HOME` | | 由向导在登录 GitHub 后设置。包括用于提交签名的设备 SSH 密钥。如果启用了「从此设备推送」，还会配置推送权限及 GitHub CLI 登录。请勿手动设置。 |
| `PRESET_DEFAULT_REALNAME` | `Real Name` | 新用户的姓名。 |
| `PRESET_USER_SHELL` | `shell` | 目前支持 `bash`（默认）和 `zsh`（需 `armbian-zsh`）。无人值守时默认使用 `bash`。 |

## 配置示例 { #sample-config-file }

可将下列配置作为模板，按实际网络、账户和语言环境修改。

```bash title="/root/.not_logged_in_yet"
#/root/.not_logged_in_yet
# Network Settings
PRESET_NET_CHANGE_DEFAULTS="1"
## Ethernet
PRESET_NET_ETHERNET_ENABLED="1"     #   Ignored due to WiFi
## WiFi
PRESET_NET_WIFI_ENABLED="1"
PRESET_NET_WIFI_SSID="MySSID"
PRESET_NET_WIFI_KEY="MyWiFiKEY"
PRESET_NET_WIFI_COUNTRYCODE="GB"
PRESET_CONNECT_WIRELESS="n"
## Static IP
PRESET_NET_USE_STATIC="1"
PRESET_NET_STATIC_IP="192.168.0.100"
PRESET_NET_STATIC_MASK="255.255.255.0"
PRESET_NET_STATIC_GATEWAY="192.168.0.1"
PRESET_NET_STATIC_DNS="8.8.8.8 8.8.4.4"

# System
SET_LANG_BASED_ON_LOCATION="y"
PRESET_LOCALE="en_US.UTF-8"
PRESET_TIMEZONE="Etc/UTC"

# Root
PRESET_ROOT_PASSWORD="RootPassword"
PRESET_ROOT_KEY=""
# "yes" needs a key in PRESET_ROOT_KEY or PRESET_USER_KEY: else root keeps password login
PRESET_DISABLE_ROOT_SSH_PASSWORD="no"

# User
PRESET_USER_NAME="armbian"
PRESET_USER_PASSWORD="UserPassword"
PRESET_USER_KEY=""
PRESET_DOTFILES_URL=""
PRESET_DEFAULT_REALNAME="Armbian user"
PRESET_USER_SHELL="bash"
```

???+ tip

    如需在构建镜像时预置首次启动配置，可参阅[相关 GitHub 拉取请求](https://github.com/armbian/build/pull/6194)。

    简要步骤：

    1. 用 `cp extensions/preset-firstrun.sh userpatches/extensions/` 复制模板。
    2. 按实际需要编辑 `userpatches/extensions/preset-firstrun.sh`。
    3. 构建 Armbian 镜像时附加参数 `ENABLE_EXTENSIONS=preset-firstrun`。

## 初始化脚本 { #provisioning-script }

无论首次登录是手动完成还是自动完成，登录成功后都会以 root 身份执行一次 `/root/provisioning.sh`。可用它安装软件包、配置系统或启用服务等。

以下示例会更新软件包列表、安装 htop 并设置主机名。


```bash title="/root/provisioning.sh"
#!/bin/bash
set -e
echo "Provisioning started"
apt update && apt install -y htop
hostnamectl set-hostname my-device
echo "Provisioning complete"
```
