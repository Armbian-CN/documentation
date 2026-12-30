---
title: "Steam"
seo_title: "在 Armbian 上安装 Steam"
description: "在 Armbian 上安装和运行 Steam。为 arm64 和 amd64 安装 Steam。适用于 ARM64 和 x86 单板计算机。"
image: /images/STM001.png
category: "Gaming"
comments: true
---
# Steam


<!--- section image START from tools/include/images/STM001.png --->
![Steam](/images/STM001.png){ .app-logo }
<!--- section image STOP from tools/include/images/STM001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · :material-book-open-variant:{ title="文档" } [文档](https://github.com/armbian/configng/issues/941)


<!--- header START from tools/include/markdown/STM001-header.md --->
适用于 **arm64** 和 **amd64** 的 Steam。

在 arm64 上，安装器会将 Valve 的 linuxarm64 公开测试版客户端下载到桌面用户的主目录。原生 x86_64 Linux 游戏使用 Steam 随附的 FEX 工具。安装器将 FEX 官方 Arch 根文件系统解包到 `~/.local/share/fex-emu/RootFS/ArchLinux`，并在 FEX 工具使用的 `/usr/share/guestos/fex-mesa` 创建指向该目录的链接。此流程无需另外安装 FEX 软件包。Windows 游戏使用 Proton 目录内附带的 FEX 构建。Proton-CachyOS 和 Proton-GE 是可选菜单项，各自在 `compatibilitytools.d` 中安装最新的 arm64 版本。FEX 来宾系统路径由全系统共用，因此使用这种配置时，每台系统仅有一个用户可以运行 x86_64 游戏。

在 amd64 上，安装器会添加 Valve 签名的 apt 仓库，安装官方 `steam-launcher` 软件包以及 `steam-libs-amd64` 和 `steam-libs-i386` 元软件包。仓库密钥的指纹必须与 Valve 发布的指纹一致才会被接受。apt 随后使用签名索引核验 `.deb` 文件。客户端首次启动时会下载 Steam 的其余组件。32 位库需要启用 i386 架构，移除后仍保持启用。Proton-CachyOS 和 Proton-GE 沿用 arm64 上的菜单项，但使用 x86_64 发布归档。

<!--- header STOP from tools/include/markdown/STM001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Gaming → Steam**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://github.com/armbian/configng/issues/941)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd STM001
~~~


<!--- footer START from tools/include/markdown/STM001-footer.md --->
=== "安装内容"

    **arm64**

    - 根据 `linuxarm64` 公开测试版清单，将 Steam 客户端安装到 `~/.local/share/Steam`。
    - 安装用于启动 `steamrtarm64/steam` 的桌面启动器。
    - 将 FEX 官方 Arch 根文件系统解包到 `~/.local/share/fex-emu/RootFS/ArchLinux`，并在 `/usr/share/guestos/fex-mesa` 创建链接，以启动 x86_64 Linux 游戏。
    - 仅在选择相应菜单项时安装 Proton-CachyOS 和 Proton-GE。各自安装最新 arm64 发布版本，并替换同工具的旧副本。

    宿主机软件包提供 `libibus` 和 `libva`，安装器无需下载 steamrt3 的 tar 压缩包。FEX 发布新镜像时，**Update Steam（更新 Steam）**会刷新 FEX 根文件系统。Proton 工具仅在已经安装时更新。

    **amd64**

    - 来自 `https://repo.steampowered.com/steam/` 的 Valve `steam-launcher` 软件包
    - `steam-libs-amd64` 和 `steam-libs-i386`
    - 尚未启用 i386 时，添加该 dpkg 架构。
    - 仅在选择相应菜单项时安装 Proton-CachyOS 和 Proton-GE。各自将最新的通用 x86_64 版本安装到 `compatibilitytools.d`，并替换同工具的旧副本。

    **Update Steam（更新 Steam）**会升级启动器软件包，并仅更新已安装的 Proton 工具。启动 Steam 客户端后，它仍会自行更新。

=== "首次启动"

    在 arm64 上，如果桌面用户已有图形会话，安装时会运行一次 `steam -deckard -exitsteam` 来引导初始化客户端，然后退出。菜单项本身不使用 `-deckard`。通过 SSH 操作且无显示时会跳过这一步。从菜单启动 Steam 并登录。首次启动游戏时，Steam 会下载适用于 arm64 的 Steam Linux Runtime 4.0。

    在 amd64 上，从菜单启动 Steam 并登录。官方软件包会在首次启动时下载客户端。

=== "移除与彻底清除"

    - **Remove Proton-CachyOS** 或 **Remove Proton-GE** 会从本机删除相应的兼容工具，保留游戏和客户端。各项仅在对应工具已安装时显示。
    - **Remove（移除）**在 arm64 上删除客户端及 Proton-CachyOS 或 Proton-GE 目录，保留游戏、用户数据和 FEX 根文件系统。在 amd64 上则移除 `steam-launcher`、库的元软件包以及 Proton-CachyOS 或 Proton-GE 目录，保留游戏、用户数据和 Valve apt 仓库，供以后重新安装时使用。
    - **Purge（彻底清除）**会删除 `~/.local/share/Steam` 和 `~/.steam`。如果解包后的 FEX 根文件系统及 `libvpx.so.6` 兼容链接是由此模块创建的，也会一并删除。在 amd64 上，还会移除启动器软件包、Valve apt 源及仓库密钥。i386 架构仍保持启用。

<!--- footer STOP from tools/include/markdown/STM001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_steam install` |
| 更新 | `armbian-config --api module_steam update` |
| 移除 Steam 客户端 | `armbian-config --api module_steam remove` |
| 彻底清除 Steam、游戏和用户数据 | `armbian-config --api module_steam purge` |
| 查看状态 | `armbian-config --api module_steam status` |
| 查看帮助 | `armbian-config --api module_steam help` |
| 安装或更新 Proton-CachyOS | `armbian-config --api module_steam proton-cachyos` |
| 安装或更新 Proton-GE | `armbian-config --api module_steam proton-ge` |
| 移除 Proton-CachyOS | `armbian-config --api module_steam proton-cachyos-remove` |
| 移除 Proton-GE | `armbian-config --api module_steam proton-ge-remove` |
| 查看 Proton-CachyOS 状态 | `armbian-config --api module_steam proton-cachyos-status` |
| 查看 Proton-GE 状态 | `armbian-config --api module_steam proton-ge-status` |

---

_本应用归入 Armbian [游戏](/software/gaming/) 分类。_
