---
seo_title: "Armbian 桌面环境：armbian-config 开发指南"
description: "armbian-config 桌面子模块的技术参考，包括 YAML 安装流程、安装档位、自动登录和软件包覆盖规则。"
---

# 桌面环境 { #desktops }

本页介绍 [configng](https://github.com/armbian/configng) 仓库中 `tools/modules/desktops/` 下的 `armbian-config` 桌面子模块。适合希望新增桌面环境、修改安装或卸载流程，或从其他工具集成 YAML 桌面接口的开发者。

如何使用 `armbian-config` 安装桌面，参见 [Armbian Config](../config/index.md)。

## 概览 { #overview }

桌面子模块用统一的 YAML 安装流程取代各发行版单独维护的脚本。每个桌面环境在 `tools/modules/desktops/yaml/` 中有一个 YAML 文件。Python 工具解析 YAML，输出供 Bash 模块读取和处理的变量。

子模块的功能包括：

- **按档位安装**：桌面分为 `minimal`、`mid`、`full` 三种档位。安装后可用 `upgrade`、`downgrade` 或 `set-tier` 切换。
- **安装清单**：逐次记录安装新增的软件包，让卸载或下调档位只撤销本流程引入的改动。
- **自定义 APT 仓库**、品牌资源、用户组和 skel 模板同步。
- 管理 `gdm3`、`sddm` 和 `lightdm` 的**自动登录**，就地编辑相应配置，保留用户已有设置。
- **按发行版和架构覆盖软件包**：同一个 YAML 可用于 Debian Bookworm、Trixie、Forky、Sid 和 Ubuntu Jammy、Noble、Resolute，并处理 amd64、arm64、armhf、riscv64 和 loong64 上软件包可用性的差异。
- **浏览器虚拟标记**：按发行版和架构解析真实浏览器软件包，例如 amd64 的 google-chrome-stable、Debian ARM 架构中的 Chromium、Debian riscv64 的 firefox-esr，以及 Ubuntu riscv64 的 epiphany-browser。
- **区分容器和 CI 环境**：同一安装流程可以在 Docker 内运行，且不会启动显示管理器。

## 安装档位 { #tier-model }

按包含关系，安装档位为 `minimal -> mid -> full`。每档包含该档及更低档的软件包，因此 `full` 包含 `mid`，`mid` 又包含 `minimal`。必须选择档位。

| 档位 | 内容 | 约需空间 |
|---|---|---|
| `minimal` | 桌面环境、显示管理器和基本工具。面向用户的应用只有终端和文件管理器，不包含浏览器或办公套件。 | 约 500 MB |
| `mid` | `minimal` 加上浏览器和常用应用，如文本编辑器、计算器、图片与 PDF 查看器、媒体播放器、归档工具和种子客户端。 | 约 1 GB |
| `full` | `mid` 加上办公和创作工具，如 LibreOffice、GIMP、Inkscape、Thunderbird 和 Audacity。 | 约 2.5 GB |

`mid` 和 `full` 的通用软件包列表存放在 `common.yaml`。各桌面的 YAML 只覆盖有差异的条目，例如 KDE Plasma 在中等档将 `gnome-text-editor` 替换成 `kate`。

当前安装档位记录在 `/etc/armbian/desktop/<de>.tier`，该桌面的安装软件包清单在 `/etc/armbian/desktop/<de>.packages`。

## 组件一览 { #component-map }

```text
tools/modules/desktops/
├── module_desktops.sh              # main dispatcher: install/remove/auto/manual/upgrade/downgrade/...
├── module_desktop_yamlparse.sh     # bash wrapper around the YAML parser (now takes a tier arg)
├── module_desktop_supported.sh     # arch/release support check
├── module_desktop_repo.sh          # custom APT repo + GPG keyring setup
├── module_desktop_branding.sh      # wallpapers, greeters, skel, postinst hook
├── module_desktop_getuser.sh       # detects first regular user
├── module_update_skel.sh           # propagate /etc/skel into existing $HOME (with chown -R safety net)
├── module_appimage.sh              # AppImage helper (used for armbian-imager via the CLI)
│
├── scripts/
│   └── parse_desktop_yaml.py       # YAML → bash-eval variables (or TSV/JSON listings)
│
├── yaml/
│   ├── common.yaml                 # per-tier defaults installed for every DE; browser map; tier_overrides
│   └── <de_name>.yaml              # per-desktop definition
│
├── postinst/<de_name>.sh           # optional DE-specific post-install hook
├── greeters/{lightdm,sddm}/        # greeter configs and SDDM themes
├── branding/
│   ├── wallpapers/                 # /usr/share/backgrounds/armbian
│   ├── wallpapers-lightdm/         # /usr/share/backgrounds/armbian-lightdm
│   ├── icons/                      # /usr/share/icons/armbian
│   ├── pixmaps/                    # /usr/share/pixmaps/armbian
│   └── browsers/                   # browser & mail policy drop-ins -> /etc/
└── skel/                           # files copied into /etc/skel and propagated to existing $HOME
```

configng 的模块加载器加载所有 Shell 文件，使其中的函数在当前 Bash 会话中可用。`desktops_dir` 指向桌面子模块目录，各模块函数可用它解析路径。

## 数据流 { #data-flow }

```text
       CLI:  armbian-config --api module_desktops install de=xfce tier=mid
              │
              ▼
   module_desktops install de=xfce tier=mid
              │
              │  1. validates tier= (mandatory; minimal|mid|full only)
              │  2. resolves user via module_desktop_getuser
              │  3. parses xfce.yaml at the requested tier via module_desktop_yamlparse
              │     → DESKTOP_PACKAGES, DESKTOP_TIER, DESKTOP_DM, DESKTOP_PRIMARY_PKG, ...
              │  4. sets up custom repo via module_desktop_repo
              │  5. apt update
              │  6. apt install $DESKTOP_PACKAGES         ← bail on failure (no state changes)
              │  7. apt install $DESKTOP_DM               ← bail on failure
              │  8. (Armbian, runtime only) install armbian-plymouth-theme (skipped when building an image)
              │  9. write /etc/armbian/desktop/<de>.packages and <de>.tier
              │ 10. apt remove --purge $DESKTOP_PACKAGES_UNINSTALL
              │ 11. installs branding via module_desktop_branding
              │ 12. adds user to sudo/audio/video/... groups
              │ 13. propagates /etc/skel via module_update_skel install (with recursive chown)
              │ 14. systemctl start display-manager      ← skipped in containers
              │ 15. systemctl set-default graphical.target ← only AFTER step 14 succeeds
              │ 16. enables auto-login via module_desktops auto
              ▼
         desktop ready, marker files in /etc/armbian/desktop/
```

给定桌面、发行版、架构及安装档位后，由 Python 工具统一决定需要安装的软件包。Bash 模块不直接解析 YAML。

## YAML 结构 { #yaml-schema }

每个桌面在 `tools/modules/desktops/yaml/` 中有一个 YAML 文件。去掉 `.yaml` 后缀后的文件名即桌面标识 `de_name`。

### 顶层字段 { #top-level-fields }

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | 字符串 | 仅供显示 | 可读的桌面名称。 |
| `description` | 字符串 | 仅供显示 | 单行简介，通过 `DESKTOP_DESC` 提供。 |
| `display_manager` | 字符串 | 是 | 登录界面软件包：`gdm3`、`sddm`、`lightdm` 或 `none`。 |
| `status` | 字符串 | 是 | 人工维护的支持标签，可为 `supported`、`community` 或 `unsupported`，通过 `DESKTOP_STATUS` 提供。此项只影响标记和目录过滤，不阻止安装。`community` 表示社区尽力维护，`unsupported` 表示已知有故障或尚未验证。 |
| `tiers` | 映射 | 是 | 各安装档位的软件包列表，键为 `minimal`、`mid` 和 `full`。参见[档位配置块](#tier-blocks)。 |
| `tier_overrides` | 映射 | 否 | 按架构或按发行版与架构组合增减软件包，以处理包缺失。参见 [tier_overrides](#tier-overrides)。 |
| `releases` | 映射 | 是 | 按发行版代号记录覆盖值，如 `bookworm`、`trixie`、`forky`、`sid`、`jammy`、`noble` 或 `resolute`。 |
| `repo` | 映射 | 否 | 自定义 APT 仓库，见下文。 |

### 档位配置块 { #tier-blocks }

| 字段 | 类型 | 说明 |
|---|---|---|
| `packages` | 列表 | 在该档新增的软件包，与 `common.yaml` 的同档软件包及之前遍历的较低档位合并。 |
| `packages_remove` | 列表 | 从当前累积的安装列表中去除软件包。例如 KDE Plasma 可在中等档移除 `common.yaml` 中的 `gnome-text-editor` 并加入 `kate`。 |
| `packages_uninstall` | 列表 | 仅用于精简档，指定安装后彻底移除的包，例如元软件包顺带装入的 `apport` 或 `python3-apport`。**不要加入元软件包的硬依赖（`Depends:`）**，以免 APT 级联卸载桌面组件。 |

通过全部过滤的第一个桌面专用软件包是 `DESKTOP_PRIMARY_PKG`。`module_desktops status` 用它进行 `dpkg -l` 检查。该软件包必须来自桌面自己的 `tiers.minimal.packages`，而不是 `common.yaml`，以便区分不同桌面。

### 发行版配置块 { #per-release-block }

发行版配置块独立于档位计算，对所有档位生效。适合放入随发行版变化的设置，例如 Trixie 从 PulseAudio 切换至 PipeWire，或为 Bookworm 添加 `gnome-calculator`。

| 字段 | 类型 | 说明 |
|---|---|---|
| `architectures` | 列表 | 此发行版支持的架构。用于计算 `DESKTOP_AVAILABLE`，即 YAML 是否声明所请求的发行版和架构组合，与人工维护的 `status` 字段不同。 |
| `packages` | 列表 | 在档位计算完成后额外添加的软件包。 |
| `packages_remove` | 列表 | 从合并后的安装列表中过滤掉的软件包。 |
| `packages_uninstall` | 列表 | 仅在此发行版中于安装后彻底移除的软件包。 |

### tier_overrides {#tier-overrides}

`tier_overrides` 用于处理只在特定发行版和架构组合中缺少的软件包。它有两层：

```yaml
tier_overrides:
  <tier>:
    architectures:
      <arch>:
        packages_remove: [...]    # apply on this arch in any release
    releases:
      <release>:
        architectures:
          <arch>:
            packages_remove: [...]    # apply only on this release+arch combo
```

如果某架构长期缺少某个包，例如 armhf 上的 `blender`，使用按架构设置的条目。若缺失只涉及某个发行版，例如 Bookworm 的 GNOME 43 没有 `loupe`，使用按发行版与架构组合设置的条目。解析器在处理每一档时都会读取 tier_overrides，所以 `mid` 中的覆盖也会在安装 `full` 时生效。

可将 `tier_overrides` 放在 `common.yaml` 中使其适用于全部桌面，也可放在单个桌面的 YAML 中。解析器先合并通用配置，再合并桌面专用配置。

### 自定义仓库配置块 { #custom-repository-block }

| 字段 | 类型 | 说明 |
|---|---|---|
| `url` | 字符串 | `deb [signed-by=...] <url> <suite> <components>` 中的基础 URL。 |
| `key_url` | 字符串 | 经过 ASCII 装甲编码的 GPG 公钥下载地址。 |
| `keyring` | 字符串 | 解码后的公钥环文件路径，例如 `/usr/share/keyrings/neon.gpg`。 |
| `suite` | 字符串或字符串列表（可选） | 基础 URL 后的套件路径。列表中的每一项都会生成一条 `deb [...]`，共用 url、keyring 和 components，适合按 base、-security、-updates 等套件拆分的仓库。默认使用发行版代号。值须匹配 `^[A-Za-z0-9._/-]+$`。按发行版覆盖时用 `releases.<release>.repo_suite`。 |
| `components` | 列表（可选） | 套件后的组件，默认 `[main]`。每项须匹配 `^[A-Za-z0-9._-]+$`，无效项会被丢弃并告警。按发行版覆盖时用 `releases.<release>.repo_components`。 |
| `preferences` | 列表（可选） | 写入 `/etc/apt/preferences.d/<de_name>` 的 APT 优先级配置。每项设置正整数 `priority`，并指定 `origin` 和 `suite`，或者只指定 `origin_host`。可选 `packages` 列表，把规则限制到指定软件包，默认 `Package: *`。卸载时移除。 |

`suite` 和 `components` 适用于不遵循 `<codename> main` 布局的厂商仓库。SpacemiT 的 K1 RISC-V 仓库按 Ubuntu 版本保存固定快照（`noble/snapshots/v2.2`、`resolute/snapshots/v3.0`），并镜像 Ubuntu 的四个组件。因此，`bianbu.yaml` 在 `repo:` 中设置 `components: [main, universe, restricted, multiverse]`，在各发行版配置块中覆盖 `repo_suite`。

只有厂商源的软件包需要优先于发行版仓库时，才有必要设定 `preferences`。每项生成一段配置，下列示例为 `origin` 加 `suite` 的形式：

```text
Package: *
Pin: release o=<origin>, n=<suite>
Pin-Priority: <priority>
```

以下是 `origin_host` 形式（按仓库主机名匹配，`bianbu.yaml` 使用这种方式）：

```text
Package: *
Pin: origin <host>
Pin-Priority: <priority>
```

可选的 `packages` 列表会替代 `Package: *`，让规则只适用于指定的软件包。

优先级高于 1000 时，APT 可以把已安装的软件包降级到设定优先级的仓库版本。需要允许降级时，应使用高于 1000 的值。缺少必填字段的条目会被跳过，`parse_desktop_yaml.py` 会发出警告。

### 示例 { #example }

```yaml title="yaml/xfce.yaml"
name: xfce
description: "XFCE - lightweight and fast desktop"
display_manager: lightdm
status: supported

tiers:
  minimal:
    packages:
      - xfce4
      - xfce4-goodies
      - lightdm
      - slick-greeter
      # ...
    packages_uninstall:
      - apport
      - python3-apport
      - python3-problem-report
      - libsnapd-glib-2-1

releases:
  trixie:
    architectures: [arm64, amd64, armhf, riscv64]
    packages:
      - pipewire-audio
      - pipewire-pulse
      - wireplumber
    packages_remove:
      - pulseaudio
      - pulseaudio-module-bluetooth
```

```yaml title="yaml/kde-plasma.yaml：桌面专用档位覆盖"
name: kde-plasma
description: "KDE Plasma - feature-rich customizable desktop"
display_manager: sddm
status: supported

tiers:
  minimal:
    packages:
      - kde-plasma-desktop
      - sddm
      - konsole
      - dolphin
      - ark
      - gwenview
      - okular
      # ...
  mid:
    # KDE already ships ark / gwenview / okular at minimal — drop the
    # GTK equivalents that common.yaml's mid tier adds.
    packages_remove:
      - gnome-text-editor
      - file-roller
      - loupe
    packages:
      - kate
  full:
    # libreoffice-gtk3 vs default LibreOffice integration: KDE picks
    # up the breeze style automatically when LibreOffice is installed
    # alongside Plasma, so just drop the GTK frontend.
    packages_remove:
      - libreoffice-gtk3
```

```yaml title="yaml/kde-neon.yaml：自定义仓库"
name: kde-neon
description: "KDE Neon - latest Plasma from KDE repos (Ubuntu only)"
display_manager: sddm
status: supported
repo:
  url: "http://archive.neon.kde.org/testing"
  key_url: "https://archive.neon.kde.org/public.key"
  keyring: "/usr/share/keyrings/neon.gpg"

tiers:
  minimal:
    packages:
      - neon-desktop
      - sddm
      # ...

releases:
  noble:
    architectures: [arm64, amd64]
```

### common.yaml

`common.yaml` 保存通用档位的默认项、浏览器替换表和跨桌面的 `tier_overrides`。只有需要补充或覆盖通用软件包列表时，才在桌面专用 YAML 里写 `tiers`。

```yaml title="yaml/common.yaml"
name: common
description: "Packages installed for every desktop, in tiers"

tiers:
  minimal:
    packages:
      - adwaita-icon-theme
      - cups
      - dconf-cli
      - profile-sync-daemon
      - terminator
      - upower
  mid:
    packages:
      - browser              # virtual — resolved per-arch from `browser:` below
      - gnome-text-editor
      - gnome-calculator
      - loupe
      - vlc
      - file-roller
      - transmission-gtk
  full:
    packages:
      - libreoffice
      - libreoffice-gtk3
      - gimp
      - inkscape
      - thunderbird
      - audacity

browser:
  bookworm:
    amd64:   google-chrome-stable
    arm64:   chromium
    armhf:   chromium
    # bookworm has no riscv64 port — no entry needed
  trixie:
    amd64:   google-chrome-stable
    arm64:   chromium
    armhf:   chromium
    riscv64: firefox-esr            # 'firefox' does not exist in Debian
  noble:
    amd64:   google-chrome-stable
    arm64:   chromium               # apt.armbian.com real .deb (Ubuntu's is snap-shim)
    armhf:   chromium
    riscv64: epiphany-browser       # firefox/chromium not built for Ubuntu riscv64
  resolute:
    amd64:   google-chrome-stable
    arm64:   chromium
    armhf:   chromium
    riscv64: epiphany-browser
  forky:
    amd64:   google-chrome-stable
    arm64:   chromium
    armhf:   chromium
    riscv64: firefox-esr
  sid:
    amd64:   google-chrome-stable
    arm64:   chromium
    armhf:   chromium
    riscv64: firefox-esr
    loong64: firefox-esr            # chromium not yet built for loong64

tier_overrides:
  mid:
    # armbian-imager ships only amd64/arm64 upstream — strip it on
    # every other arch, across every release.
    architectures:
      armhf:    { packages_remove: [armbian-imager] }
      riscv64:  { packages_remove: [armbian-imager] }
      loong64:  { packages_remove: [armbian-imager] }
    releases:
      bookworm:
        architectures:
          amd64:  { packages_remove: [loupe] }   # GNOME 43 era — no loupe
          arm64:  { packages_remove: [loupe] }
          armhf:  { packages_remove: [loupe] }
      jammy:
        architectures:
          amd64:    { packages_remove: [loupe] } # GNOME 42 — no loupe
          arm64:    { packages_remove: [loupe] }
          armhf:    { packages_remove: [loupe] }
          riscv64:  { packages_remove: [loupe] }
  full:
    # The 'code' (VSCode) .deb on apt.armbian.com links against the
    # pre-t64 library names, which don't exist on post-t64 releases
    # (trixie+, noble+). amd64/arm64 were rebuilt; armhf wasn't. No
    # riscv64 upstream build exists at all. Strip arch-wide on both
    # until/unless the armhf .deb is refreshed.
    architectures:
      armhf:    { packages_remove: [code] }
      riscv64:  { packages_remove: [code] }
    releases:
      bookworm:
        architectures:
          armhf:  { packages_remove: [thunderbird] }
      trixie:
        architectures:
          armhf:  { packages_remove: [thunderbird] }
      noble:
        # thunderbird on Ubuntu noble armhf/riscv64 is absent (no
        # upstream Ubuntu deb there), so strip on those two arches
        # only. amd64/arm64 get the real .deb from apt.armbian.com.
        architectures:
          armhf:    { packages_remove: [thunderbird] }
          riscv64:  { packages_remove: [thunderbird] }
      resolute:
        architectures:
          armhf:    { packages_remove: [thunderbird] }
          riscv64:  { packages_remove: [thunderbird] }
```

### 浏览器虚拟标记 { #browser-virtual-token }

解析档位配置块时，会用 `browser:` 映射将字面值 `browser` 替换为实际软件包名。查询顺序如下：

1. `browser.<release>.<arch>`：优先匹配发行版与架构组合。
2. `browser.<arch>`：没有发行版专用条目时按架构回退。
3. 没有匹配项则删除 `browser` 标记，继续安装，不会尝试向 APT 安装名叫 `browser` 的包。

同一架构在不同发行版可能匹配不同的浏览器，因此需要按发行版配置：

- Debian 提供 `firefox-esr`，不提供 `firefox` 软件包。
- Ubuntu 提供的 `chromium` 和 `firefox` deb 是 Snap 引导包，需要 `snapd`。Armbian 不预装 snapd，改用 apt.armbian.com 提供的 `chromium`、`firefox` 或 `google-chrome-stable` deb。
- amd64 使用 `google-chrome-stable`。Google 没有提供 ARM 或 RISC-V 版本。
- Debian 和 Ubuntu 均未为 riscv64 构建 `chromium`。
- Ubuntu 不为 riscv64 提供 `firefox` 或 `firefox-esr`，在该组合上回退到轻量的原生 GTK 浏览器 `epiphany-browser`（GNOME Web）。
- Debian riscv64 使用 Debian 仓库提供的 `firefox-esr`。
- 清单中只为 `sid` 声明了 `loong64`，目前该架构也没有 `chromium`，因此使用 `firefox-esr`。

## Python 工具：parse_desktop_yaml.py { #python-helper-parse_desktop_yamlpy }

Bash 模块通过 `python3` 调用此命令行工具。它负责 YAML 解析与验证，Bash 模块无需直接处理 YAML。

### 用法 { #usage }

```bash
# Parse one desktop at a tier and emit DESKTOP_* shell variables.
# --tier is mandatory.
parse_desktop_yaml.py <yaml_dir> <de_name> <release> <arch> --tier <minimal|mid|full>

# List all desktops as TSV (name<TAB>status<TAB>available<TAB>archs)
# The third column is "yes"/"no" for the computed DESKTOP_AVAILABLE.
parse_desktop_yaml.py <yaml_dir> --list <release> <arch> \
    [--filter <available|unavailable|all>]   \
    [--status <supported,community,unsupported>]

# Same as --list but JSON-formatted.
parse_desktop_yaml.py <yaml_dir> --list-json <release> <arch> \
    [--filter <available|unavailable|all>]   \
    [--status <supported,community,unsupported>]

# Print "<name>\t<primary_pkg>" for every desktop, used by `installed`
parse_desktop_yaml.py <yaml_dir> --primaries <release> <arch>
```

`--list` 和 `--list-json` 的两个筛选参数相互独立。未指定时采用兼容既有调用方的默认行为：

- `--filter` 按计算出的 **`DESKTOP_AVAILABLE`** 筛选，即 YAML 是否声明了当前发行版和架构。取值为 `available`（默认，只显示声明了该组合的桌面）、`unavailable`（只显示未声明该组合的桌面）或 `all`（不限制）。
- `--status` 按人工维护的 **`DESKTOP_STATUS`** 筛选，接受逗号分隔的保留列表，未指定时保留全部。例如 `--status supported,community` 会排除 `unsupported`。

### 单桌面模式的输出变量 { #variables-emitted-per-desktop-mode }

所有值都用双引号包裹，并经 `shell_escape()` 处理（转义 `\`、`"`、`$` 和 `` ` ``），供 Bash 调用方使用 `eval` 读取。

| 变量 | 来源 | 备注 |
|---|---|---|
| `DESKTOP_PACKAGES` | 按各档依次合并 common、桌面专用及发行版 `packages`，再按各层 `packages_remove` 和 `tier_overrides` 过滤，并解析 `browser` 标记。 | 以空格分隔，可传给 `apt install`。 |
| `DESKTOP_PACKAGES_UNINSTALL` | 通用配置、桌面及发行版设置中的 `packages_uninstall` 合集。 | 以空格分隔。 |
| `DESKTOP_PRIMARY_PKG` | 过滤后第一个来自桌面专用配置的软件包。 | `module_desktops status` 用它进行 `dpkg -l` 检查。 |
| `DESKTOP_DM` | `display_manager`，默认 `lightdm` | |
| `DESKTOP_STATUS` | YAML 手工声明的 `status`，默认 `unsupported`，可选 `supported`、`community` 和 `unsupported`。 | 与 `DESKTOP_AVAILABLE` 独立，社区桌面能否在某组合安装取决于 YAML 是否声明该发行版与架构。 |
| `DESKTOP_AVAILABLE` | 若 `releases` 中含有 `release`，且对应的 `architectures` 包含 `arch`，则为 `yes`，否则为 `no`。 | 由配置计算而得，2026 年 4 月前称为 `DESKTOP_SUPPORTED`。改名是为了与人工声明的支持标签区分。 |
| `DESKTOP_DESC` | `description`，默认 `de_name` | |
| `DESKTOP_TIER` | 请求的档位 | 原样取自 `--tier` 参数。 |
| `DESKTOP_REPO_URL` | `repo.url` | 只在声明 `repo:` 时输出。 |
| `DESKTOP_REPO_KEY_URL` | `repo.key_url` | 只在声明 `repo:` 时输出。 |
| `DESKTOP_REPO_KEYRING` | `repo.keyring` | 只在声明 `repo:` 时输出。 |
| `DESKTOP_REPO_SUITES_COUNT`、`DESKTOP_REPO_SUITE_<n>` | 每个 `repo.suite` 对应一项，缺省为发行版代号。 | 只在声明 `repo:` 时输出。 |
| `DESKTOP_REPO_COMPONENTS` | `repo.components`，默认 `main`。 | 只在声明 `repo:` 时输出。 |
| `DESKTOP_REPO_PREFS_COUNT`、`DESKTOP_REPO_PREFS_<n>_{ORIGIN,SUITE,ORIGIN_HOST,PACKAGES,PRIORITY}` | 每个 `repo.preferences` 条目对应一项，未设置时数量为 0。 | 只在声明 `repo:` 时输出。 |

### 解析顺序 { #resolution-algorithm }

给定 `(de_name, release, arch, tier)` 后：

1. 将 `packages` 和 `removes` 初始化为空列表。
2. 从 `minimal` 起**依次处理至目标档位**。在每一档：
    - 依次合并 `common.tiers.<tier>.packages`、`de.tiers.<tier>.packages`，并使用相应的 `packages_remove` 过滤。
    - 根据发行版和架构应用 `common.tier_overrides.<tier>`。
    - 根据发行版和架构应用 `de.tier_overrides.<tier>`。
3. **解析 `browser` 标记**：从 `common.browser.<release>.<arch>` 取值，失败时回退到 `common.browser.<arch>`，仍无值就移除此标记。
4. **应用发行版配置**：先按 `release.<release>.packages_remove` 过滤，再添加 `release.<release>.packages`。
5. **计算 `packages_uninstall`**：合并 common 和桌面精简档的 `packages_uninstall` 以及发行版配置中的相应条目。
6. **计算 `DESKTOP_PRIMARY_PKG`**：按遍历顺序，取发行版和架构过滤后保留的第一个桌面专用软件包。
7. 输出所有 `DESKTOP_*` 变量。

### 错误处理与验证 { #error-handling-and-validation }

解析器严格验证顶层结构，子节点类型不符时会归一化处理。

- **必须提供 `--tier`**。省略此参数会打印用法并返回 1。无效档位（如 `ultra`）会报错。
- **防止路径穿越**：通过 `os.path.realpath` 和 `commonpath` 核对 `de_name` 指向的文件是否位于 `yaml_dir` 内。超出该目录的目标会被拒绝，返回 `Error: invalid desktop name '<name>'` 和退出码 1。
- **类型归一化**：`tiers`、`releases`、`architectures`、`tier_overrides`、`repo` 等字段和列表采用 `_as_dict` 或 `_as_list` 处理。类型不符时使用空值（`{}` 或 `[]`），避免 `AttributeError` 和类似 `arch in "arm64"` 的意外字符串匹配。

### 列表与 JSON 列表模式 { #list-and-json-list-modes }

遍历每个 `*.yaml`（不含 `common.yaml`），解析发行版配置，每个桌面输出一行。默认只显示所请求 `(release, arch)` 下 `DESKTOP_AVAILABLE=yes` 的桌面。可以用 `--filter unavailable` 或 `--filter all` 覆盖，或用 `--status <csv>` 按人工声明的 `status` 筛选。`module_desktops install` 在报错时用它列出可用桌面，`module_desktops supported` 用它输出供程序处理的目录。这些模式无需 `--tier`。

JSON 条目格式如下，其中两个状态字段彼此独立：

```json
{
  "name": "budgie",
  "description": "Budgie - elegant desktop from Solus project",
  "display_manager": "lightdm",
  "status": "community",
  "available": true,
  "architectures": ["arm64", "amd64"]
}
```

## Bash 模块 API { #bash-module-api }

configng 的加载器加载所有函数。函数共享全局状态（`DESKTOP_*`、`desktops_dir` 和 `DISTROID`），调用方应遵循文档约定的顺序。

### module_desktops

```text
module_desktops <command> [de=<name>] [tier=<tier>] [arch=<arch>] [release=<release>] [mode=<mode>]
```

顶层分发函数。参数 `de=`、`tier=`、`arch=`、`release=` 和 `mode=` 从 `$@` 逐项解析。

| 命令 | 行为 | 必填参数 |
|---|---|---|
| `install` | 执行完整[安装流程](#lifecycle-install)。`pkg_install` 失败时停止后续状态变更。`mode=build` 用于镜像构建，会跳过用户检测、用户组、skel 同步、显示管理器启动和自动登录。 | `de=`、`tier=`（可选 `mode=build`） |
| `remove` | 禁用自动登录并停止显示管理器，根据 `<de>.packages` 清单彻底移除软件包，运行 `pkg_clean`，将 `default.target` 改回 multi-user，并切换到 multi-user.target 使当前会话回到控制台。 | `de=` |
| `upgrade` | 将桌面升级到更高档位。目标档位相同或更低时拒绝；降低档位请用 `downgrade`。 | `de=`、`tier=` |
| `downgrade` | 降低桌面档位。待移除软件包与安装清单取交集，防止移除用户自己安装的包。 | `de=`、`tier=` |
| `set-tier` | 根据当前档位自动判断上调或下调。参数同 `upgrade` 和 `downgrade`。未安装桌面或档位相同时会给出说明，用于对话菜单的档位切换。 | `de=`、`tier=` |
| `tier` | 在 stdout 输出当前档位（`minimal`、`mid` 或 `full`）或 `not installed`。已安装时返回 0，否则返回 1。 | `de=` |
| `at-tier` | 静默检查桌面是否已安装且档位与目标相符，两者都满足时返回 0。用于对话菜单条件。 | `de=`、`tier=` |
| `status` | 通过 `dpkg -l` 检查是否安装 `DESKTOP_PRIMARY_PKG`。安装时返回 0，否则返回 1。两种情况均不输出，可供反复进行的菜单条件检查。 | `de=` |
| `disable` | `systemctl stop && disable display-manager`。 | — |
| `enable` | `systemctl enable && start display-manager`。 | — |
| `auto` | 为 `DESKTOP_DM`（gdm3、sddm 或 lightdm）启用自动登录。就地编辑 GDM 配置文件，保留用户修改。 | `de=` |
| `manual` | 撤销自动登录，可重复运行。 | `de=` |
| `login` | 已配置自动登录时返回 0。用行首锚定的正则忽略 Noble 默认 `custom.conf` 中的已注释示例。 | `de=` |
| `supported` | 有 `de=` 时，按 `arch=` 和 `release=` 对应的 `DESKTOP_AVAILABLE` 输出 `true` 或 `false`；无 `de=` 时输出 JSON 目录。可用 `filter=available\|unavailable\|all`（默认 `available`）按可用性筛选，或用 `status=<csv>` 按支持标签筛选。例如 `status=supported,community` 会隐藏 `unsupported`。 | 可选 `de=`、`arch=`、`release=`、`filter=`、`status=` |
| `installed` | 有任意桌面已安装时返回 0，使用缓存的 `--primaries` 查询。 | — |
| `help` | 显示帮助后退出。 | — |

#### 安装清单文件 { #manifest-files }

每个已安装的桌面在 `/etc/armbian/desktop/` 下有两个文件：

| 文件 | 格式 | 用途 |
|---|---|---|
| `<de>.packages` | 每行一个软件包名 | 记录 `module_desktops install` 新增的软件包，从 `pkg_install` 使用 `apt-get -s install` 模拟安装时得到的 `ACTUALLY_INSTALLED` 数组中获取。`remove` 传给 `pkg_remove`，`downgrade` 用它限制可移除的包。 |
| `<de>.tier` | 一行：`minimal`、`mid` 或 `full` | 记录实际安装档位，由 `status`、`tier`、`at-tier`、`upgrade`、`downgrade` 和 `set-tier` 读取，由 `install` 和档位切换命令写入。 |

#### 自动登录配置文件 { #auto-login-files-written }

| 显示管理器 | 文件 |
|---|---|
| `gdm3` | Ubuntu 为 `/etc/gdm3/custom.conf`，Debian 为 `/etc/gdm3/daemon.conf`。按照 `/etc/os-release` 中的 `ID=` 判断，和发行版代号无关（`bookworm`、`trixie` 均用 `daemon.conf`）。用 sed 就地修改，保留 `WaylandEnable=false` 等用户设置。 |
| `sddm` | `/etc/sddm.conf.d/autologin.conf`，独立配置片段，保留已有配置。 |
| `lightdm` | `/etc/lightdm/lightdm.conf.d/22-armbian-autologin.conf`，独立配置片段，保留已有配置。 |

### module_desktop_yamlparse

```text
module_desktop_yamlparse <de_name> [arch] [release] [tier]
```

包装 `parse_desktop_yaml.py`。先重置全部 `DESKTOP_*` 全局变量，再调用工具，使用 `eval` 读取其标准输出。解析失败时返回 1，并保留解析器的标准错误输出。

默认值：
- `arch` → `dpkg --print-architecture`
- `release` → `$DISTROID`
- `tier` → `minimal`。传给解析器的 `--tier` 参数，使只需要 `DESKTOP_DM` 或 `DESKTOP_PRIMARY_PKG` 的调用（如状态检查和自动登录）无需知道实际档位。

```bash
module_desktop_yamlparse xfce
echo "$DESKTOP_PRIMARY_PKG"   # → xfce4

module_desktop_yamlparse xfce arm64 trixie full
echo "$DESKTOP_TIER"          # → full
echo "$DESKTOP_PACKAGES"      # → minimal + mid + full set, with browser resolved
```

### module_desktop_yamlparse_list

```text
module_desktop_yamlparse_list [arch] [release]
```

用 `--list` 调用解析器，在标准输出中打印 TSV。用于为未指定 `de=` 的 `install` 命令生成可选桌面提示。

### module_desktop_supported

```text
module_desktop_supported <de_name> [arch] [release]
```

`module_desktop_yamlparse` 的便捷封装，按 `DESKTOP_AVAILABLE` 返回 0 或 1。它不显示解析器的标准错误，适合条件判断和 CI。该检查并不读取人工声明的 `DESKTOP_STATUS`。如果 `status: unsupported` 的桌面仍声明了所请求的发行版及架构，函数也可能返回 0。需要排除这类桌面时请另行筛选 `DESKTOP_STATUS`。

### module_desktop_repo

```text
module_desktop_repo <de_name>
```

设置自定义 APT 软件源。必须在 `module_desktop_yamlparse` 之后调用，因为它依赖 `DESKTOP_REPO_URL`、`DESKTOP_REPO_KEY_URL` 和 `DESKTOP_REPO_KEYRING`。

执行过程：

1. 验证 `de_name` 是否匹配 `^[a-zA-Z0-9._-]+$`。这是 YAML 解析器路径检查之外的另一道防线。
2. 用 `curl --retry 3 --connect-timeout 10 --max-time 30 ... | gpg --dearmor` 写入公钥环。启用 pipefail，以便报告 curl 失败。
3. 检查公钥环文件非空，避免把不能转换成密钥的 HTML 错误页当成成功结果。
4. 写入 `/etc/apt/sources.list.d/<de_name>.list`。每个套件（`DESKTOP_REPO_SUITES_COUNT`）对应一行 `deb [signed-by=<keyring>] <url> <suite> <components>`。组件取 `DESKTOP_REPO_COMPONENTS`（默认 `main`），没有相应设置时回退到 `$DISTROID main`。
5. YAML 声明 `preferences` 时，把 APT 优先级规则写入 `/etc/apt/preferences.d/<de_name>`；无规则时移除该文件。

YAML 中没有 `repo:` 时，此函数不做任何操作。

### module_desktop_branding

```text
module_desktop_branding <de_name>
```

复制品牌资源并运行可选的安装后钩子。每一步均通过 `[[ -d ... ]]` 检查，支持重复运行。

| 来源（相对于 `tools/modules/desktops/`） | 目标 |
|---|---|
| `greeters/lightdm/` | `/etc/armbian/lightdm/`，并同步到 `/etc/lightdm/` |
| `skel/` | `/etc/skel/` |
| `branding/wallpapers/*.jpg` | `/usr/share/backgrounds/armbian/` |
| `branding/wallpapers-lightdm/*.jpg` | `/usr/share/backgrounds/armbian-lightdm/` |
| `branding/icons/*` | `/usr/share/icons/armbian/` |
| `branding/pixmaps/*` | `/usr/share/pixmaps/armbian/` |
| `branding/browsers/etc/` | `/etc/` 下的 chromium、chrome、firefox 和 thunderbird 策略片段，以及 `chromium.d` 的 VPU 参数 |
| `greeters/sddm/themes/*` | `/usr/share/sddm/themes/`，仅适用于 `DESKTOP_DM=sddm` |
| `postinst/<de_name>.sh` | 通过 `bash` 执行，容器或 CI 中跳过 |

GNOME「设置 → 关于」、KDE 信息中心等显示的发行版标志由 `armbian-base-files` 提供，以便和 `/etc/os-release` 中的 `LOGO=` 保持一致。

### module_desktop_getuser

```text
module_desktop_getuser
```

返回第一个有实际登录 Shell 的普通用户。若设置了非 root 的 `$SUDO_USER`，优先采用该用户；否则扫描 `/etc/passwd`，选择第一个 `1000 ≤ uid < 65534` 且 Shell 不匹配 `nologin|false` 的条目。未找到时返回 1。

### module_update_skel

```text
module_update_skel install
```

遍历 `getent passwd`，处理非 root、主目录存在且满足 `1000 ≤ uid < 65534` 的用户：

1. 用 `find -mindepth 1` 遍历 `/etc/skel`。对每个条目：
    - 目录：目标不存在时创建。
    - 文件：目标不存在时复制，保留现有文件。
2. 运行 `chown -R "$uid:$gid" "$home/"`，确保用户拥有主目录中的配置文件。

递归 `chown` 是为了处理 caja、nemo、gnome-keyring 等软件包的 postinst 脚本可能在首次安装时留在用户 `~/.config` 中的 root 所有文件。修正所有权后，工具才能在用户首次登录时写入自己的配置目录。

### module_appimage

```text
module_appimage <install|remove|status> app=<name>
```

独立的 AppImage 辅助模块。内部 `APPIMAGE_REPO` 注册表将应用名（如 `armbian-imager`）映射到 GitHub 的 `owner/repo`，从最新发布下载匹配架构后缀的 AppImage。`module_appimage install` 还会安装运行依赖，包括 `libfuse2`、`fuse3` 和 `libgles2`、`libegl1`、`libgl1`、`libgl1-mesa-dri`。

桌面安装默认不调用此模块。如需 AppImage 版 `armbian-imager`，可运行 `armbian-config --api module_appimage install app=armbian-imager`。

## 安装生命周期 { #lifecycle-install }

`module_desktops install` 的安装流程按顺序执行，并尽量支持重复运行。**每个改变系统状态的步骤都以其前一步成功为前提。**

标为 `[R]` 的步骤只在运行中的系统里执行；构建镜像（`mode=build`）时没有真实用户，会跳过这些步骤。标为 `[B]` 的步骤在两种模式均执行。

```{ .text linenums="0" }
 1. [B] Validate args              de= and tier= both required; tier must be minimal|mid|full
 2. [R] Resolve target user        module_desktop_getuser (skipped in mode=build)
 3. [B] Parse YAML at target tier  module_desktop_yamlparse $de $arch $release $tier
 4. [B] Validate package list      exit if DESKTOP_PACKAGES / DESKTOP_PRIMARY_PKG empty
 5. [B] Warn on unavailable        DESKTOP_AVAILABLE != yes → stderr warning, continue
 6. [B] Suppress interactive       debconf-set-selections + DEBIAN_FRONTEND=noninteractive
 7. [B] Configure custom repo      module_desktop_repo $de  (no-op if no repo: block)
 8. [B] Write apt pin              _module_desktops_write_apt_pin  (force apt.armbian.com .debs)
 9. [B] apt update                 pkg_update
10. [B] Reset ACTUALLY_INSTALLED   array used by pkg_install to record new packages
11. [B] apt install desktop pkgs   pkg_install $DESKTOP_PACKAGES        ← bail on failure
12. [B] apt install + register DM  pkg_install $DESKTOP_DM              ← bail on failure
                                   /etc/X11/default-display-manager
13. [R] (Armbian) install plymouth if /etc/apt/sources.list.d/armbian.{list,sources} present   (runtime only; skipped when mode=build)
14. [B] Save install manifest      /etc/armbian/desktop/<de>.packages and <de>.tier
15. [B] Purge unwanted packages    apt-get remove --purge $DESKTOP_PACKAGES_UNINSTALL
16. [B] Install branding           module_desktop_branding $de (browser policies, VPU flags, etc.)
17. [R] Add user to groups         sudo netdev audio video dialout plugdev input bluetooth systemd-journal ssh
18. [R] Profile sync daemon (psd)  touch ~/.activate_psd, sudoers entry
19. [R] Sync skel to existing users module_update_skel install  (with chown -R safety net)
20. [R] Stop other DMs             gdm3/lightdm/sddm one by one
21. [R] Start display manager      systemctl start display-manager      ← container path also skips
22. [R] Switch default.target      systemctl set-default graphical.target  ONLY if step 21 succeeded
23. [R] Enable auto-login          module_desktops auto de=$de
```

**`mode=build`** 用于构建镜像。此时根文件系统中没有普通用户（armbian-firstrun 会在首次启动时创建用户），不适合在 chroot 中执行显示管理器或 systemd 的运行时操作。软件包、品牌资源、清单和 `/etc/skel` 会写入镜像，首个用户在 `useradd` 时继承 skel，armbian-firstrun 会管理 `graphical.target`。

第 11 或 12 步失败时，函数返回 1，不再继续执行后续改动。安装清单不会写入，`default.target` 仍保留为 `multi-user`，显示管理器也不会启动。已经开始的软件包操作是否留下改动，应以 APT 的实际结果为准。

## 卸载生命周期 { #lifecycle-remove }

```{ .text linenums="0" }
 1. Validate args                 de= required
 2. Read installed tier marker    /etc/armbian/desktop/<de>.tier (default: minimal)
 3. Parse YAML at the installed   module_desktop_yamlparse $de $arch $release $installed_tier
    tier
 4. Disable auto-login            module_desktops manual de=$de
 5. Stop display manager          systemctl stop display-manager
 6. Switch default.target         systemctl set-default multi-user.target
 7. Isolate to multi-user         systemctl isolate multi-user.target  (drops running session
                                  to console immediately, no reboot needed)
 8. Compute removable set         from /etc/armbian/desktop/<de>.packages
                                  fallback: walk DESKTOP_PACKAGES through dpkg-query
 9. Filter out essentials         apt-get -s -y purge <list>  (simulation, stderr parsed)
                                  every package apt flags under "WARNING: The following
                                  essential packages will be removed" is dropped from
                                  the removable set — see note below
10. Purge remaining set           apt-get -y purge <filtered list>   ← bail on failure,
                                  manifest preserved for retry
11. Delete manifest files         rm /etc/armbian/desktop/<de>.{packages,tier}  (only after 10 succeeds)
12. pkg_clean                     apt-get clean — reclaim downloaded .deb cache
```

`set-default` 与 `isolate` 共同确保卸载后用户可立即在 tty1 登录，无需重启。否则系统可能停留在 `graphical.target`，但没有显示管理器，导致本地控制台空白。

**第 9 步为何过滤必要软件包。** 卸载直接调用 `apt-get -y purge`。如果走封装 `apt-get autopurge` 的 `pkg_remove`，APT 还会清理孤立依赖。在 Trixie、Noble 及更新的 t64 镜像中，随 `e2fsprogs` 引入的 `libext2fs2t64`、`libss2` 和 `logsave` 可能标为自动安装，移除桌面后整条依赖链可能被列入清理。APT 2.9 或更新版、solver 3.0 会拒绝该事务并报 `E: Essential packages were removed and -y was used without --allow-remove-essential`。直接执行 `apt-get purge` 可避免额外清理，安装清单已包含所需范围。

有些基础镜像没有预装 `e2fsprogs`，例如基于 debian-slim 重建的 `armbian/repository-update:*-armhf`。安装桌面时若由 `dracut-install` 或 `gnome-disk-utility` 间接引入它，它就会进入安装清单。为避免移除必要软件包，第 9 步先模拟清理，解析 APT 的必要软件包告警，去除 `(due to X)` 附注，再从实际清理列表中移除所有告警项。

如果第 10 步失败，函数返回 1，并保留安装清单。下次运行 `remove` 会按同一份清单重试，避免回退到较不精确的 YAML 解析路径。

## 档位升降级生命周期 { #lifecycle-upgrade-and-downgrade }

`upgrade` 和 `downgrade` 共用 `_module_desktops_change_tier`：

```{ .text linenums="0" }
1.  Validate args                 de= and tier= required; tier must be minimal|mid|full
2.  Read current tier marker      /etc/armbian/desktop/<de>.tier (must exist)
3.  Validate direction            upgrade refuses target <= current
                                  downgrade refuses target >= current
                                  same tier → no-op message, exit 0
4.  Parse YAML twice              once at current tier, once at target tier
                                  store the package lists in two bash arrays
5.  Compute set difference        (awk on per-line printf input)
                                  upgrade:   to_install = target - current
                                  downgrade: removable  = current - target
6.  (downgrade only) intersect    removable ∩ <de>.packages — never touch
                                  packages the user installed manually
                                  outside the desktop install path
7.  Apply                         pkg_install (upgrade) or pkg_remove (downgrade)
8.  Update manifest               append new packages, or remove drained ones
9.  Update tier marker            /etc/armbian/desktop/<de>.tier
```

`set-tier` 封装同一个辅助函数，比较当前档位与目标档位后确定切换方向。对话框中的「将 <DE> 切换到 <tier>」菜单使用此入口。

## 容器与 CI { #container-and-ci-awareness }

满足以下任一条件时，`_desktop_in_container` 返回 true：

- 存在 `/.dockerenv`。
- 存在 `/run/.containerenv`。
- 设置了 `$CI`。
- 设置了 `$GITHUB_ACTIONS`。

在容器中，流程仍会安装软件包、复制品牌资源和处理 skel，但会**跳过**以下操作：

- 启动或停止显示管理器。
- 执行 `set-default graphical.target`。
- 更改自动登录后重启显示管理器。
- 卸载时调用 `systemctl isolate`。
- 执行各桌面专用的 `postinst/<de_name>.sh` 钩子。

这样，Docker 镜像的预配置可直接复用同一套流程。

## 添加桌面环境 { #adding-a-new-desktop }

1. **创建 YAML。** 按 [YAML 结构](#yaml-schema)在 `tools/modules/desktops/yaml/<de_name>.yaml` 创建文件。至少需要 `display_manager`、`status`、`tiers.minimal.packages`，以及一个带 `architectures` 列表的 `releases.<codename>` 条目。
2. **覆盖档位配置（可选）。** 需要调整通用默认值时才添加 `tiers.mid` 或 `tiers.full` 块，多数桌面可以原样继承这两档。
3. **处理软件包差异（可选）。** 只在已知某桌面缺少软件包的架构或发行版与架构组合下使用 `tier_overrides`。多个桌面都遇到的缺失放入 `common.yaml`。
4. **自定义仓库（可选）。** 如果发行版默认仓库不提供该桌面，添加 `repo:`，并把公钥环路径设在 `/usr/share/keyrings/` 下。
5. **安装后钩子（可选）。** 如需在 `apt install` 后进行桌面专用配置，将脚本放到 `tools/modules/desktops/postinst/<de_name>.sh`。容器和 CI 中会自动跳过它。
6. **覆盖品牌资源（可选）。** 品牌资源都在共享目录下。只有特定桌面需要不同资源时，才添加专用文件。
7. **对每个档位做一次解析器冒烟测试：**

    ```bash
    cd configng
    for tier in minimal mid full; do
        python3 tools/modules/desktops/scripts/parse_desktop_yaml.py \
            tools/modules/desktops/yaml <de_name> trixie arm64 --tier $tier
        echo "---"
    done
    ```

    应输出所有 `DESKTOP_*` 变量。YAML 已声明的发行版与架构组合应得到 `DESKTOP_AVAILABLE="yes"`，并且 `DESKTOP_TIER` 应等于请求的档位。

8. **检查列表模式：**

    ```bash
    python3 tools/modules/desktops/scripts/parse_desktop_yaml.py \
        tools/modules/desktops/yaml --list trixie arm64
    ```

    新桌面应出现在已声明的发行版与架构组合的 TSV 输出中。

9. **在可丢弃的虚拟机或容器中运行端到端测试：**

    ```bash
    armbian-config --api module_desktops install de=<de_name> tier=minimal
    armbian-config --api module_desktops upgrade de=<de_name> tier=mid
    armbian-config --api module_desktops upgrade de=<de_name> tier=full
    armbian-config --api module_desktops downgrade de=<de_name> tier=minimal
    armbian-config --api module_desktops remove de=<de_name>
    ```

10. **添加菜单项。** 如果希望在对话菜单中显示该桌面，请编辑 `tools/json/config.system.json`。现有桌面按以下方式分配每个桌面的编号：

    | 编号 | 操作 |
    |---|---|
    | `*01` | 安装精简档 |
    | `*02` | 卸载 |
    | `*03` | 启用自动登录 |
    | `*04` | 禁用自动登录 |
    | `*05` | 安装中等档 |
    | `*06` | 安装完整档 |
    | `*07` | 切换到精简档 |
    | `*08` | 切换到中等档 |
    | `*09` | 切换到完整档 |

    `*07-*09` 使用 `module_desktops set-tier`，并通过 `module_desktops status de=<X> && ! module_desktops at-tier de=<X> tier=<target>` 判断菜单项是否可见。

    **`status: community` 的社区桌面**标为 `[CSC]`，按 `kde-neon` 的先例只分配 `*01`（安装精简档）、`*02`（卸载）、`*03`（自动登录）和 `*04`（手动登录）。不提供三档安装和 set-tier。描述和 `short` 字段均加 `[CSC]` 后缀，以便区分社区桌面。请不要为 `status: unsupported` 添加菜单项，以免将用户引到未受支持的安装流程。

## 自动核查发行版与架构组合 { #matrix-audit-automation }

桌面环境、发行版与架构组成多个组合，长期维护时常遇到两类差异：

1. **缺少发行版配置**：`armbian/build` 在 `config/distributions/` 添加了新发行版（例如 Ubuntu `resolute`），但桌面 YAML 没有添加对应条目，导致该版本无法安装桌面。
2. **软件包缺失**：某个发行版与架构组合中已不再提供 `DESKTOP_PACKAGES` 所需的软件包，例如软件包已移除或从未构建。安装时会遇到 `E: Unable to locate package`。

每周运行的 GitHub Actions 工作流会检查这两类问题，把结果交给 Claude Code 生成 YAML 修改建议，并创建草稿拉取请求供维护者审查。

### 组件 { #components }

```text
tools/modules/desktops/github/
├── audit.py           # deterministic scanner — emits audit-report.json
├── audit_prompt.py    # renders the report into a Claude prompt
└── audit_apply.py     # legacy direct-API applier (unused by the workflow)

.github/workflows/
└── maintenance-desktop-audit.yml   # the scheduled workflow
```

只有扫描器联网获取软件包元数据。模型根据报告提出改动，以便缺失项的检测保持可复现，并能有效利用缓存。

### `audit.py`

检查 `tools/modules/desktops/yaml/` 并与以下来源核对：

- `armbian/build` 的 `config/distributions/<release>.conf`：通过 `--build-repo` 指向旁边的检出目录，读取发行版及 `supported`、`csc`、`eos` 等支持状态，跳过 `eos`。
- `packages.debian.org` 和 `packages.ubuntu.com`：每个发行版、架构、软件包组合发送一次 `urllib` 请求，使用 `ThreadPoolExecutor` 并行执行，并在本次进程内缓存响应。

报告格式（`audit-report.json`）：

```json
{
  "scanned_releases": ["bookworm", "noble", "resolute", "trixie"],
  "build_distributions": { "<release>": { "name": "...", "support": "supported|csc|eos", "architectures": [...] } },
  "missing_releases": [ { "release": "resolute", "support_status": "csc", "architectures": [...] } ],
  "package_holes":    [ { "de": "xfce", "release": "trixie", "arch": "riscv64", "tier": "full", "missing": ["libfoo"] } ],
  "skipped_desktops": ["bianbu"],
  "stats": { "desktops": 11, "scope": 4, "holes": 0, "package_lookups": 0 }
}
```

`status: unsupported` 的桌面列入 `skipped_desktops`，不纳入审计。`status: community` 的桌面仍会检查并报告，即使维护者决定暂不处理。

参数：`--tier {minimal,mid,full}` 缩小档位范围，`--release <codename>` 只审计指定发行版，`--skip-network` 试运行并只报告 `missing_releases`。

### `audit_prompt.py`

将 JSON 报告渲染为单份文本提示，使用代码块嵌入报告。该流程限制 Claude 的修改范围：

- 仅修改 `tools/modules/desktops/yaml/` 下的 YAML 文件。
- 对报告中的每个问题都给出处理结果。
- 通用的软件包缺失优先集中在 `common.yaml` 的 `tier_overrides` 中处理，避免把 `packages_remove` 重复写入各桌面的 YAML。
- 缺少发行版时，为每个 `status: supported` 的桌面 YAML 添加对应块，沿用已有结构，只改有发行版差异的内容。
- 为缺包条目添加行内注释，说明是临时仓库缺失还是上游长期不支持该架构等原因。
- 保留原有的两空格缩进。
- 报告为空时记录这一结果，不编辑文件。

### `maintenance-desktop-audit.yml`

触发方式：

- `schedule: '0 6 * * 1'`：每周一 06:00 UTC。发行版和软件包可用性变化较慢，每周检查一次即可。
- `workflow_dispatch`：可选输入为 `tier`、`release` 和 `dry_run`。`dry_run: true` 时，仅运行确定性审计并附上 `audit-report.json`，不调用 Claude 或创建拉取请求。

并发设置为 `group: desktop-audit`、`cancel-in-progress: false`。调度任务不会同时运行，手动触发的任务会排队等待。

作业依次执行：

1. **检出 configng** 到工作区根目录，不传入 `path:`，使 `claude-code-action` 能定位 `.git`。
2. **检出 `armbian/build`** 到 `armbian-build/`，设置 `fetch-depth: 1`。审计只读取 `config/distributions/`，无需完整历史。
3. **设置 Python 3.12** 并执行 `pip install pyyaml`。
4. **运行 `audit.py`**：生成 `audit-report.json`，将 Markdown 汇总表写入 `$GITHUB_STEP_SUMMARY`。当 `missing_releases` 或 `package_holes` 非空时，将 `steps.audit.outputs.actionable` 设为 `true`。
5. **用 `audit_prompt.py` 生成提示词**，只在 `actionable` 且非试运行时执行。
6. **上传 `audit-report`**：无论有无缺失项都上传，保留 30 天，供查看历史。
7. **运行 `anthropics/claude-code-action@v1`**：
    - `claude_code_oauth_token: secrets.CLAUDE_CODE_OAUTH_TOKEN`：从工作流 Secret 读取 Max 订阅的 OAuth 令牌。
    - `claude_args: --max-turns 30 --permission-mode acceptEdits --allowed-tools Edit,Write,Read,Glob,Grep,Bash(git:*)`：上游使用这组参数允许编辑和 Git 操作。**不要把 `Bash(git:*)` 当作只读规则**，通配符不会限定 Git 子命令只能读取。需要只读限制时，请按[权限规则文档](https://code.claude.com/docs/en/permissions#bash)限制具体子命令并配合运行环境的权限控制。
8. **保存 Claude 执行日志**：将 `${RUNNER_TEMP}/claude-execution-output.json` 复制到工作区，并使用 `if: always()` 上传为 `claude-execution-output`。任务失败或未改文件时均可查看。
9. **清理临时文件**：从工作树移除 `armbian-build/`、`audit-report.json`、`claude-prompt.txt` 和 `claude-execution-output.json`，让后续操作只处理 YAML 修改。
10. **运行 `peter-evans/create-pull-request@v6`**：使用 `bot/desktop-matrix-audit` 分支、`main` 基准和 `add-paths: tools/modules/desktops/yaml/*`，启用 `delete-branch: true`、`draft: true`，加上 `bot`、`desktops`、`documentation` 标签。正文采用 `steps.claude.outputs.structured_output`。如果没有改动，分支不会领先 main，不会开拉取请求，任务仍保留审计报告。

### 权限 { #permissions }

```yaml
permissions:
  contents: write        # push to bot/desktop-matrix-audit
  pull-requests: write   # open the PR
  id-token: write        # claude-code-action OIDC
```

### 审查自动生成的拉取请求 { #reviewing-a-bot-pr }

自动拉取请求以草稿形式打开。合并前由维护者核对：

1. 阅读正文，确认列出了每个修改文件及原因。
2. 确认改动仅在 `tools/modules/desktops/yaml/` 内。即使 `add-paths` 已有限制，也需核对实际差异。
3. 新增发行版配置时，抽查它是否正确继承现有配置，例如 `xfce.yaml` 的 `resolute` 块应接近现有 `trixie` 或 `noble` 块。
4. 对跨桌面的软件包缺失，确认在 `common.yaml` 的 `tier_overrides` 中集中处理，没有各自重复配置。
5. 检查说明缺包原因的注释是否准确。例如「尚未进入 Trixie」可能随时间失效，「上游无 riscv64 移植」则说明了具体障碍。
6. 标记为可审查后按常规流程合并。`delete-branch: true` 会清理自动化分支。

如果 Claude 判定报告无需改动（例如仅有维护者暂缓处理的 `csc` 发行版），运行会保留 `audit-report` 而不创建拉取请求。可检查报告与 `claude-execution-output` 以确认原因。

## 常见问题 { #common-pitfalls }

### packages_uninstall 引发的级联卸载 { #packages_uninstall-cascade }

`tiers.minimal.packages_uninstall` 中的软件包会在安装结束后通过 `apt-get remove --purge` 移除。如果该包是桌面元软件包的硬性 `Depends:`，APT 的自动移除也可能卸载元软件包。在设置了 `APT::Get::AutomaticRemove "true"` 的系统（例如 Ubuntu Noble 或 Resolute）上，后续移除还可能波及更多桌面组件。实际遇到的例子包括：

- 加入任何由 `xfce4-goodies` 硬依赖的插件，例如 `xfce4-clipman-plugin`，可能连带移除 `xfce4-goodies` 及大量桌面组件。
- 加入 `language-selector-gnome` 会连带移除 Ubuntu 上硬依赖它的 `gnome-control-center`，导致无法打开设置。
- 加入 `kdeconnect` 或 `khelpcenter` 会连带移除 `neon-desktop`。

**规则：**不要把随桌面安装的元软件包的 `Depends:` 放进 `packages_uninstall`。添加条目前，用 `apt-cache rdepends --installed <pkg>` 核对已安装的软件包依赖。

### GDM 的 daemon.conf 和 custom.conf { #gnome-daemonconf-vs-customconf }

Debian 和 Ubuntu 都提供 `gdm3`，但使用不同的配置文件：

- Debian（各版本）：`/etc/gdm3/daemon.conf`。
- Ubuntu（各版本）：`/etc/gdm3/custom.conf`。

`module_desktops auto` 根据 `/etc/os-release` 的 `ID=ubuntu` 选择配置文件。旧实现根据发行版代号判断，在 Debian Bookworm 上会写错文件。

`auto` 使用 sed 就地编辑，保留 `WaylandEnable=false` 等用户配置，不通过 `cat > $file` 整份覆盖文件。

### 登录检查的正则锚点 { #login-regex-anchoring }

Ubuntu Noble 默认的 `/etc/gdm3/custom.conf` 含有一行已注释的示例：

```ini
#  AutomaticLoginEnable = true
```

没有行首锚点的 `grep` 表达式 `AutomaticLoginEnable\s*=\s*true` 会误匹配注释，导致新系统上的 `module_desktops login` 错误返回 0。使用行首锚定的 `^AutomaticLoginEnable[[:space:]]*=[[:space:]]*true`，即可排除注释。

## 安全注意事项 { #security-notes }

- **路径穿越**：命令行提供的 `de_name` 会传给 `os.path.join(yaml_dir, f"{de_name}.yaml")`。解析器用 `os.path.realpath` 解析两条路径并拒绝 `yaml_dir` 之外的目标，覆盖相对路径、绝对路径和符号链接。`module_desktop_repo` 在写入 `/etc/apt/sources.list.d/<de_name>.list` 前，还会检查名称是否匹配 `^[a-zA-Z0-9._-]+$`。
- **Shell 注入防护**：Python 工具用 `shell_escape()` 转义输出值中的反斜杠、双引号、美元符号和反引号，Bash 调用方以 `eval` 读取这些经过编码的变量。
- **下载 GPG 公钥环**：在 `set -o pipefail` 下运行 `curl | gpg --dearmor`，使用 `--retry 3 --connect-timeout 10 --max-time 30`，并在转换后检查文件非空，以免把下载失败或 HTML 错误页默认为成功。
- **APT 软件源**用 `[signed-by=<keyring>]` 指定公钥环，不使用 `apt-key`。每个桌面用独立的软件源文件 `/etc/apt/sources.list.d/<de_name>.list`，可用一次 `rm` 移除对应文件。

## 另请参阅 { #see-also }

- [扩展](/build-framework/extensions/)：通过板型配置接入扩展，在构建期间使用钩子。
- [Armbian Config](../config/index.md)：`armbian-config` 的用户操作文档。
- [configng 仓库](https://github.com/armbian/configng)：本页模块的源代码。
