---
seo_title: "Armbian 发布自动化与 CI 流水线"
description: "了解 Armbian 发布自动化与 CI，包括各仓库的职责、如何生成构建清单和推荐镜像、如何运行发布构建，以及软件包如何发布到 apt.armbian.com。"
---

# 发布自动化 { #release-automation }

Armbian 的发布自动化分布在四个仓库中。先确认各组件归哪个仓库维护，本页所述的更改几乎都要向其中一个仓库提交拉取请求。

| 仓库 | 职责 |
|:--|:--|
| [`armbian/build`](https://github.com/armbian/build) | 构建框架本身（`compile.sh`）、开发板配置和内核补丁 |
| [`armbian/ci`](https://github.com/armbian/ci) | 构建流水线，包括所有编译产物和构建镜像的工作流 |
| [`armbian/armbian.github.io`](https://github.com/armbian/armbian.github.io) | 生成构建清单、发布软件包仓库、维护镜像站和下载页面 |
| [`armbian/os`](https://github.com/armbian/os) | 第三方软件包定义（`external/*.conf`） |

???+ note
    构建工作流已从 `armbian/os` 迁移到 `armbian/ci`。仍留在 `armbian/os` 中的 `complete-artifact-matrix-*.yml` 文件已被取代，现已停止运行。`armbian/os` 仍是第三方软件包定义的权威来源。要添加或更新第三方软件包，仍向 `external/` 提交拉取请求。

???+ note
    可通过 [https://actions.armbian.com/](https://actions.armbian.com/) 查看 Armbian Actions 脚本的运行状态和执行详情。

## 准备构建清单 { #prepare-build-lists }

本节所述数据来自 [`image-info.json`](https://github.armbian.com/image-info.json)，由构建框架使用 `./compile.sh inventory-boards` 生成。只有[手动覆盖](#manual-overrides)中的文件由人工维护。

### 生成构建目标 { #target-generation }

构建目标 YAML 文件由 [`generate_targets.py`](https://github.com/armbian/armbian.github.io/blob/main/scripts/generate_targets.py) 生成，并提交到 `armbian.github.io` 的 `data` 分支，通过 [github.armbian.com](https://github.armbian.com/) 对外提供。请从网站读取文件，分支中的 `data/release-targets/x` 对应网站上的 `https://github.armbian.com/release-targets/x`。

| 生成的文件 | 使用者 | 执行时间 |
|:--|:--|:--|
| [`targets-release-standard-support.yaml`](https://github.armbian.com/release-targets/targets-release-standard-support.yaml) | [`build-standard-support.yml`](https://github.com/armbian/ci/actions/workflows/build-standard-support.yml) | 手动 |
| [`targets-release-apps.yaml`](https://github.armbian.com/release-targets/targets-release-apps.yaml) | [`build-apps.yml`](https://github.com/armbian/ci/actions/workflows/build-apps.yml) | 手动 |
| [`targets-release-nightly.yaml`](https://github.armbian.com/release-targets/targets-release-nightly.yaml) | [`build-nightly.yml`](https://github.com/armbian/ci/actions/workflows/build-nightly.yml) | 每日 02:30 UTC |
| [`targets-release-community-maintained.yaml`](https://github.armbian.com/release-targets/targets-release-community-maintained.yaml) | [`build-community.yml`](https://github.com/armbian/ci/actions/workflows/build-community.yml) | 每周四 23:00 UTC |

???+ note
    若需调整目标生成逻辑，请向 [`scripts/generate_targets.py`](https://github.com/armbian/armbian.github.io/blob/main/scripts/generate_targets.py) 提交拉取请求。

### 推荐镜像 { #recommended-images }

下载页和 [Armbian 镜像写入工具](https://imager.armbian.com/)使用的推荐镜像来自正则表达式映射文件 [`exposed.map`](https://github.armbian.com/release-targets/exposed.map)，该文件由同一个脚本生成。

示例

```text
bananapim7/archive/Armbian_[0-9].*Bananapim7_bookworm_vendor_[0-9]*.[0-9]*.[0-9]*_minimal.img.xz
bananapim7/archive/Armbian_[0-9].*Bananapim7_noble_vendor_[0-9]*.[0-9]*.[0-9]*_gnome-kisak_desktop.img.xz
```

每款开发板最多有两个模式。

1. **Debian 最小镜像**，使用 current 内核分支。
2. 根据硬件类型选择第二个镜像。有视频输出的开发板使用桌面镜像，无显示输出的开发板使用最小镜像。

LoongArch 是例外，只使用第一个模式。

???+ tip
    每条模式中的 Debian 和 Ubuntu 代号可以变化，取自最近一次生成 YAML 文件时所用的代号。稳定版本和社区维护开发板所用的代号可能不同。分析此文件时请按实际代号判断。若某块板的推荐镜像突然从网站消失，先检查代号是否匹配。

![标准支持镜像](../images/standard-support-images.png)

### 按硬件划分开发板 { #hardware-based-board-classification }

根据处理器架构和 GPU 能力给开发板分类，以选择桌面环境。

|**类别** | **条件** | **桌面环境（夜间构建或社区构建）**|
|:--|:--|:--|
| **高性能 HDMI** | 支持视频输出且未列入低性能清单的 ARM64 或 x86 开发板 | GNOME |
| **低性能 HDMI** | 32 位 ARM 或列入低性能清单的 SoC | XFCE |
| **无显示输出** | 开发板设置了 `DESKTOP_SUPPORT="no"`（设备清单中的 `BOARD_HAS_VIDEO` 为 false） | 仅命令行 |
| **RISC-V** | `ARCH = riscv64` | XFCE |
| **LoongArch** | `ARCH = loongarch64` | 仅命令行 |

**低性能清单**中的设备使用 XFCE。

- 32 位 ARM（`arm`、`armhf`）
- Allwinner `sun50iw*`、`sun55iw*`，包括 H5、H6、H616 及相关型号
- Amlogic `meson-gxbb`、`meson-gxl`、`meson-g12a`、`meson-g12b`、`meson-sm1`，包括 S905X、S912、S905X2、S922X 和 A311D
- Nuvoton MA35D1
- NXP i.MX93，仅有 2D Vivante GC520L，无可用的 OpenGL
- Nexell S5P6818，Mali-400 仅支持 GLES2，低于 Mutter 要求
- Rockchip RK3328, RK3399, RK3399PRO

`mba62xx-tqma62xx`（TI AM625 / PowerVR AXE-1-16M）单独分类。GNOME 在此板上跨 GPU 共享 EGLImage 时会导致画面停留在 fbcon。同系列配置更高的 `mba67xx-tqma67xx` 不受影响。

其余支持视频输出的开发板归入**高性能**类别，使用 GNOME。

???+ note
    RISC-V 桌面镜像固定使用独立的 Ubuntu 代号，不随通用 Ubuntu 代号变化，因为最新的根文件系统在该架构上偶尔无法使用。应用镜像跳过 `armhf`、`riscv64` 和 `loongarch64`。

### 自动添加的扩展 { #automatic-extensions }

高性能 HDMI 开发板会自动添加 `v4l2loopback-dkms`，以支持 Video4Linux 回环设备。

???+ warning
    过去也会在这里自动添加 `mesa-vpu`。该扩展**已停用**，其职责已移到 `armbian-config` 的 `module_desktops`，扩展也已从构建框架移除。仍引用它的目标文件、脚本或说明已经过时。

系统会**合并**自动添加和手动指定的扩展，保留两者。

### 手动覆盖 { #manual-overrides }

覆盖文件位于 `main` 分支的 [`release-targets/`](https://github.com/armbian/armbian.github.io/tree/main/release-targets) 目录。四份目标清单各有以下两种文件。

| 文件 | 作用 |
|:--|:--|
| `targets-release-<list>.blacklist` | 将指定开发板排除在自动生成范围之外 |
| `targets-release-<list>.manual` | 添加自定义构建目标 |

`<list>` 为 `standard-support`、`apps`、`nightly` 或 `community-maintained`。

另有三个文件用于调整生成器。

- [`targets-extensions.map`](https://github.com/armbian/armbian.github.io/blob/main/release-targets/targets-extensions.map) 为指定开发板添加扩展。
- `targets-extensions.map.blacklist` 从开发板上移除原本会自动添加的扩展。
- `exposed.map.overrides.yaml` 为不适用算法默认规则的开发板或系列覆盖推荐镜像模式，通常用于厂商 BSP。

扩展映射的格式如下。解析器按 `ENABLE_EXTENSIONS` 前的**双冒号**匹配。

```text
BOARD[:branch[:branch...]]::ENABLE_EXTENSIONS="ext1,ext2"
```

分别指定单个分支、多个分支和所有分支的写法如下。

```text
recomputer-rk3576-devkit:vendor::ENABLE_EXTENSIONS="seeed-extension"
khadas-vim1s:legacy:current:edge::ENABLE_EXTENSIONS="image-output-oowow"
khadas-edge2:::ENABLE_EXTENSIONS="image-output-oowow"
```

???+ warning
    缺少字面量 `::ENABLE_EXTENSIONS=` 的行会被直接跳过，且不会产生警告或错误，最终不会添加该扩展。少写一个冒号，或把等号写成 `ENABLE_EXTENSIONS:`，都会使该条目失效。

### 下载页的内核说明 { #kernel-descriptions-for-download-pages }

可以为每个内核分支添加说明。说明由 [generate-build-lists 工作流](https://github.com/armbian/armbian.github.io/blob/main/.github/workflows/generate-build-lists.yaml)生成，并发布到 [`kernel-description.json`](https://github.armbian.com/release-targets/kernel-description.json)。

说明来自 `image-info.json`，按模板分类（current/edge/legacy/vendor/custom），采用与版本相符的命名，并包含针对具体平台的优化细节。

### 测试 { #testing }

构建目标生成器在**拉取请求阶段没有测试**。向 `armbian.github.io` 提交拉取请求时，仅运行开发板资源验证和标签设置。只有生成器下次运行时，才会首次执行对 `generate_targets.py` 的更改。审查时应考虑这一点，运行后也要检查 `data` 分支生成的 YAML。

## 准备发布标准支持镜像 { #prepare-standard-support-images-for-release }

???+ info
    手动执行需要[发布管理员](index.md#release-manager)角色。

手动运行可生成以下镜像。

- 指定设备的一组镜像
- 指定维护者负责的一组镜像
- 全套稳定版本镜像（默认）

**注意事项**

- 此流程准备待发布镜像，发布到下载页还需后续操作。
- 只能生成 [`targets-release-standard-support.yaml`](https://github.armbian.com/release-targets/targets-release-standard-support.yaml) 中定义的镜像。
- 各镜像生成工作流均经过编译，流程大致相同，默认选项各有不同。

### 1. 打开[工作流](https://github.com/armbian/ci/actions/workflows/build-standard-support.yml)并点击运行 { #1-open-the-workflow-and-click }

![运行工作流](../images/run-workflow.png)

### 2. 选择开发板 { #2-select-board }

![标准支持镜像工作流](../images/complete-artifact-matrix-standard-support.png)

**Bump version** 用于提升整个系统的版本号。
**Version override** 用于设置发布所用的版本号。

版本号由目标仓库中的 GitHub Release 决定。稳定构建会复用最新的 `X.Y.Z` 发布版本，除非设置了 `versionOverride`。可用此选项设定初始发布版本或指定其他版本。夜间构建选用最新的 `<base>-trunk.N` 发布版本，并递增 `N`。

### 3. 运行工作流 { #3-run-workflow }

![开始构建](../images/run-worflow-button.png)

**（通常约需 15 分钟。遇到网络问题时可能需要数小时。）**

镜像会放到 [https://fi.mirror.armbian.de/incoming/](https://fi.mirror.armbian.de/incoming/) 中以**你的 GitHub 用户名**命名的目录。确认镜像正常后，通知 [@igorpecovnik](https://github.com/igorpecovnik) 将其移到官方下载页。自动化流程随后会在 15–30 分钟内刷新下载索引。

下载页和 [Armbian 镜像写入工具](https://imager.armbian.com/)共用**同一数据源** [`armbian-images.json`](https://github.armbian.com/armbian-images.json)，该文件随索引刷新而重新生成。镜像出现在下载页后，写入工具也能直接提供，无需再次发布。是否列为*推荐镜像*取决于它是否匹配 [`exposed.map`](#recommended-images) 中的模式。

### 其他选项 { #additional-options }

每个硬件目标会生成多个镜像，并自动归入以下类别。

- 桌面版本
- 服务器和物联网版本
- 专用应用

可自定义以下选项。

- 构建框架分支，可用 `main`（主干）或 `vXX.X`（上个稳定版本）
- Bump version（提升全局版本号）
- Version override（覆盖版本号）
- Board（仅构建指定开发板）
- Maintainer（仅构建指定维护者负责的开发板）

## 准备发布应用镜像（发布管理员） { #prepare-application-images-for-release-release-manager }

手动运行可生成以下镜像。

- 指定设备的一组应用镜像
- 指定维护者负责的一组应用镜像
- 全套应用镜像（默认）

**注意事项**

- **应用镜像在构建成功后 10–15 分钟内发布**。
- 只能生成 [`targets-release-apps.yaml`](https://github.armbian.com/release-targets/targets-release-apps.yaml) 中定义的应用。
- 应用镜像排除 `armhf`、`riscv64` 和 `loongarch64` 开发板。

### 1. 打开应用[工作流](https://github.com/armbian/ci/actions/workflows/build-apps.yml)并点击运行 { #1-open-the-apps-workflow-and-click }

![运行工作流](../images/run-workflow.png)

### 2. 选择应用 { #2-select-application }

![应用镜像工作流](../images/complete-artifact-matrix-standard-support.png)

**Version override** 可让镜像沿用同一版本号，最低须为[上次发布的版本](https://docs.armbian.com/releases/)。

### 3. 运行应用工作流 { #3-run-the-apps-workflow }

![开始构建](../images/run-worflow-button.png)

**（通常约需 15 分钟。遇到网络问题时可能需要数小时。）**

镜像托管于 [https://github.com/armbian/distribution/releases](https://github.com/armbian/distribution/releases)，并一次性发布。工作流成功后，下载页会在 15–30 分钟内刷新。

![专用应用镜像](../images/dedicated-applications.png)

### 其他选项 { #additional-options_1 }

可用选项与标准支持镜像相同，包括构建框架分支、提升版本号、覆盖版本号、开发板和维护者。

## 更新软件包仓库（定时任务或发布管理员） { #repository-update-cronjobrelease-manager }

此流程从 GitHub 上的构建框架 OCI 产物缓存和第三方仓库（Chrome、Chromium、Code、Discord、Thunderbird、Firefox 等）拉取软件包，发布到以下仓库。

- `apt.armbian.com` 仅添加新软件包。
- `beta.armbian.com` 从头重建整个仓库。

构建产物生成完成后会自动运行此流程，发布管理员也可手动启动。

### 输入参数 { #inputs }

| 输入 | 默认值 | 作用 |
|:--|:--|:--|
| `download_external` | true | 镜像第三方软件包。关闭后仅重新发布 Armbian 自有软件包。 |
| `purge_external` | true | 下载前清除旧版第三方软件包。 |

第三方软件包下载任务分成四组，分别按 `index % 4` 筛选矩阵，因为 GitHub 将单个 `strategy.matrix` 限制为最多 256 项。

### 1. 打开软件包仓库[工作流](https://github.com/armbian/armbian.github.io/actions/workflows/infrastructure-repository-update.yml)并点击运行 { #1-open-the-repository-workflow-and-click }

![运行工作流](../images/run-workflow.png)

### 2. 运行软件包仓库工作流 { #2-run-the-repository-workflow }

![开始执行](../images/run-worflow-button.png)

**（约需 60 分钟。）**

### 第三方软件包 { #third-party-packages }

第三方源在 [`armbian/os`](https://github.com/armbian/os) 的 [`external/*.conf`](https://github.com/armbian/os/tree/main/external) 中定义，每个软件包一个文件，由 [Sync 3rd party packages](https://github.com/armbian/armbian.github.io/blob/main/.github/workflows/infrastructure-download-external.yml) 工作流同步。要添加或更新某个软件包，请向该目录提交拉取请求，拉取请求会触发验证工作流。

每个 `.conf` 至少指定上游 `URL`、发行套件的 `KEY`、`METHOD`（Debian 仓库用 `aptly`，GitHub 发布资产用 `gh`，单个 URL 用 `direct`）、目标 `RELEASE` 和 `ARCH` 列表，以及 `GLOB` 过滤器。改名为 `*.conf.disabled` 的文件将被跳过。

## 构建全部产物（定时任务） { #build-all-artifacts-cronjob }

[build-all 工作流](https://github.com/armbian/ci/actions/workflows/build-all.yml)为 [`targets-all-not-eos.yaml`](https://github.com/armbian/ci/blob/main/userpatches/targets-all-not-eos.yaml) 中的每个目标生成产物缓存。工作流每晚每两小时运行一次，并在 08:00 和 14:00 UTC 各运行一次，也可手动运行。

此流程会预先填充镜像构建所用的缓存。镜像工作流会在同一次执行中补建所缺产物，因此缓存为空只会延长构建时间。

配套的 [build-all-stable 工作流](https://github.com/armbian/ci/actions/workflows/build-all-stable.yml)每周一 18:00 UTC 重新构建稳定分支，并自动递增修订版本号。

## 构建滚动发布镜像（定时任务） { #build-rolling-release-images-cronjob }

[build-nightly 工作流](https://github.com/armbian/ci/actions/workflows/build-nightly.yml)每天 02:30 UTC 为 [`targets-release-nightly.yaml`](https://github.armbian.com/release-targets/targets-release-nightly.yaml) 里的目标生成夜间构建（滚动发布）镜像，也可手动运行。

构建成功后，下载页会[自动刷新](https://github.com/armbian/armbian.github.io/actions/workflows/data-update-download-index.yml)。

![滚动发布镜像](../images/rolling-releases.png)

## 构建社区维护镜像（定时任务） { #build-community-maintained-images-cronjob }

[build-community 工作流](https://github.com/armbian/ci/actions/workflows/build-community.yml)每周四 23:00 UTC 为 [`targets-release-community-maintained.yaml`](https://github.armbian.com/release-targets/targets-release-community-maintained.yaml) 中的 CSC/TVB 开发板构建镜像。文件名带有 `community_` 前缀。

## 构建拉取请求的产物（管理员或拉取请求） { #build-artifacts-for-a-pull-request-adminpr }

此流程构建拉取请求中代码的产物。将拉取请求加上 **Build** 标签时会触发，需要管理员权限。
