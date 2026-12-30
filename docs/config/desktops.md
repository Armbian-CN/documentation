---
seo_title: "在 Armbian 上安装桌面环境"
description: "使用 armbian-config 在 Armbian 单板计算机上安装、删除和配置 GNOME、KDE、XFCE 等桌面环境。"
comments: true
---

# 桌面环境 { #desktop }


安装、移除和配置桌面环境


<!--- header START from tools/include/markdown/Desktops-header.md --->
> *采用简洁的外观和实用的默认设置，减少不必要的软件。*

Armbian 从 Debian 和 Ubuntu 软件仓库安装上游桌面元软件包，无需依赖 Armbian 预构建的桌面软件包。

**安装档位**

桌面环境分为三个安装档位。可以直接选择档位安装，也可在安装后切换，无需重新安装桌面。

| 档位 | 内容 | 约需空间 |
|---|---|---|
| **精简** | 桌面环境、显示管理器和基础工具，不包括浏览器或办公套件。 | 约 500 MB |
| **中等** | 在精简档基础上增加浏览器、文本编辑器、计算器、图片和 PDF 查看器、媒体播放器、归档管理器及种子下载客户端。 | 约 1 GB |
| **完整** | 在中等档基础上增加 LibreOffice、GIMP、Inkscape、Thunderbird 和 Audacity。 | 约 2.5 GB |

中等档和完整档的浏览器由系统自动选择：Debian 使用 `chromium`，Debian riscv64 使用 `firefox-esr`，Ubuntu 使用 `epiphany-browser`。Ubuntu 的 `chromium` 和 `firefox` 是依赖 `snapd` 的引导包，Armbian 不预装 `snapd`。

**安装过程**

- 安装桌面元软件包（如 `xfce4` 或 `gnome-session`）、对应档位的额外软件包和当前发行版所需的专用包。
- 将桌面安装引入的软件包记录在 `/etc/armbian/desktop/<de>.packages`，所选档位记录在 `/etc/armbian/desktop/<de>.tier`。卸载或下调档位时按记录移除软件包，不会移除后来手动安装的包。
- 应用 Armbian 壁纸、图标、登录界面主题和默认用户设置。
- 配置显示管理器（LightDM、GDM3 或 SDDM），默认启用自动登录。可从桌面菜单关闭自动登录，保留桌面环境。
- 设置 Profile Sync Daemon（psd），将浏览器配置文件放在内存中，减少对闪存的写入。
- 移除部分元软件包引入的非必要组件，例如 Ubuntu 的 `apport` 崩溃报告工具和与 Snap 相关的占位包。

**安装后切换档位**

要增减额外软件包，可以在桌面菜单中选择切换档位，无需重新安装：

- 上调（精简 → 中等 → 完整）只安装目标档位新增的软件包。
- 下调（完整 → 中等 → 精简）只移除桌面安装引入且目标档位不需要的软件包。手动安装的软件包不受影响。

**网络**

一些桌面环境（如 GNOME）需要 NetworkManager。安装时会设置它与现有的 `systemd-networkd` 并存。以太网仍由 `systemd-networkd` 管理，Wi-Fi 和 VPN 由 NetworkManager 管理，以免中断现有网络配置。

**选择桌面环境**

Armbian 团队维护和测试「官方支持」的桌面，「社区维护」的桌面由社区成员维护。

| 桌面环境 | 状态 | 适用场景 | 估计内存用量（精简档） |
|---|---|---|---|
| XFCE | 官方支持 | 单板计算机、低配置设备 | 约 300 MB |
| GNOME | 官方支持 | 现代桌面、触摸屏设备 | 约 800 MB |
| Cinnamon | 官方支持 | 熟悉 Windows 布局的用户 | 约 500 MB |
| KDE Plasma | 官方支持 | 需要高度自定义的进阶用户 | 约 600 MB |
| Hyprland | 官方支持 | 偏好键盘操作和现代 Wayland 平铺布局的用户 | 约 200 MB |
| COSMIC | 官方支持 | System76 开发的现代 Wayland 桌面，支持平铺 | 约 1.4 GB |
| MATE | 社区维护 | 习惯经典 GNOME 2 布局或设备资源有限的用户 | 约 350 MB |
| i3-wm | 社区维护 | 开发者和主要使用键盘的用户 | 约 150 MB |

相较于精简档，中等档和完整档分别约增加 500 MB 和 2 GB 空间占用。实际大小取决于发行版和架构提供的软件包。

!!! warning "安装桌面环境需要较多资源"

    安装桌面需要下载和安装大量软件包。在全新的 Ubuntu 镜像上，完整档约需 2.5 GB，耗时取决于网络和设备性能。安装后需要重启。

    运行 `module_desktops remove` 可以释放磁盘空间。移除时会自动执行 `apt-get clean`。

!!! note "切换桌面"

    建议同一时间只安装一个桌面环境。安装新桌面前先卸载当前桌面，避免软件包冲突或配置混用。

<!--- header STOP from tools/include/markdown/Desktops-header.md --->

## 官方支持 { #supported }


以下桌面环境由 Armbian 团队维护和测试。

### Cinnamon


安装 Cinnamon（精简档）


<!--- album START from tools/include/images/CINM01/ --->
<div class="gallery-row" markdown>
![LightDM 登录界面](/images/CINM01/00-greeter.webp){ data-gallery="CINM01" loading=lazy }
![带面板的桌面](/images/CINM01/01-desktop.webp){ data-gallery="CINM01" loading=lazy }
![主菜单](/images/CINM01/02-menu.webp){ data-gallery="CINM01" loading=lazy }
![弹出式日历](/images/CINM01/05-calendar.webp){ data-gallery="CINM01" loading=lazy }
![工作区概览（Expo）](/images/CINM01/08-expo.webp){ data-gallery="CINM01" loading=lazy }
![Nemo 文件管理器](/images/CINM01/10-file-manager.webp){ data-gallery="CINM01" loading=lazy }
![系统设置](/images/CINM01/13-settings.webp){ data-gallery="CINM01" loading=lazy }
![终端中的 armbian-config](/images/CINM01/18-armbian-config.webp){ data-gallery="CINM01" loading=lazy }
</div>
<!--- album STOP from tools/include/images/CINM01/ --->


<!--- header START from tools/include/markdown/CINM01-header.md --->
Cinnamon 是面向 Linux 的桌面环境，布局接近 GNOME 2，底层技术源自 GNOME Shell。它在保留传统桌面操作方式的同时提供现代功能。

<!--- header STOP from tools/include/markdown/CINM01-header.md --->


~~~ bash title="安装 Cinnamon"
armbian-config --cmd CINM01
~~~


<!--- footer START from tools/include/markdown/CINM01-footer.md --->
=== "显示管理器"

    Cinnamon 默认使用 **LightDM** 作为显示管理器。

=== "会话文件"

    - `/usr/share/xsessions/cinnamon.desktop`
    - `/usr/share/xsessions/cinnamon2d.desktop`

=== "开发"

    可通过以下文件修改该桌面环境。

    桌面专用文件：

    - [`yaml/cinnamon.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/cinnamon.yaml)：按安装档位和发行版声明的软件包
    - [`postinst/cinnamon.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/postinst/cinnamon.sh)：安装后配置脚本

    共享文件：

    - [`yaml/common.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/common.yaml)：所有桌面的通用软件包
    - [`module_desktop_branding.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/module_desktop_branding.sh)：安装壁纸、图标和登录主题
    - [`branding/wallpapers/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/branding/wallpapers)：壁纸
    - [`greeters/lightdm/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/greeters/lightdm)：LightDM 登录界面

=== "自动登录"

    自动登录配置保存在：

    - `/etc/lightdm/lightdm.conf.d/22-armbian-autologin.conf`

<!--- footer STOP from tools/include/markdown/CINM01-footer.md --->


~~~ bash title="安装 Cinnamon（中等档）"
armbian-config --cmd CINM05
~~~


~~~ bash title="安装 Cinnamon（完整档）"
armbian-config --cmd CINM06
~~~


~~~ bash title="卸载 Cinnamon"
armbian-config --cmd CINM02
~~~


~~~ bash title="启用 Cinnamon 自动登录"
armbian-config --cmd CINM03
~~~


~~~ bash title="禁用 Cinnamon 自动登录"
armbian-config --cmd CINM04
~~~


~~~ bash title="将 Cinnamon 切换至精简档"
armbian-config --cmd CINM07
~~~


~~~ bash title="安装 Change Cinnamon to（中等档）"
armbian-config --cmd CINM08
~~~


~~~ bash title="安装 Change Cinnamon to（完整档）"
armbian-config --cmd CINM09
~~~










### GNOME


安装 GNOME（精简档）


<!--- album START from tools/include/images/GNME01/ --->
<div class="gallery-row" markdown>
![GDM 登录界面](/images/GNME01/00-greeter.webp){ data-gallery="GNME01" loading=lazy }
![带顶栏的桌面](/images/GNME01/02-desktop.webp){ data-gallery="GNME01" loading=lazy }
![含工作区和程序坞的活动概览](/images/GNME01/03-activities-overview.webp){ data-gallery="GNME01" loading=lazy }
![应用网格](/images/GNME01/04-app-grid.webp){ data-gallery="GNME01" loading=lazy }
![快捷设置菜单](/images/GNME01/06-quick-settings.webp){ data-gallery="GNME01" loading=lazy }
![文件](/images/GNME01/09-files.webp){ data-gallery="GNME01" loading=lazy }
![设置：外观](/images/GNME01/12-appearance.webp){ data-gallery="GNME01" loading=lazy }
![终端中的 armbian-config](/images/GNME01/17-armbian-config.webp){ data-gallery="GNME01" loading=lazy }
</div>
<!--- album STOP from tools/include/images/GNME01/ --->


<!--- header START from tools/include/markdown/GNME01-header.md --->
GNOME 是面向 Linux 的现代桌面环境，提供简洁的界面和基本应用。可以通过扩展定制操作方式，并注重易用性、无障碍和效率。

<!--- header STOP from tools/include/markdown/GNME01-header.md --->


~~~ bash title="安装 GNOME"
armbian-config --cmd GNME01
~~~


<!--- footer START from tools/include/markdown/GNME01-footer.md --->
=== "显示管理器"

    GNOME 默认使用 **GDM3** 作为显示管理器。

=== "会话文件"

    - `/usr/share/xsessions/gnome.desktop`

=== "开发"

    可通过以下文件修改该桌面环境。

    桌面专用文件：

    - [`yaml/gnome.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/gnome.yaml)：按安装档位和发行版声明的软件包
    - [`postinst/gnome.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/postinst/gnome.sh)：安装后配置脚本

    共享文件：

    - [`yaml/common.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/common.yaml)：所有桌面的通用软件包
    - [`module_desktop_branding.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/module_desktop_branding.sh)：安装壁纸、图标和登录主题
    - [`branding/wallpapers/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/branding/wallpapers)：壁纸
    - [`branding/gdm/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/branding/gdm)：GDM 登录界面

=== "自动登录"

    自动登录配置保存在：

    - `/etc/gdm3/custom.conf`

<!--- footer STOP from tools/include/markdown/GNME01-footer.md --->


~~~ bash title="安装 GNOME（中等档）"
armbian-config --cmd GNME05
~~~


~~~ bash title="安装 GNOME（完整档）"
armbian-config --cmd GNME06
~~~


~~~ bash title="卸载 GNOME"
armbian-config --cmd GNME02
~~~


~~~ bash title="启用 GNOME 自动登录"
armbian-config --cmd GNME03
~~~


~~~ bash title="禁用 GNOME 自动登录"
armbian-config --cmd GNME04
~~~


~~~ bash title="将 GNOME 切换至精简档"
armbian-config --cmd GNME07
~~~


~~~ bash title="安装 Change GNOME to（中等档）"
armbian-config --cmd GNME08
~~~


~~~ bash title="安装 Change GNOME to（完整档）"
armbian-config --cmd GNME09
~~~










### KDE Plasma


安装 KDE Plasma（精简档）


<!--- album START from tools/include/images/KDEP01/ --->
<div class="gallery-row" markdown>
![SDDM 登录界面](/images/KDEP01/00-greeter.webp){ data-gallery="KDEP01" loading=lazy }
![带面板的桌面](/images/KDEP01/01-desktop.webp){ data-gallery="KDEP01" loading=lazy }
![应用启动器](/images/KDEP01/02-launcher.webp){ data-gallery="KDEP01" loading=lazy }
![概览](/images/KDEP01/06-overview.webp){ data-gallery="KDEP01" loading=lazy }
![弹出式日历](/images/KDEP01/09-calendar.webp){ data-gallery="KDEP01" loading=lazy }
![系统设置](/images/KDEP01/13-system-settings.webp){ data-gallery="KDEP01" loading=lazy }
![Dolphin 文件管理器](/images/KDEP01/15-dolphin.webp){ data-gallery="KDEP01" loading=lazy }
![Konsole 中的 armbian-config](/images/KDEP01/16-armbian-config.webp){ data-gallery="KDEP01" loading=lazy }
</div>
<!--- album STOP from tools/include/images/KDEP01/ --->


<!--- header START from tools/include/markdown/KDEP01-header.md --->
KDE Plasma 提供任务栏、应用菜单、桌面特效、小组件和系统设置，支持细致的自定义。

<!--- header STOP from tools/include/markdown/KDEP01-header.md --->


~~~ bash title="安装 KDE Plasma"
armbian-config --cmd KDEP01
~~~


<!--- footer START from tools/include/markdown/KDEP01-footer.md --->
=== "显示管理器"

    KDE Plasma 默认使用 **SDDM** 作为显示管理器。

=== "会话文件"

    - `/usr/share/xsessions/plasma.desktop`

=== "开发"

    可通过以下文件修改该桌面环境。

    桌面专用文件：

    - [`yaml/kde-plasma.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/kde-plasma.yaml)：按安装档位和发行版声明的软件包
    - [`postinst/kde-plasma.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/postinst/kde-plasma.sh)：安装后配置脚本

    共享文件：

    - [`yaml/common.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/common.yaml)：所有桌面的通用软件包
    - [`module_desktop_branding.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/module_desktop_branding.sh)：安装壁纸、图标和登录主题
    - [`branding/wallpapers/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/branding/wallpapers)：壁纸
    - [`greeters/sddm/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/greeters/sddm)：SDDM 登录主题

=== "自动登录"

    自动登录配置保存在：

    - `/etc/sddm.conf.d/autologin.conf`

<!--- footer STOP from tools/include/markdown/KDEP01-footer.md --->


~~~ bash title="安装 KDE Plasma（中等档）"
armbian-config --cmd KDEP05
~~~


~~~ bash title="安装 KDE Plasma（完整档）"
armbian-config --cmd KDEP06
~~~


~~~ bash title="卸载 KDE Plasma"
armbian-config --cmd KDEP02
~~~


~~~ bash title="启用 KDE Plasma 自动登录"
armbian-config --cmd KDEP03
~~~


~~~ bash title="禁用 KDE Plasma 自动登录"
armbian-config --cmd KDEP04
~~~


~~~ bash title="将 KDE Plasma 切换至精简档"
armbian-config --cmd KDEP07
~~~


~~~ bash title="安装 Change KDE Plasma to（中等档）"
armbian-config --cmd KDEP08
~~~


~~~ bash title="安装 Change KDE Plasma to（完整档）"
armbian-config --cmd KDEP09
~~~










### Plasma Mobile


安装 Plasma Mobile


<!--- album START from tools/include/images/PLMO01/ --->
<div class="gallery-row" markdown>
![欢迎界面](/images/PLMO01/00-welcome.webp){ data-gallery="PLMO01" loading=lazy }
![带程序坞的主屏幕](/images/PLMO01/01-home.webp){ data-gallery="PLMO01" loading=lazy }
![应用列表](/images/PLMO01/02-app-drawer.webp){ data-gallery="PLMO01" loading=lazy }
![所在时区城市的天气](/images/PLMO01/04-weather.webp){ data-gallery="PLMO01" loading=lazy }
![日历](/images/PLMO01/05-calendar.webp){ data-gallery="PLMO01" loading=lazy }
![电话](/images/PLMO01/06-phone.webp){ data-gallery="PLMO01" loading=lazy }
![地图](/images/PLMO01/07-maps.webp){ data-gallery="PLMO01" loading=lazy }
![浏览器](/images/PLMO01/08-browser.webp){ data-gallery="PLMO01" loading=lazy }
![接入 Flathub 的 Discover 商店](/images/PLMO01/09-discover.webp){ data-gallery="PLMO01" loading=lazy }
![终端](/images/PLMO01/10-terminal.webp){ data-gallery="PLMO01" loading=lazy }
![锁屏界面](/images/PLMO01/11-lock-screen.webp){ data-gallery="PLMO01" loading=lazy }
</div>
<!--- album STOP from tools/include/images/PLMO01/ --->


<!--- header START from tools/include/markdown/PLMO01-header.md --->
Plasma Mobile 是 KDE 面向手机和平板电脑的触控界面。Armbian 安装时会提供手机应用、主屏幕和 Armbian 主题。仅支持 Debian Forky。

!!! info "触控手势"

    从屏幕底部向上滑动以打开应用列表，从顶部向下滑动以打开快捷设置。欢迎界面在首次登录时运行。

<!--- header STOP from tools/include/markdown/PLMO01-header.md --->


~~~ bash title="安装 Plasma Mobile"
armbian-config --cmd PLMO01
~~~


<!--- footer START from tools/include/markdown/PLMO01-footer.md --->
=== "显示管理器"

    Plasma Mobile 默认使用 **SDDM** 作为显示管理器。

=== "会话文件"

    - `/usr/share/wayland-sessions/plasma-mobile.desktop`

=== "配置"

    - `/etc/profile.d/armbian-plasma-mobile.sh`：会话设置，包括隐藏应用、应用名称和 24 小时制。
    - `/usr/share/armbian/plasma-mobile/`：欢迎界面和辅助脚本。
    - `~/.config/applications-blacklistrc`：从主屏幕隐藏的应用。

=== "自动登录"

    自动登录配置保存在：

    - `/etc/sddm.conf.d/autologin.conf`

<!--- footer STOP from tools/include/markdown/PLMO01-footer.md --->


~~~ bash title="卸载 Plasma Mobile"
armbian-config --cmd PLMO02
~~~


~~~ bash title="启用 Plasma Mobile 自动登录"
armbian-config --cmd PLMO03
~~~


~~~ bash title="禁用 Plasma Mobile 自动登录"
armbian-config --cmd PLMO04
~~~





### Hyprland


安装 Hyprland（精简档）


<!--- album START from tools/include/images/HYPR01/ --->
<div class="gallery-row" markdown>
![SDDM 登录界面](/images/HYPR01/00-greeter.webp){ data-gallery="HYPR01" loading=lazy }
![带顶栏的桌面](/images/HYPR01/01-desktop.webp){ data-gallery="HYPR01" loading=lazy }
![Armbian 菜单](/images/HYPR01/02-armbian-menu.webp){ data-gallery="HYPR01" loading=lazy }
![应用启动器](/images/HYPR01/03-app-launcher.webp){ data-gallery="HYPR01" loading=lazy }
![主题菜单](/images/HYPR01/06-theme-menu.webp){ data-gallery="HYPR01" loading=lazy }
![弹出式日历](/images/HYPR01/09-calendar.webp){ data-gallery="HYPR01" loading=lazy }
![终端中的 armbian-config](/images/HYPR01/15-armbian-config.webp){ data-gallery="HYPR01" loading=lazy }
![两个平铺窗口](/images/HYPR01/16-tiling.webp){ data-gallery="HYPR01" loading=lazy }
</div>
<!--- album STOP from tools/include/images/HYPR01/ --->


<!--- header START from tools/include/markdown/HYPR01-header.md --->
Hyprland 是带动画效果的动态平铺 Wayland 合成器。Armbian 将它与经过 Armbian 定制的 Omarchy 桌面一同安装（`armbian-hyprland-shell`）。仅支持 Debian Forky。

!!! info "键盘快捷键"

    修饰键为 **Super**（Windows 键）。按 **Super+Enter** 打开终端，**Super+Alt+Space** 打开应用列表，**Super+Space** 打开 Armbian 菜单，**Super+Escape** 打开系统菜单，**Super+K** 查看全部快捷键。

<!--- header STOP from tools/include/markdown/HYPR01-header.md --->


~~~ bash title="安装 Hyprland"
armbian-config --cmd HYPR01
~~~


<!--- footer START from tools/include/markdown/HYPR01-footer.md --->
=== "显示管理器"

    Hyprland 默认使用 **SDDM** 作为显示管理器。

=== "会话文件"

    - `/usr/share/wayland-sessions/omarchy.desktop`

=== "配置"

    - `/usr/share/omarchy/default/hypr/`：Omarchy 默认设置，更新时会被覆盖。
    - `~/.config/hypr/`：用户自己的设置。

=== "开发"

    可通过以下文件修改该桌面环境。

    桌面专用文件：

    - [`yaml/hyprland.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/hyprland.yaml)：按安装档位和发行版声明的软件包

    共享文件：

    - [`yaml/common.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/common.yaml)：所有桌面的通用软件包
    - [`module_desktop_branding.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/module_desktop_branding.sh)：安装壁纸、图标和登录主题
    - [`branding/wallpapers/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/branding/wallpapers)：壁纸
    - [`greeters/sddm/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/greeters/sddm)：SDDM 登录主题

    来自 [armbian/external](https://github.com/armbian/external) 的桌面软件包：

    - [`armbian-hyprland-shell`](https://github.com/armbian/external/blob/main/build/armbian-hyprland-shell.yaml)：桌面 Shell
    - [`build/armbian-hyprland-shell/`](https://github.com/armbian/external/tree/main/build/armbian-hyprland-shell)：桌面 Shell 打包文件、Armbian 修改及变更规则
    - [`aether`](https://github.com/armbian/external/blob/main/build/aether.yaml)：主题生成器
    - [`hyprland-preview-share-picker`](https://github.com/armbian/external/blob/main/build/hyprland-preview-share-picker.yaml)：屏幕共享选择器
    - [`omarchy-hyprland-titlebars`](https://github.com/armbian/external/blob/main/build/omarchy-hyprland-titlebars.yaml)：窗口标题栏

=== "自动登录"

    自动登录配置保存在：

    - `/etc/sddm.conf.d/autologin.conf`

<!--- footer STOP from tools/include/markdown/HYPR01-footer.md --->


~~~ bash title="安装 Hyprland（中等档）"
armbian-config --cmd HYPR05
~~~


~~~ bash title="安装 Hyprland（完整档）"
armbian-config --cmd HYPR06
~~~


~~~ bash title="卸载 Hyprland"
armbian-config --cmd HYPR02
~~~


~~~ bash title="启用 Hyprland 自动登录"
armbian-config --cmd HYPR03
~~~


~~~ bash title="禁用 Hyprland 自动登录"
armbian-config --cmd HYPR04
~~~


~~~ bash title="将 Hyprland 切换至精简档"
armbian-config --cmd HYPR07
~~~


~~~ bash title="安装 Change Hyprland to（中等档）"
armbian-config --cmd HYPR08
~~~


~~~ bash title="安装 Change Hyprland to（完整档）"
armbian-config --cmd HYPR09
~~~










### COSMIC


安装 COSMIC（精简档）


<!--- album START from tools/include/images/COSM01/ --->
<div class="gallery-row" markdown>
![COSMIC 登录界面](/images/COSM01/00-greeter.webp){ data-gallery="COSM01" loading=lazy }
![带面板和程序坞的桌面](/images/COSM01/01-desktop.webp){ data-gallery="COSM01" loading=lazy }
![应用库](/images/COSM01/02-app-library.webp){ data-gallery="COSM01" loading=lazy }
![启动器](/images/COSM01/03-launcher.webp){ data-gallery="COSM01" loading=lazy }
![弹出式日历](/images/COSM01/04-calendar.webp){ data-gallery="COSM01" loading=lazy }
![使用 Armbian 强调色的设置界面](/images/COSM01/05-settings.webp){ data-gallery="COSM01" loading=lazy }
![支持 Flathub 和 APT 应用的 COSMIC 商店](/images/COSM01/06-store.webp){ data-gallery="COSM01" loading=lazy }
![COSMIC 文件管理器](/images/COSM01/07-files.webp){ data-gallery="COSM01" loading=lazy }
![窗口平铺](/images/COSM01/08-tiling.webp){ data-gallery="COSM01" loading=lazy }
![COSMIC 终端中的 armbian-config](/images/COSM01/09-armbian-config.webp){ data-gallery="COSM01" loading=lazy }
</div>
<!--- album STOP from tools/include/images/COSM01/ --->


<!--- header START from tools/include/markdown/COSM01-header.md --->
COSMIC 是 System76 使用 Rust 编写的 Wayland 桌面环境，提供面板、程序坞、应用库和可选的窗口平铺。Armbian 安装时会应用默认的 Armbian 强调色和壁纸。仅支持 Ubuntu Noble 和 Resolute。

!!! info "键盘快捷键"

    修饰键为 **Super**（Windows 键）。按 **Super** 打开启动器，**Super+T** 打开终端，**Super+B** 打开浏览器，**Super+A** 打开应用库，**Super+W** 查看工作区，**Super+Y** 开关窗口平铺。

<!--- header STOP from tools/include/markdown/COSM01-header.md --->


~~~ bash title="安装 COSMIC"
armbian-config --cmd COSM01
~~~


<!--- footer START from tools/include/markdown/COSM01-footer.md --->
=== "显示管理器"

    COSMIC 使用 **cosmic-greeter**（由 greetd 启动）作为显示管理器。

=== "会话文件"

    - `/usr/share/wayland-sessions/cosmic.desktop`

=== "配置"

    - `/usr/share/cosmic/`：COSMIC 默认设置，更新时会被覆盖。
    - `~/.config/cosmic/`：用户自己的设置。

=== "应用商店"

    COSMIC 商店可从 Flathub 和 APT 软件仓库安装应用。

=== "开发"

    可通过以下文件修改该桌面环境。

    桌面专用文件：

    - [`yaml/cosmic.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/cosmic.yaml)：按安装档位和发行版声明的软件包
    - [`postinst/cosmic.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/postinst/cosmic.sh)：安装后配置脚本
    - [`branding/cosmic/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/branding/cosmic)：默认配置

    共享文件：

    - [`yaml/common.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/common.yaml)：所有桌面的通用软件包
    - [`module_desktop_branding.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/module_desktop_branding.sh)：安装壁纸、图标和登录主题
    - [`branding/wallpapers/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/branding/wallpapers)：壁纸

    COSMIC 软件包来自 Pop!_OS 软件仓库。Armbian 通过 armbian/external 提供镜像：[`cosmic-noble`](https://github.com/armbian/external/blob/main/mirror/cosmic-noble.yaml) 和 [`cosmic-resolute`](https://github.com/armbian/external/blob/main/mirror/cosmic-resolute.yaml)。桌面软件包包括：

    - `cosmic-session`：桌面会话，安装时会引入下列组件
    - `cosmic-comp`：合成器
    - `cosmic-panel`：面板与程序坞
    - `cosmic-applets`：面板小程序
    - `cosmic-app-library`：应用库
    - `cosmic-launcher`：应用启动器
    - `cosmic-workspaces`：工作区概览
    - `cosmic-bg`：壁纸服务
    - `cosmic-notifications`：通知
    - `cosmic-osd`：屏幕提示
    - `cosmic-osk`：屏幕键盘
    - `cosmic-idle`：空闲检测与锁屏
    - `cosmic-settings`：设置应用
    - `cosmic-settings-daemon`：设置守护进程
    - `cosmic-randr`：显示配置
    - `cosmic-files`：文件管理器
    - `cosmic-screenshot`：截图
    - `cosmic-icons`：图标主题
    - `cosmic-greeter`：登录界面
    - `xdg-desktop-portal-cosmic`：桌面门户

=== "自动登录"

    自动登录配置保存在：

    - `/etc/greetd/armbian-autologin.toml`
    - `/etc/systemd/system/cosmic-greeter.service.d/armbian-autologin.conf`

<!--- footer STOP from tools/include/markdown/COSM01-footer.md --->


~~~ bash title="安装 COSMIC（中等档）"
armbian-config --cmd COSM05
~~~


~~~ bash title="安装 COSMIC（完整档）"
armbian-config --cmd COSM06
~~~


~~~ bash title="卸载 COSMIC"
armbian-config --cmd COSM02
~~~


~~~ bash title="启用 COSMIC 自动登录"
armbian-config --cmd COSM03
~~~


~~~ bash title="禁用 COSMIC 自动登录"
armbian-config --cmd COSM04
~~~


~~~ bash title="将 COSMIC 切换至精简档"
armbian-config --cmd COSM07
~~~


~~~ bash title="安装 Change COSMIC to（中等档）"
armbian-config --cmd COSM08
~~~


~~~ bash title="安装 Change COSMIC to（完整档）"
armbian-config --cmd COSM09
~~~










### XFCE


安装 XFCE（精简档）


<!--- album START from tools/include/images/XFCE01/ --->
<div class="gallery-row" markdown>
![LightDM 登录界面](/images/XFCE01/00-greeter.webp){ data-gallery="XFCE01" loading=lazy }
![带顶部面板的桌面](/images/XFCE01/01-desktop.webp){ data-gallery="XFCE01" loading=lazy }
![应用菜单](/images/XFCE01/02-applications-menu.webp){ data-gallery="XFCE01" loading=lazy }
![应用查找器](/images/XFCE01/05-appfinder.webp){ data-gallery="XFCE01" loading=lazy }
![弹出式日历](/images/XFCE01/06-calendar.webp){ data-gallery="XFCE01" loading=lazy }
![设置管理器](/images/XFCE01/10-settings-manager.webp){ data-gallery="XFCE01" loading=lazy }
![Thunar 文件管理器](/images/XFCE01/15-thunar.webp){ data-gallery="XFCE01" loading=lazy }
![终端中的 armbian-config](/images/XFCE01/16-armbian-config.webp){ data-gallery="XFCE01" loading=lazy }
</div>
<!--- album STOP from tools/include/images/XFCE01/ --->


<!--- header START from tools/include/markdown/XFCE01-header.md --->
XFCE 是轻量、快速的 Linux 桌面。它采用经典界面，包含常用应用并支持自定义，适合硬件资源有限的设备。

<!--- header STOP from tools/include/markdown/XFCE01-header.md --->


~~~ bash title="安装 XFCE"
armbian-config --cmd XFCE01
~~~


<!--- footer START from tools/include/markdown/XFCE01-footer.md --->
=== "显示管理器"

    Xfce 默认使用 **LightDM** 作为显示管理器。

=== "会话文件"

    - `/usr/share/xsessions/xfce.desktop`

=== "开发"

    可通过以下文件修改该桌面环境。

    桌面专用文件：

    - [`yaml/xfce.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/xfce.yaml)：按安装档位和发行版声明的软件包
    - [`postinst/xfce.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/postinst/xfce.sh)：安装后配置脚本

    共享文件：

    - [`yaml/common.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/common.yaml)：所有桌面的通用软件包
    - [`module_desktop_branding.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/module_desktop_branding.sh)：安装壁纸、图标和登录主题
    - [`branding/wallpapers/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/branding/wallpapers)：壁纸
    - [`greeters/lightdm/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/greeters/lightdm)：LightDM 登录界面

=== "自动登录"

    自动登录配置保存在：

    - `/etc/lightdm/lightdm.conf.d/22-armbian-autologin.conf`

<!--- footer STOP from tools/include/markdown/XFCE01-footer.md --->


~~~ bash title="安装 XFCE（中等档）"
armbian-config --cmd XFCE05
~~~


~~~ bash title="安装 XFCE（完整档）"
armbian-config --cmd XFCE06
~~~


~~~ bash title="卸载 XFCE"
armbian-config --cmd XFCE02
~~~


~~~ bash title="启用 XFCE 自动登录"
armbian-config --cmd XFCE03
~~~


~~~ bash title="禁用 XFCE 自动登录"
armbian-config --cmd XFCE04
~~~


~~~ bash title="将 XFCE 切换至精简档"
armbian-config --cmd XFCE07
~~~


~~~ bash title="安装 Change XFCE to（中等档）"
armbian-config --cmd XFCE08
~~~


~~~ bash title="安装 Change XFCE to（完整档）"
armbian-config --cmd XFCE09
~~~










## 社区维护 { #community }


以下桌面由社区成员维护，Armbian 不测试这些桌面，更新后可能无法使用。

### MATE


安装 MATE（精简档）


<!--- section image START from tools/include/images/MATE01.png --->
![MATE](/images/MATE01.png)
<!--- section image STOP from tools/include/images/MATE01.png --->


<!--- header START from tools/include/markdown/MATE01-header.md --->
MATE 延续了 GNOME 2 的经典双面板布局，轻量、稳定且可自定义，适合希望保留熟悉操作方式并减少合成特效开销的用户。

<!--- header STOP from tools/include/markdown/MATE01-header.md --->


~~~ bash title="安装 MATE"
armbian-config --cmd MATE01
~~~


<!--- footer START from tools/include/markdown/MATE01-footer.md --->
=== "显示管理器"

    MATE 默认使用 **LightDM** 作为显示管理器。

=== "会话文件"

    - `/usr/share/xsessions/mate.desktop`

=== "开发"

    可通过以下文件修改该桌面环境。

    桌面专用文件：

    - [`yaml/mate.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/mate.yaml)：按安装档位和发行版声明的软件包
    - [`postinst/mate.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/postinst/mate.sh)：安装后配置脚本

    共享文件：

    - [`yaml/common.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/common.yaml)：所有桌面的通用软件包
    - [`module_desktop_branding.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/module_desktop_branding.sh)：安装壁纸、图标和登录主题
    - [`branding/wallpapers/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/branding/wallpapers)：壁纸
    - [`greeters/lightdm/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/greeters/lightdm)：LightDM 登录界面

=== "自动登录"

    自动登录配置保存在：

    - `/etc/lightdm/lightdm.conf.d/22-armbian-autologin.conf`

<!--- footer STOP from tools/include/markdown/MATE01-footer.md --->


~~~ bash title="安装 MATE（中等档）"
armbian-config --cmd MATE05
~~~


~~~ bash title="安装 MATE（完整档）"
armbian-config --cmd MATE06
~~~


~~~ bash title="卸载 MATE"
armbian-config --cmd MATE02
~~~


~~~ bash title="启用 MATE 自动登录"
armbian-config --cmd MATE03
~~~


~~~ bash title="禁用 MATE 自动登录"
armbian-config --cmd MATE04
~~~


~~~ bash title="将 MATE 切换至精简档"
armbian-config --cmd MATE07
~~~


~~~ bash title="安装 Change MATE to（中等档）"
armbian-config --cmd MATE08
~~~


~~~ bash title="安装 Change MATE to（完整档）"
armbian-config --cmd MATE09
~~~










### i3


安装 i3（精简档）


<!--- section image START from tools/include/images/I3WM01.png --->
![i3](/images/I3WM01.png)
<!--- section image STOP from tools/include/images/I3WM01.png --->


<!--- header START from tools/include/markdown/I3WM01-header.md --->
i3 是面向进阶用户和开发者的平铺窗口管理器，主要用键盘操作，可高度自定义，资源占用很低，适合单板计算机和从无桌面环境转为桌面使用的设备。

!!! info "键盘快捷键"

    i3 主要用键盘操作。默认修饰键为 **$mod**（Super 或 Windows 键）。按 **$mod+Enter** 打开终端，**$mod+d** 通过 rofi 启动应用，**$mod+Shift+e** 退出。

<!--- header STOP from tools/include/markdown/I3WM01-header.md --->


~~~ bash title="安装 i3"
armbian-config --cmd I3WM01
~~~


<!--- footer START from tools/include/markdown/I3WM01-footer.md --->
=== "显示管理器"

    i3 默认使用 **LightDM** 作为显示管理器。

=== "会话文件"

    - `/usr/share/xsessions/i3.desktop`

=== "开发"

    可通过以下文件修改该桌面环境。

    桌面专用文件：

    - [`yaml/i3-wm.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/i3-wm.yaml)：按安装档位和发行版声明的软件包
    - [`postinst/i3-wm.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/postinst/i3-wm.sh)：安装后配置脚本

    共享文件：

    - [`yaml/common.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/common.yaml)：所有桌面的通用软件包
    - [`module_desktop_branding.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/module_desktop_branding.sh)：安装壁纸、图标和登录主题
    - [`branding/wallpapers/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/branding/wallpapers)：壁纸
    - [`greeters/lightdm/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/greeters/lightdm)：LightDM 登录界面

=== "自动登录"

    自动登录配置保存在：

    - `/etc/lightdm/lightdm.conf.d/22-armbian-autologin.conf`

<!--- footer STOP from tools/include/markdown/I3WM01-footer.md --->


~~~ bash title="安装 i3（中等档）"
armbian-config --cmd I3WM05
~~~


~~~ bash title="安装 i3（完整档）"
armbian-config --cmd I3WM06
~~~


~~~ bash title="卸载 i3"
armbian-config --cmd I3WM02
~~~


~~~ bash title="启用 i3 自动登录"
armbian-config --cmd I3WM03
~~~


~~~ bash title="禁用 i3 自动登录"
armbian-config --cmd I3WM04
~~~


~~~ bash title="将 i3 切换至精简档"
armbian-config --cmd I3WM07
~~~


~~~ bash title="安装 Change i3 to（中等档）"
armbian-config --cmd I3WM08
~~~


~~~ bash title="安装 Change i3 to（完整档）"
armbian-config --cmd I3WM09
~~~










### Budgie


安装 Budgie


~~~ bash title="安装 Budgie"
armbian-config --cmd BDGE01
~~~


~~~ bash title="卸载 Budgie"
armbian-config --cmd BDGE02
~~~


~~~ bash title="启用 Budgie 自动登录"
armbian-config --cmd BDGE03
~~~


~~~ bash title="禁用 Budgie 自动登录"
armbian-config --cmd BDGE04
~~~





### Deepin


安装 Deepin


~~~ bash title="安装 Deepin"
armbian-config --cmd DEEP01
~~~


~~~ bash title="卸载 Deepin"
armbian-config --cmd DEEP02
~~~


~~~ bash title="启用 Deepin 自动登录"
armbian-config --cmd DEEP03
~~~


~~~ bash title="禁用 Deepin 自动登录"
armbian-config --cmd DEEP04
~~~





### Cutefish


安装 Cutefish


<!--- album START from tools/include/images/CUTE01/ --->
<div class="gallery-row" markdown>
![Cutefish 登录界面](/images/CUTE01/00-greeter.webp){ data-gallery="CUTE01" loading=lazy }
![带菜单栏和程序坞的桌面](/images/CUTE01/01-desktop.webp){ data-gallery="CUTE01" loading=lazy }
![启动器](/images/CUTE01/02-launcher.webp){ data-gallery="CUTE01" loading=lazy }
![文件](/images/CUTE01/03-files.webp){ data-gallery="CUTE01" loading=lazy }
![设置](/images/CUTE01/04-settings.webp){ data-gallery="CUTE01" loading=lazy }
![Cutefish 终端中的 armbian-config](/images/CUTE01/05-armbian-config.webp){ data-gallery="CUTE01" loading=lazy }
![系统监视器](/images/CUTE01/06-system-monitor.webp){ data-gallery="CUTE01" loading=lazy }
</div>
<!--- album STOP from tools/include/images/CUTE01/ --->


<!--- header START from tools/include/markdown/CUTE01-header.md --->
Cutefish 基于 Qt，使用自有 Wayland 合成器，提供顶部全局菜单、程序坞和全屏启动器。它包含文件管理器、终端、设置、文本编辑器、计算器、日历、系统监视器和视频播放器。软件包来自根据最新代码逐夜构建的仓库，仅支持 Debian Trixie 的 arm64 和 amd64。

!!! warning "每日构建版本"

    Cutefish 仓库尚无稳定版本。更新后桌面可能无法正常使用。

<!--- header STOP from tools/include/markdown/CUTE01-header.md --->


~~~ bash title="安装 Cutefish"
armbian-config --cmd CUTE01
~~~


<!--- footer START from tools/include/markdown/CUTE01-footer.md --->
=== "显示管理器"

    Cutefish 使用 **cutefish-dm**作为显示管理器。

=== "会话文件"

    - `/usr/share/wayland-sessions/cutefish-wayland.desktop`

=== "软件仓库"

    - `/etc/apt/sources.list.d/cutefish.list`
    - `/usr/share/keyrings/cutefish.gpg`

=== "开发"

    可通过以下文件修改该桌面环境。

    桌面专用文件：

    - [`yaml/cutefish.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/cutefish.yaml)：按安装档位和发行版声明的软件包
    - [`postinst/cutefish.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/postinst/cutefish.sh)：安装后配置脚本

    共享文件：

    - [`yaml/common.yaml`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/yaml/common.yaml)：所有桌面的通用软件包
    - [`module_desktop_branding.sh`](https://github.com/armbian/configng/blob/main/tools/modules/desktops/module_desktop_branding.sh)：安装壁纸、图标和登录主题
    - [`branding/wallpapers/`](https://github.com/armbian/configng/tree/main/tools/modules/desktops/branding/wallpapers)：壁纸

=== "自动登录"

    自动登录配置保存在：

    - `/etc/cutefish-dm.conf`

<!--- footer STOP from tools/include/markdown/CUTE01-footer.md --->


~~~ bash title="卸载 Cutefish"
armbian-config --cmd CUTE02
~~~


~~~ bash title="启用 Cutefish 自动登录"
armbian-config --cmd CUTE03
~~~


~~~ bash title="禁用 Cutefish 自动登录"
armbian-config --cmd CUTE04
~~~





## 不受支持 { #unsupported }


以下桌面无人维护，可能无法安装或启动。

### Bianbu


安装 Bianbu（精简档）


~~~ bash title="安装 Bianbu"
armbian-config --cmd BIAN01
~~~


~~~ bash title="安装 Bianbu（中等档）"
armbian-config --cmd BIAN05
~~~


~~~ bash title="安装 Bianbu（完整档）"
armbian-config --cmd BIAN06
~~~


~~~ bash title="卸载 Bianbu"
armbian-config --cmd BIAN02
~~~


~~~ bash title="启用 Bianbu 自动登录"
armbian-config --cmd BIAN03
~~~


~~~ bash title="禁用 Bianbu 自动登录"
armbian-config --cmd BIAN04
~~~


~~~ bash title="将 Bianbu 切换至精简档"
armbian-config --cmd BIAN07
~~~


~~~ bash title="安装 Change Bianbu to（中等档）"
armbian-config --cmd BIAN08
~~~


~~~ bash title="安装 Change Bianbu to（完整档）"
armbian-config --cmd BIAN09
~~~









