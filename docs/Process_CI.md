# 面向开发者和维护者的自动化

用于生成发布镜像的核心自动化位于 <https://github.com/armbian/os>


## 准备构建列表


### 推荐镜像

下载页面上的推荐镜像通过正则表达式映射文件 <https://github.com/armbian/os/blob/main/exposed.map> 定义（对于更改，请向此文件发送 PR）

示例：

```
bananapim7/archive/Armbian_[0-9].*Bananapim7_noble_vendor_[0-9]*.[0-9]*.[0-9]*_gnome-kisak_desktop.img.xz
bananapim7/archive/Armbian_[0-9].*Bananapim7_bookworm_vendor_[0-9]*.[0-9]*.[0-9]*_minimal.img.xz
```

![Standard support images](images/standard-support-images.png)

### 构建模板

它们定义了我们要构建的镜像类型 - 针对某个部分或特定板卡：

``` yaml
userpatches/targets-release-apps.template
userpatches/targets-release-community-maintained.template
userpatches/targets-release-nightly.template
userpatches/targets-release-standard-support.template
```

从这些模板中，我们[自动生成](https://github.com/armbian/os/blob/main/.github/workflows/recreate-matrix.yml#L147-L438) YAML 文件，这些文件作为输入传递给构建矩阵。请确保检查生成的 YAML 文件，看它们是否具有所需的构建目标和正确的扩展。

### 分组逻辑

板卡自动分为多个部分，每个部分附加到某个构建场景（最小 Debian 镜像、带 KDE 的 Ubuntu 测试版等），这在模板中定义。

部分 | 条件 |
|:--|:--|
| standard-support-slow-hdmi | HAS_VIDEO_OUTPUT = yes AND ARCH = armhf | 
| standard-support-fast-hdmi | HAS_VIDEO_OUTPUT = yes AND ARCH = arm64|amd64 |
| standard-support-headless | HAS_VIDEO_OUTPUT = no | 
| standard-support-riscv64 | ARCH = riscv64 | 

示例：如果您想要没有桌面的自动化镜像，请在板卡配置文件中添加 `HAS_VIDEO_OUTPUT=no`。自动化将只构建两个 CLI 镜像，Ubuntu server 和 Debian minimal。这适用于很可能无头使用的硬件。

### 黑名单

自动生成会排除黑名单上的板卡：

``` yaml
userpatches/targets-automation.blacklist
userpatches/targets-automation-nightly.blacklist
```

如果我们对自动化结果不满意并想在模板中定义构建目标，我们会这样做。

### 扩展

每个板卡变体可以有额外的扩展，它们在此文件中定义：

```
userpatches/targets-extensions.map
```

示例：

```
khadas-edge2,legacy:vendor:,ENABLE_EXTENSIONS="image-output-oowow,v4l2loopback-dkms,mesa-vpu"
```
### 下载页面的内核描述？

每个内核分支可以包含可选描述，存储在 [`kernel-description.json`](https://github.com/armbian/os/blob/main/kernel-description.json) 中。

### 测试

不幸的是，这部分在 PR 阶段没有测试。

## 准备标准支持镜像用于发布

???+ Info
    手动执行权限与[发布管理员角色](/Process_Contribute/#release-manager)绑定。

[![Build Standard Support Images](https://github.com/armbian/os/actions/workflows/complete-artifact-matrix-standard-support.yml/badge.svg)](https://github.com/armbian/os/actions/workflows/complete-artifact-matrix-standard-support.yml)

此构建工作流在制作以下内容时手动执行：

- 特定设备的一组镜像
- 特定维护者的一组镜像
- 完整的稳定发布镜像集（默认）

**注意事项**：

- 此过程准备用于发布的镜像，但不会将它们推送到下载页面
- 您只能生成在 [targets-release-standard-support.yaml](https://github.com/armbian/os/blob/main/userpatches/targets-release-standard-support.yaml) 构建列表中定义的镜像！
- 镜像生成工作流是编译的，几乎相同，只是默认值不同

### 1. 打开 [workflow](https://github.com/armbian/os/actions/workflows/complete-artifact-matrix-standard-support.yml) 并点击

![Run Workflow](images/run-workflow.png)

### 2. 选择板卡

![Workflow](images/complete-artifact-matrix-standard-support.png)

**Bump version**：如果您想触发系统范围的版本更新，请选择。
**Version override**：设置您要发布镜像的版本。

镜像版本存储在 JSON 文件中：
- https://github.com/armbian/os/blob/main/stable.json
- https://github.com/armbian/os/blob/main/nightly.json

### 3. 运行工作流

![Build](images/run-worflow-button.png)

**（工作流大约需要 15 分钟完成。如果出现网络问题，也可能需要数小时）**

生成的镜像上传到传入文件夹 [https://rsync.armbian.com/incoming/](https://rsync.armbian.com/incoming/) 下的**您的 GitHub 用户名**，一旦确认它们可以正常工作，请通知 [@igorpecovnik](https://github.com/igorpecovnik) 将它们移动到官方下载页面。一旦镜像移动到[主下载部分](https://www.armbian.com/download/)，自动化会在 15-30 分钟内刷新下载页面索引。

### 其他选项

生成在 [targets-release-standard-support.yaml](https://github.com/armbian/os/blob/main/userpatches/targets-release-standard-support.yaml) 中定义的稳定镜像。



我们为每个下载/硬件目标生成多个镜像。它们按部分自动排序：

- 桌面发布
- 服务器和 IOT 发布
- 专用应用程序

镜像生成可以自定义：

- Framework build branch
  - main（从 trunk 制作镜像）
  - vXX.X（之前的稳定发布）
- Bump Version（系统范围的版本更新）
- Version override（如果您不想使用最新版本）
- Board（仅为一块板卡制作镜像）
- Maintainer（为选定的维护者制作镜像）

## 准备应用程序镜像用于发布（发布管理员）

[![Build Dedicated Application Images](https://github.com/armbian/os/actions/workflows/complete-artifact-matrix-apps.yml/badge.svg)](https://github.com/armbian/os/actions/workflows/complete-artifact-matrix-apps.yml)

此构建工作流在制作以下内容时手动执行：

- 特定设备的一组应用程序镜像
- 特定维护者的一组应用程序镜像
- 完整的应用程序镜像集（默认）

**注意事项**：

- **应用程序镜像在构建成功完成后 10-15 分钟发布**
- 您只能为在 [targets-release-apps.yaml](https://github.com/armbian/os/blob/main/userpatches/targets-release-apps.yaml) 构建列表中定义的应用程序生成镜像！
- 镜像生成工作流是编译的，几乎相同，只是默认值不同

### 1. 打开 [workflow](https://github.com/armbian/os/actions/workflows/complete-artifact-matrix-apps.yml) 并点击

![Run Workflow](images/run-workflow.png)

### 2. 选择板卡

![Workflow](images/complete-artifact-matrix-standard-support.png)

**Version override**：如果您想将它们保持在相同版本下，但不低于[最后发布的版本](https://docs.armbian.com/Release_Changelog/#changelog)，请使用此功能。

### 3. 运行工作流

![Build](images/run-worflow-button.png)

**（工作流大约需要 15 分钟完成。如果出现网络问题，也可能需要数小时）**

生成的镜像托管在 GitHub [https://github.com/armbian/distribution/releases](https://github.com/armbian/distribution/releases) 上，并立即发布。如果工作流成功完成，自动化会在 15-30 分钟内刷新下载页面。

![Dedicated Application Images](images/dedicated-applications.png)

### 其他选项

生成在 [targets-release-apps.yaml](https://github.com/armbian/os/blob/main/userpatches/targets-release-apps.yaml) 中定义的专用应用程序镜像。此文件从 [targets-release-apps.template](https://github.com/armbian/os/blob/main/userpatches/targets-release-apps.template) [自动生成](https://github.com/armbian/os/blob/main/.github/workflows/recreate-matrix.yml#L147-L438)。（您总是编辑模板）

镜像生成可以自定义：

- framework build branch
  - main（从 trunk 制作镜像）
  - vXX.X（之前的稳定发布）
- Bump Version（系统范围的版本更新）
- Version override（如果您不想使用最新版本）
- board（仅为一块板卡制作镜像）
- maintainer（为选定的维护者制作镜像）

## 仓库更新（cronjob/发布管理员）

这从位于 GitHub 的构建框架 OCI 缓存和[各种第三方仓库](https://github.com/armbian/os/wiki/Import-3rd-party-packages)（如 Chrome、Chromium、Code、Discord、（最新）ZFS、Thunderbird、Zoom 等）拉取软件包，并将它们推送到：

- `apt.armbian.com`（仅添加新软件包）
- `beta.armbian.com`（从头重新创建整个仓库）

### 1. 打开 [workflow](https://github.com/armbian/os/actions/workflows/repository-update.yml) 并点击

![Run Workflow](images/run-workflow.png)

当工件生成完成时，操作会自动执行。或手动执行。

### 2. 包含[来自生成镜像的工件](https://netcup.armbian.com/partial/)

当
- [ ] 将 https://netcup.armbian.com/partial/ 添加到稳定仓库
      
被选中时。

### 3. 运行工作流

![Build](images/run-worflow-button.png)

**（工作流大约需要 60 分钟完成）**

## 构建所有工件（cronjob）

[![Build All Artifacts](https://github.com/armbian/os/actions/workflows/complete-artifact-matrix-all.yml/badge.svg)](https://github.com/armbian/os/actions/workflows/complete-artifact-matrix-all.yml)

为 [targets-all-not-eos.yaml](https://github.com/armbian/os/blob/main/userpatches/targets-all-not-eos.yaml) 中定义的目标生成所有构建工件缓存。此构建作业**每 8 小时**运行一次，也可以在需要时手动运行。

此构建作业**需要成功完成**才能继续生成任何 OS 镜像！

## 构建滚动发布镜像（cronjob）

[![Build Nightly Images](https://github.com/armbian/os/actions/workflows/complete-artifact-matrix-nightly.yml/badge.svg)](https://github.com/armbian/os/actions/workflows/complete-artifact-matrix-nightly.yml)

生成在 [targets-release-nightly.yaml](https://github.com/armbian/os/blob/main/userpatches/targets-release-nightly.yaml) 中定义的所有夜间（滚动发布）镜像。此文件从 [targets-release-nightly.template](https://github.com/armbian/os/blob/main/userpatches/targets-release-nightly.template) [自动生成](https://github.com/armbian/os/blob/main/.github/workflows/recreate-matrix.yml#L147-L438)。

此构建作业每天 UTC 时间上午 9 点运行，也可以在需要时手动运行。构建成功后，下载页面会[自动](https://github.com/armbian/os/actions/workflows/webindex-update.yml)刷新。

![Build](images/rolling-releases.png)

## Watchdog（cronjob）

每 15 分钟运行一次，并在最终放弃之前重新触发[失败的构建](https://github.com/armbian/os/blob/main/.github/workflows/watchdog.yml#L26)六（6）次。这解决了在不同硬件上构建许多工件时的各种不稳定性：

- 网络超时
- 工件下载失败
- 循环设备分配失败
- 运行器空间不足

## 硬件设备上的冒烟测试（发布管理员）

冒烟测试是初步测试，用于揭示足以拒绝预期软件发布的简单故障。我们的测试用例由三个步骤构成：

![Smoke](images/smoke-tests.png)

- 为测试设备供电，从多个网络交换机、电源和数十个硬件平台保持一致
- 并行运行升级、重启、仓库切换、重启等测试
- 将测试报告作为构建工件上传，然后关闭设备电源。

## 自动 Pull Requests 标签器（PR）

[![Automatic Labeler](https://github.com/armbian/build/actions/workflows/labeler.yml/badge.svg)](https://github.com/armbian/build/actions/workflows/labeler.yml)

根据正在更改的文件路径自动标记新的 pull request。配置文件可以在以下位置找到：

        .github/labeler.yml

## 完整发行版测试构建（cronjob/发布管理员）

[![Build Nightly Images](https://github.com/armbian/os/actions/workflows/full-distro-build-and-test.yml/badge.svg)](https://github.com/armbian/os/actions/workflows/full-distro-build-and-test.yml)

为 x86 架构生成所有支持的构建组合（最小、cli、桌面），以检查包级别更改的不一致性和依赖关系。

选项：

- Framework build branch
  - **main**
  - testing_branch（字符串）

## 构建所有工件（admin/PR）

在 Pull Requests 代码处生成工件。当 Pull Request 的标签设置为 "Build" 时，构建开始。需要管理员权限。

## Shell 脚本的 Lint（PR）

[![Lint On Shell Scripts](https://github.com/armbian/build/actions/workflows/pr-lint-scripts.yml/badge.svg)](https://github.com/armbian/build/actions/workflows/pr-lint-scripts.yml)

![Lint](images/linterror.png)

在更改的 shell 脚本上运行 [ShellCheck](https://github.com/koalaman/shellcheck) 并报告其中的问题。Linting 在 pull requests 上自动运行。

## 更新构建脚本中的工具（cronjob/admin）

[![Update Tools in Scripts](https://github.com/armbian/build/actions/workflows/update-tools.yml/badge.svg)](https://github.com/armbian/build/actions/workflows/update-tools.yml)

我们的一些脚本从仓库下载工具。这些无法由 Dependabot 更新，因此此工作流是一个自创建的 Dependabot，用于更新这些工具的版本以保持最新。此工作流仅在版本实际更新时创建 PR。要添加新工具，只需通过填写所有变量将其添加到[脚本中](https://github.com/armbian/build/blob/main/.github/workflows/update-tools.yml)的矩阵中。

## Scorecards 安全扫描（PR）

[![Scorecards Security Scan](https://github.com/armbian/build/actions/workflows/scorecard.yml/badge.svg)](https://github.com/armbian/build/actions/workflows/scorecard.yml)

[Scorecards](https://github.com/ossf/scorecard#what-is-scorecards) 是一个自动化工具，用于评估与软件安全相关的许多重要启发式（"检查"），并为每个检查分配 0-10 的分数。您可以使用这些分数来了解需要改进的特定领域，以加强项目的安全态势。您还可以评估依赖项引入的风险，并就接受这些风险、评估替代解决方案或与维护者合作进行改进做出明智的决定。

## 内核加固分析（PR）

[![Kernel Hardening Analysis](https://github.com/armbian/build/actions/workflows/pr-kernel-security-analysis.yml/badge.svg)](https://github.com/armbian/build/actions/workflows/pr-kernel-security-analysis.yml)

此[分析](https://github.com/a13xp0p0v/kconfig-hardened-check/blob/master/README.md)检查内核配置，如果更改则运行。Linux 内核有很多安全加固选项。其中许多选项在主要发行版中未启用。我们必须自己启用这些选项，以使我们的系统更加安全。
