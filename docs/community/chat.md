---
title: Armbian 社交媒体频道
seo_title: "Armbian IRC、Discord 和社交媒体频道"
description: Armbian 项目团队维护的社交媒体频道
---

# 社交媒体 { #social-media }

## Armbian 的 X 和 Mastodon 账号 { #armbian-on-x-and-mastodon }

Armbian 通过 𝕏（原 Twitter）<https://twitter.com/armbian> 和 Mastodon <https://fosstodon.org/@armbian> 发布简短公告。

# IRC 和 Discord 频道 { #irc-channel-discord }

## 👏 概览 { #overview }

如[论坛公告](https://forum.armbian.com/topic/12803-armbian-irc-channel/)所述，任何感兴趣的人都可使用[互联网中继聊天（简称 IRC）](https://de.wikipedia.org/wiki/Internet_Relay_Chat)实时交流。
常见的 IRC 命令行客户端有 [Weechat](https://weechat.org/) 和 [Irssi](https://irssi.org/)，图形客户端有 [Hexchat](https://hexchat.github.io/) 和 [Konversation](https://konversation.kde.org/)。

也可通过 *Discord* 交流。

## 🔌 连接方式 { #how-to-connect }

### IRC

Libera 网络连接信息

- 服务器 `irc.libera.chat`
- 端口 `6697`（TLS，推荐）或 `6667`（未加密）
- 频道见下方列表。

请使用加密端口 `6697`。NickServ 认证会发送你的凭据，应避免使用明文端口 `6667`。若要进入 Libera 上的主频道 `#armbian`，必须先通过 NickServ 注册。详情请查阅 [Libera Chat 文档](https://libera.chat/guides/registration)。

### Discord

点击邀请链接加入 [https://discord.com/invite/armbian](https://discord.com/invite/armbian)。

以 `#armbian-` 开头的频道在 Discord 与 Libera IRC 之间转发消息。加入任一平台，另一端都能收到你的消息。详情见 `#welcome-and-rules`。
主频道 `#armbian` 和 `#armbian-announcements` 也在 Discord 与 Libera 之间转发。

## 🛑 规则 { #rules }

聊天同样适用论坛注册条款和规则 [https://forum.armbian.com/terms](https://forum.armbian.com/terms)。

## 💬 频道列表（各平台开放的频道可能不同） { #channels-depending-on-platform-only-a-limited-selection-might-be-available }

- **`#armbian`** 是项目主频道，用于跟踪问题、用户互助和讨论[即将发布的版本](https://docs.armbian.com/releases/release-model/)。
- **`#armbian-announcements`** 发布 Armbian 团队的重要消息，建议保持订阅。频道发言受管理。
- **`#armbian-devel`** 讨论构建引擎开发。
- **`#armbian-desktop`** 讨论桌面环境开发。
- **`#armbian-allwinner`** 讨论全志（Allwinner）SoC。
- **`#armbian-amlogic`** 讨论晶晨（Amlogic）SoC。
- **`#armbian-rockchip`** 讨论瑞芯微（Rockchip）SoC。
- **`#armbian-other`** 讨论其他 SoC 和 SoC 系列。
- **`#armbian-offtopic`** 用于闲聊和其他频道未涉及的话题。
- **`#armbian-commits`** 通报 [GitHub 仓库](https://github.com/armbian/)的新活动。频道发言受管理。

## 👮 服务 { #services }

除了 IRC 提供的 NickServ、ChanServ 等服务，Armbian 也在 Libera 上部署了自己的服务。

**`ArmbianGithub`**

- 向 #armbian-commits 频道推送消息。

**`DC-IRC`**

- 在 IRC 与 Discord 之间转发消息，适用于以 `#armbian-` 开头的频道以及 `#armbian`。

## ❔ 常见问题 { #faq }

- 为什么频道里人很多，却没人说话？
  - 在社区 IRC 频道里，很多人习惯保持连接。许多人也会使用 [IRC 中继代理](https://en.wikipedia.org/wiki/BNC_(software))维持连接，以便离线后查看消息。

- 我打了招呼，却没人回复。该如何求助？
  - 当时可能没人在线查看消息。用户遍布全球，处于不同的时区。
  通常可以直接描述问题，然后耐心等待。多数贡献者只熟悉特定的开发板系列，复杂问题可能需要等几小时才有答复。
- 聊天记录也公开吗？
  - 是的。所有对话都会记录并公开，可在 [http://irc.armbian.com](http://irc.armbian.com) 查看。
- 为什么有些人的主机名像 `@armbian/staff/lanefu` 或 `@user/username`？
  - 这些主机名是项目身份标识，用来显示用户所属的项目和在其中担任的角色。
- 我也能申请吗？
  - 可以。通过[论坛](https://forum.armbian.com/profile/9032-werner/)或 IRC 联系 *Werner*，申请 Armbian 项目身份标识。熟悉的论坛成员、GitHub 贡献者或项目捐赠者通常可以获得此标识。申请前请先向 NickServ 验证身份。
- 怎样保护昵称，避免被他人冒用？
  - 使用 Libera 的 NickServ 服务注册昵称。参见 [https://libera.chat/guides/registration](https://libera.chat/guides/registration)。
    即使所在频道未强制要求，也建议注册并验证身份。其他频道可能为防止垃圾消息而限制未注册用户发言或加入。
- 为什么有些用户在频道中有发言权限（+v）？
  - [论坛公告](https://forum.armbian.com/topic/12803-armbian-irc-chat/?tab=comments#comment-96828)提到，所有项目贡献者都可以申请发言权限，包括论坛工作人员、GitHub 贡献者，以及广为人知的长期活跃用户。

- 暂时离开时，需要在昵称中加上 **away** 吗，例如 **Werner|away**？
  - 请使用 `/away [reason]` 命令设置离开状态。用法见 [ZNC Wiki](https://wiki.znc.in/Awaynick)。

## 👉 联系方式 { #bottom-line }

如果你对 IRC 频道或服务有疑问或建议，发现了本文档的问题，或者想改进文档，可通过[论坛](https://forum.armbian.com/profile/9032-werner/)、IRC 或 Discord 联系 *Werner*。
