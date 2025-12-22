# 自动首次启动配置

## 从本地配置读取预设

可以在首次启动时自动配置设备。设置包括：root 密码、IP 地址、连接到无线网络。

将镜像烧录到启动介质后，挂载它并将包含配置的文件添加到 `/root/.not_logged_in_yet`

???+ tip
    如果更合适，您也可以在烧录之前挂载镜像并编辑它。

## 加载远程配置

也可以从远程服务器加载此配置文件，如上所述，但是您应该包含的**唯一**指令是：

```bash title="/root/.not_logged_in_yet"
PRESET_CONFIGURATION="http://path/to/config/file"
```

## 配置指令

- 此文件中的指令使用 `key="value"` 格式指定。  
- 要交互式询问值，请将其留空或注释掉该指令。  
- 对于完全无人值守的设置，请指定所有值。  

!!! caution
    不对此网络配置执行验证，错误的设置将导致网络中断。  
    Armbian 支持 [netplan.io](https://netplan.io)，这是首选的配置方法。  
    请参阅 [netplan 指南](https://netplan.readthedocs.io/en/stable/examples/) 了解各种示例配置。  
    Netplan 配置存储在 `/etc/netplan/` 中。  

| 配置指令 | `[default]` \| `option` | 说明： |
| :---------------------- | :-------------- | :----------- |
| `PRESET_CONFIGURATION` |  `http://path/to/config/file` |  请参阅 [加载远程配置](#loading-a-remote-config) |
| `PRESET_NET_CHANGE_DEFAULTS` | `[0]` \| `1` | 更改默认网络设置<br>如果未设置，**将不应用任何网络更改** |
| `PRESET_NET_ETHERNET_ENABLED` | `0` \| `1` | 启用以太网，如果启用 WiFi 则忽略 |
| `PRESET_NET_WIFI_ENABLED` | `0` \| `1` | 启用 WiFi，**优先于以太网** |
| `PRESET_NET_WIFI_SSID` | `MySSID` | WiFi SSID |
| `PRESET_NET_WIFI_KEY` | `MyWPA-PSK` | WiFi 预共享密钥（密码），**以明文存储** |
| `PRESET_NET_WIFI_COUNTRYCODE` | `CC` | 国家代码，WiFi **必需**<br>例如 `GB`、`US`、`DE`；请参阅 [Wikipedia/ISO_3166](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) |
| `PRESET_CONNECT_WIRELESS` | `Y` \| `n` | 设置为 `Y` 以使用交互模式，`n` 使用文件中的值 |
| `PRESET_NET_USE_STATIC` | `[0]` \| `1` | 使用提供的静态 IP，DHCP 是默认值<br>将**任何**值留空将导致配置损坏 |
| `PRESET_NET_STATIC_IP` | `xxx.xxx.xxx.xxx` | 静态 IPv4 地址，点分十进制表示法 |
| `PRESET_NET_STATIC_MASK` | `xxx.xxx.xxx.xxx` | 子网掩码，通常为 `255.255.255.0` |
| `PRESET_NET_STATIC_GATEWAY` | `xxx.xxx.xxx.xxx` | 默认网关地址 |
| `PRESET_NET_STATIC_DNS` | `x.x.x.x x.x.x.x` | 要使用的 DNS 服务器，用空格分隔。如果不确定：<br>CloudFlare 是 `1.1.1.1 1.0.0.1`<br>Google 是 `8.8.8.8 8.8.4.4` |
| `SET_LANG_BASED_ON_LOCATION` | `Y` \| `n` | "根据您的位置设置用户语言？" |
| `PRESET_LOCALE` | `locale` | 语言环境，例如 `en_GB.UTF-8`、`de_DE.UTF-8`、`zh_TW.UTF-8` |
| `PRESET_TIMEZONE` | `timezone` | 时区，例如 `Etc/UTC`， |
| `PRESET_ROOT_PASSWORD` | `[1234]` \| `password` | 预设 `root` 密码<br>**以明文存储**，*SSH 密钥更安全！* |
| `PRESET_ROOT_KEY` | `https://path/to/key.file` | 从指定 URL 获取 `root` 用户的公钥 |
| `PRESET_USER_NAME` | `username` | 要创建的用户名 |
| `PRESET_USER_PASSWORD` | `password` | 预设创建的用户密码<br>**以明文存储**，*SSH 密钥更安全！* |
| `PRESET_USER_KEY` | `https://path/to/key.file` | 从指定 URL 获取创建用户的公钥 |
| `PRESET_DEFAULT_REALNAME` | `Real Name` | 用于创建用户的真实姓名 |
| `PRESET_USER_SHELL` | `shell` | 目前仅支持 `bash`（默认）或 `zsh`（`armbian-zsh`） |

## 示例配置文件

以下是示例配置，可用作模板  

```bash title="/root/.not_logged_in_yet"
#/root/.not_logged_in_yet
# 网络设置
PRESET_NET_CHANGE_DEFAULTS="1"
## 以太网
PRESET_NET_ETHERNET_ENABLED="1"     #   由于 WiFi 而被忽略
## WiFi
PRESET_NET_WIFI_ENABLED="1"
PRESET_NET_WIFI_SSID="MySSID"
PRESET_NET_WIFI_KEY="MyWiFiKEY"
PRESET_NET_WIFI_COUNTRYCODE="GB"
PRESET_CONNECT_WIRELESS="n"
## 静态 IP
PRESET_NET_USE_STATIC="1"
PRESET_NET_STATIC_IP="192.168.0.100"
PRESET_NET_STATIC_MASK="255.255.255.0"
PRESET_NET_STATIC_GATEWAY="192.168.0.1"
PRESET_NET_STATIC_DNS="8.8.8.8 8.8.4.4"

# 系统
SET_LANG_BASED_ON_LOCATION="y"
PRESET_LOCALE="en_US.UTF-8"
PRESET_TIMEZONE="Etc/UTC"

# Root
PRESET_ROOT_PASSWORD="RootPassword"
PRESET_ROOT_KEY=""

# 用户
PRESET_USER_NAME="armbian"
PRESET_USER_PASSWORD="UserPassword"
PRESET_USER_KEY=""
PRESET_DEFAULT_REALNAME="Armbian user"
PRESET_USER_SHELL="bash"
```

???+ tip

    如果您想在构建时使用首次运行自动配置，[请查看此 GitHub pull request](https://github.com/armbian/build/pull/6194)。

    简而言之：

    1. 使用 `cp extensions/preset-firstrun.sh userpatches/extensions/` 复制模板
    2. 根据您的情况编辑模板 `userpatches/extensions/preset-firstrun.sh`
    3. 使用附加参数 `ENABLE_EXTENSIONS=preset-firstrun` 构建您的 Armbian 镜像

## 配置脚本

`/root/provisioning.sh` 在首次成功登录后（手动或自动）以 root 身份执行一次。它用于执行最终的系统设置任务，如安装软件包、配置系统或启用服务。

示例脚本更新软件包列表，安装 htop，设置自定义主机名。


```bash title="/root/provisioning.sh"
#!/bin/bash
set -e
echo "配置开始"
apt update && apt install -y htop
hostnamectl set-hostname my-device
echo "配置完成"
```
