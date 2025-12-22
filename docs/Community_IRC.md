---
title: Armbian 社交媒体渠道
description: 由 Armbian 项目团队维护的社交媒体渠道
---

# 社交媒体

## Armbian 在 X 和 Mastodon 上

Armbian 的简短公告通过 𝕏（原 Twitter）发布：<https://twitter.com/armbian> 和 <https://fosstodon.org/@armbian>

# IRC 频道 / Discord / Matrix

## 👏 概述

正如在[论坛](https://forum.armbian.com/topic/12803-armbian-irc-channel/)中宣布的，所有感兴趣的人都可以使用[互联网中继聊天（简称 *IRC*）](https://de.wikipedia.org/wiki/Internet_Relay_Chat)进行实时交流。
知名的 CLI IRC 客户端有 [Weechat](https://weechat.org/) 或 [Irssi](https://irssi.org/)，GUI 客户端有 [Hexchat](https://hexchat.github.io/) 或 [Konversation](https://konversation.kde.org/)。  
成熟的 Matrix 客户端：[Element](https://element.io/download) 或 [FluffyChat](https://fluffychat.im)。  

此外，也可以通过 *Discord* 或 *Matrix*（封闭测试版）进行交流。

## 🔌 如何连接

### IRC

Libera 网络：

- 服务器：`irc.libera.chat`  
- 端口：`6697` / 非加密：`6667`  
- 频道：如下所列

OFTC 网络：

- 服务器：`irc.oftc.net`  
- 端口：`6697` / 非加密：`6667`  
- 频道：仅提供 `#armbian` 和 `#armbian-announcements`

要进入主要的 `#armbian` 频道，在 Libera 上必须向 Nickserv 注册。查看 [Libera Chat 文档](https://libera.chat/guides/registration) 了解更多信息。

### Discord

只需点击这里：[https://discord.com/invite/armbian](https://discord.com/invite/armbian)  

以 `#armbian-` 开头的频道在 Discord 和 Libera IRC 之间中继，因此无论您加入 IRC 还是 Discord，两端都会收到您的消息。查看 `#welcome-and-rules` 了解更多信息。
主要的 `#armbian` 频道和 `#armbian-announcements` 在 Discord、Libera、OFTC 和 Matrix 之间中继。

### Matrix（封闭测试版）

- 服务器：`matrix.armbian.com`
- 频道：仅提供 `#armbian:matrix.armbian.com` 和 `#armbian-announcements:matrix.armbian.com`
- 要获得前者的邀请，请通过上述聊天选项或论坛等任何已知的交流方式，使用您的 Matrix 句柄 ping Lanefu 或 Werner。一旦加入，请随时自行邀请其他人。

## 🛑 规则

论坛注册条款和规则适用于我们的聊天：[https://forum.armbian.com/terms](https://forum.armbian.com/terms)

## 💬 频道（根据平台，可能只提供有限选择）

- **`#armbian`** 是项目的主要频道。问题跟踪、点对点用户支持或[即将发布的规划讨论](https://docs.armbian.com/Process_Release-Model/#release-planning)。
- **`#armbian-announcements`**：来自 Armbian 团队的重要消息。您绝对想在这里挂机。受审核的频道
- **`#armbian-devel`**：构建引擎开发主题
- **`#armbian-desktop`**：桌面环境开发
- **`#armbian-csc`** 不受支持/声明板卡讨论
- **`#armbian-allwinner`** Allwinner 相关 SoC 讨论
- **`#armbian-amlogic`** Amlogic 相关 SoC 讨论
- **`#armbian-broadcom`** Broadcom 相关 SoC 讨论
- **`#armbian-rockchip`** Rockchip 相关 SoC 讨论
- **`#armbian-offtopic`** 一般闲聊，不适合其他频道的内容
- **`#armbian-commits`** 每当与 [Github 上的仓库](https://github.com/armbian/) 发生新的交互时，都会发布公告。受审核的频道

## 👮 服务

除了 IRC 提供的服务（如 Nickserv 或 Chanserv）外，Armbian 还设置了一些自己的服务（仅在 Libera 上）。  

**`ArmbianGithub`**

- 用于填充 #armbian-commits 频道

**`DC-IRC`**

- 用于在 IRC 网络和 Discord 之间中继消息。适用于所有以 `#armbian-` 开头的频道以及 `#armbian`。

**`ArmbianHelper`**

- 允许通过 Google API 搜索论坛（虽然不是很精确）
  - 示例：`,g Allwinner H6 panfrost`
- 一些其他小命令，主要由工作人员使用或不需要介绍
  - `.nonprofit`, `.sed`, `.contribute`, `.rtfm`, `.fortune`, `.sunxi`, `.meson`, `help`, `help irc`, `.tvboxes`
- 为非英语母语者提供翻译
  - 只需在句子开头使用 `--`，机器人就会将您的消息从任何源语言翻译成英语。  
          *注意*：此服务将按需手动激活（例如计划会议），因为其后端会产生成本。

## ❔ 常见问题

- 为什么频道里有很多人但没有人说话？  
  - 对于社区 IRC 频道来说，人们只是在那里*挂机*是很常见的。许多人还使用所谓的 IRC 弹跳器 <https://en.wikipedia.org/wiki/BNC_(software>) 来保持与频道的连接，就像答录机一样。

- 我写了"Hi"但没有人回答。我如何在那里获得支持？
  - 可能当时周围没有人。请记住，所有用户分布在全球各地，因此生活在许多不同的时区。  
  常见的习惯是简单地陈述您的问题或问题，然后耐心等待答案。根据复杂程度，这可能需要几个小时，因为大多数 Armbian 贡献者只在特定的板卡系列方面有详细知识。
- 聊天历史也是公开的吗？
  - 是的。所有对话都被记录。这些日志对公众开放。您可以在这里找到它们：[http://irc.armbian.com](http://irc.armbian.com)
- 为什么有些人有奇怪的主机名，如 `@armbian/staff/lanefu` 或 `@user/username`？
  - 这些*主机名*是所谓的项目关联伪装。这些用于显示用户与特定项目的关联及其在该项目中的角色。
- 我也可以拥有这个吗？
  - 是的。可以通过[论坛](https://forum.armbian.com/profile/9032-werner/)或 IRC 向 *Werner* 申请 Armbian 关联伪装。如果您是论坛中的知名成员、通过 Github 贡献或向项目捐赠，通常会获得批准。请确保您事先已向 Nickserv 确认身份。  
- 如何保护我的昵称，使没有人可以冒充我？  
  - 在 Libera 的 Nickserv 服务中注册您的昵称。查看 [https://libera.chat/guides/registration](https://libera.chat/guides/registration)  
    尽管这不是强制性的，但您应该注册并向服务确认身份，因为其他频道可能不允许未注册用户聊天或加入，作为反垃圾邮件措施。
- 为什么有些用户在频道中有语音（+v）？
  - 正如[论坛](https://forum.armbian.com/topic/12803-armbian-irc-chat/?tab=comments#comment-96828)中提到的，"项目的所有贡献者，无论是论坛工作人员、Github 贡献者还是知名且长期活跃的用户"，都可以在请求时获得语音。

- 如果我离开（AFK），是否应该在昵称中添加 **away**？比如 **Werner|away**
  - 不。请按预期使用 `/away [reason]` 命令。有关说明，请查看 [ZNC Wiki](https://wiki.znc.in/Awaynick)。

## 👉 总结

如果您对 IRC 频道和/或服务有任何问题、评论，或在此文档中发现问题，或认为可以改进，请通过[论坛](https://forum.armbian.com/profile/9032-werner/)、IRC 或 Discord 与 *Werner* 联系。
