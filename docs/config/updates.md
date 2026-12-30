---
seo_title: "更新和升级 Armbian"
description: "使用 armbian-config 安装 Armbian 系统更新，并了解 Debian 与 Ubuntu 跨版本升级的选项和风险。"
comments: true
---

# 系统更新 { #os-updates }


操作系统更新与发行版升级

## 固件更新 { #firmware }


启用 Armbian 固件更新


<!--- section image START from tools/include/images/UPD001.png --->
![固件更新](/images/UPD001.png)
<!--- section image STOP from tools/include/images/UPD001.png --->


<!--- header START from tools/include/markdown/UPD001-header.md --->
此项控制软件包管理器是否锁定 Armbian 的内核、U-Boot 和固件软件包。解除锁定后，常规的 `apt update` 和 `apt upgrade` 流程可以更新这些包；锁定后则保留现有版本。

<!--- header STOP from tools/include/markdown/UPD001-header.md --->


~~~ bash title="固件更新"
armbian-config --cmd UPD001
~~~


~~~ bash title="禁用 Armbian 固件更新"
armbian-config --cmd UPD002
~~~



## 滚动仓库 { #rolling }


将系统切换到滚动软件包仓库


<!--- header START from tools/include/markdown/ROLLIN-header.md --->
每日滚动仓库直接提供开发分支中的软件包，更新较频繁。它能较早提供新功能、修复和硬件支持改进，但也可能引入不稳定或功能回退。适合测试、开发和愿意承担稳定性风险的用户。

<!--- header STOP from tools/include/markdown/ROLLIN-header.md --->


~~~ bash title="滚动仓库"
armbian-config --cmd ROLLIN
~~~


## 稳定仓库 { #stable }


将系统切换到稳定软件包仓库


<!--- header START from tools/include/markdown/STABLE-header.md --->
稳定仓库提供经过测试的软件包，适合生产环境。更新以长期可靠性和降低风险为优先，只在充分测试后引入关键修复与必要改进。

<!--- header STOP from tools/include/markdown/STABLE-header.md --->


~~~ bash title="稳定仓库"
armbian-config --cmd STABLE
~~~


## 升级到稳定发行版 { #stable-distro-upgrade }


升级到较新的稳定版或 LTS


<!--- header START from tools/include/markdown/STD001-header.md --->
此选项将系统升级到较新的稳定版 Debian 或 Ubuntu，获得更新的软件包、安全修复和缺陷补丁。升级过程仍有以下风险。

!!! warning "跨版本升级到稳定版的风险"

    发行版跨版本升级为实验功能，**Armbian 不提供支持**，请自行评估其风险。

    即使是稳定版之间的升级，例如 **Debian Bookworm → Trixie** 或 **Ubuntu Jammy → Noble**，也可能出现：

    - **依赖关系损坏**：部分软件包可能无法升级或被移除。
    - **配置被覆盖**：本地改动可能被默认配置替换。
    - **服务中断**：升级失败后可能需要进入控制台、手动恢复或重新安装。

    Armbian 将上游 Debian 或 Ubuntu 与板级支持包集成。部分设备在升级后可能遇到兼容性问题。

<!--- header STOP from tools/include/markdown/STD001-header.md --->


~~~ bash title="升级到稳定发行版"
armbian-config --cmd STD001
~~~


<!--- footer START from tools/include/markdown/STD001-footer.md --->
建议做法

1. **备份数据**，包括系统和配置。
2. **先在备用设备或 SD 卡上测试**，再升级生产系统。
3. **阅读目标发行版的官方版本说明**：
- [Armbian 常见问题：可以跨版本升级用户空间吗？](/user-guide/faq/#can-i-upgrade-my-userspace-flavor-like-bookworm-trixie-or-noble-resolute)
- [Debian 升级说明](https://www.debian.org/releases/trixie/release-notes/upgrading.en.html)
- [Ubuntu 发行版升级指南](https://documentation.ubuntu.com/server/how-to/software/upgrade-your-release/)
4. **确认可以访问控制台**（如串口、HDMI 加键盘或 SSH）。
5. 如果稳定性和可用性比保留旧环境更重要，**考虑全新安装**。

<!--- footer STOP from tools/include/markdown/STD001-footer.md --->


## 升级到非稳定发行版 { #unstable-distro-upgrade }


将发行版升级到滚动的非稳定版本


<!--- header START from tools/include/markdown/UNS001-header.md --->
非 LTS 版本适合想尝试新功能的开发者、测试者和进阶用户，不适用于生产系统。

!!! warning "升级到非稳定版的风险"

    发行版跨版本升级为实验功能，**Armbian 不提供支持**，请自行评估其风险。

    - **故障概率较高**：依赖、引导加载程序或内核可能出错。
    - **生命周期短**：通常每约 6 至 9 个月需要再次升级。
    - **功能可能尚未完成**：软件包可能还在试验阶段，或没有完整支持。
    - **Armbian 兼容性**：与板级支持包的集成测试较少。

<!--- header STOP from tools/include/markdown/UNS001-header.md --->


~~~ bash title="升级到非稳定发行版"
armbian-config --cmd UNS001
~~~


## 移除 Watchtower { #remove-watchtower }


关闭 Docker 镜像自动更新（Watchtower 已无人维护）


~~~ bash title="移除 Watchtower"
armbian-config --cmd WTC002
~~~


## 软件包更新 { #packages }


启用软件包自动更新


<!--- section image START from tools/include/images/UNAT01.png --->
![软件包更新](/images/UNAT01.png)
<!--- section image STOP from tools/include/images/UNAT01.png --->


<!--- header START from tools/include/markdown/UNAT01-header.md --->
无人值守升级可以自动安装安全更新和重要的软件包更新，无需手动操作。可配置更新范围、重启选项、通知和日志记录。

<!--- header STOP from tools/include/markdown/UNAT01-header.md --->


~~~ bash title="启用软件包自动更新"
armbian-config --cmd UNAT01
~~~


~~~ bash title="配置软件包自动更新"
armbian-config --cmd UNAT02
~~~


~~~ bash title="禁用软件包自动更新"
armbian-config --cmd UNAT03
~~~



