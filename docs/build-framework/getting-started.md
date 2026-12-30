---
seo_title: "Armbian 构建主机要求与设置"
description: "了解 Armbian 镜像构建所需的硬件，以及如何在 Debian 13 Trixie 或 Docker 环境中设置主机并克隆构建仓库。"
---

# 构建入门指南 { #getting-started }

## 环境要求 { #requirements }

- x86_64、aarch64 或 riscv64 主机。
- 虚拟机、容器或物理机至少配备 8 GB 内存和约 50 GB 磁盘空间。不使用 [BTF](https://docs.kernel.org/bpf/btf.html) 的构建可使用更少内存。
- 在 **Armbian 或 Debian 13（Trixie）** 上原生构建，或使用任一可运行 Docker 的 Linux 系统进行容器构建。
- Windows 10 或 11 可使用 **WSL2**，在其中运行 Armbian 或 Debian 13（Trixie）。
- 需具备管理员权限，也就是配置好 `sudo` 或能够使用 root。
- 保持主机系统和依赖处于较新版本。过旧的 Docker 程序可能导致构建失败。


## 安装 Docker { #install-docker }

构建默认在容器中运行，`./compile.sh` 会在 Docker 容器内重新启动，因此主机上需要安装可用的 Docker。

如果主机运行 **Armbian**，在 `armbian-config` 中依次选择「软件应用」「容器」「Docker」，参见 [Docker 文档](/software/docker/)。

在其他 Debian 或 Ubuntu 主机上（包括 WSL2），运行：

```bash
sudo apt install -y docker.io docker-buildx
```

也可以参照 [Docker 官方安装指南](https://docs.docker.com/engine/install/)。


## 克隆仓库 { #clone-repository }

```bash
git clone https://github.com/armbian/build
cd build
```
!!! note
    - 确保构建脚本的**完整路径不含空格**。
    - 如果要构建某个稳定版，克隆时可用 `--branch` 选择对应版本的引用，例如 `--branch=v24.11`。


## 安装构建主机依赖 { #install-host-requirements }

原生构建前，请安装一次主机依赖：

```bash
./compile.sh requirements
```


## 交互模式 { #interactive }

运行构建框架：

```bash
./compile.sh
```

??? info "视频"
    <iframe width="939" height="529" src="https://www.youtube.com/embed/kQcEFsXEJEE" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>


## 命令行模式 { #cli }

```bash
./compile.sh [command] [switch...] [config...]
```

!!! tip "排查 unknown terminal type 错误"
    从 Ghostty、Kitty 或 WezTerm 等较新的终端模拟器运行脚本时，可能遇到以下错误：

    'xterm-ghostty': unknown terminal type

    **临时解决办法：**运行脚本前，可以先指定一种更常见的终端类型：
    ```bash
    env TERM=xterm-256color ./compile.sh
    ```

一次只能指定一个构建命令。

构建选项是提供给框架或指定命令的参数，例如 `DEBUG=yes`。

配置文件是 Bash 脚本，按指定顺序载入，通常用于设置构建选项，也可定义钩子函数。配置文件必须放在 `userpatches` 目录，文件名为 `config-${arg}.conf` 或 `config-${arg}.conf.sh`，其中 `${arg}` 是命令行参数。同一个配置名只能使用其中一种后缀。

命令行设置优先于配置文件中的设置，与参数在命令行中的先后顺序无关。

完整列表见[构建命令](/build-framework/commands/)和[构建选项](/build-framework/switches/)。

示例：

```bash
./compile.sh build \
BOARD=uefi-x86 \
BRANCH=current \
BUILD_DESKTOP=yes \
BUILD_MINIMAL=no \
DESKTOP_ENVIRONMENT=gnome \
DESKTOP_TIER=full \
KERNEL_CONFIGURE=no \
RELEASE=resolute
```

也可以使用 `userpatches/config-myboard.conf` 设置同一组选项：

```bash
./compile.sh build \
myboard
```

!!! question "这条命令会生成什么？"

    这条命令会为基于 Intel 的硬件（**uefi-x86**）生成一个 **Ubuntu 26.04 Resolute** 的 **GNOME 桌面镜像**。桌面选择 **full** 档位，包含桌面和随附的应用程序。内核使用 **current** 分支，保持默认配置。


## 构建日志 { #logging }


日志写入 **output/logs**。除当前构建外，较早的日志会压缩并移动到 **output/logs/archive**。

日志格式包括：

- ANSI：带颜色控制序列的文本，文件名匹配 \*.log.ans。
- ASCII：使用 `ansi2txt` 生成不含颜色控制序列的文本，文件名匹配 \*.log。
- Markdown 摘要：\*.md。
- 原始日志：设置 `RAW_LOG=yes` 后生成含全部原始日志的归档，文件名匹配 \*.raw.tar。

设置 `DEBUG=yes` 可记录更详细的日志。

求助时可以设置 `SHARE_LOG=yes` 上传构建日志。构建框架会把日志上传到 Armbian 的粘贴服务 `paste.armbian.com`，并输出可用于论坛或问题报告的链接：

```bash
./compile.sh build BOARD=uefi-x86 BRANCH=current SHARE_LOG=yes
```

## GitHub Actions

如果没有合适的硬件自行构建镜像，可使用 [Armbian 的 GitHub Action](https://github.com/marketplace/actions/rebuild-armbian)。

### 最小工作流示例 { #minimal-workflow-example }

在仓库中创建 `.github/workflows/build.yml`：

```yaml
name: Build Armbian Image
on:
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-latest # ubuntu-24.04-arm, ubuntu-24.04-riscv
    steps:
      - uses: armbian/build@main
        with:
          armbian_token: ${{ secrets.GITHUB_TOKEN }}
          armbian_board: "uefi-x86" # orangepi5 bananapif3
          armbian_release: "noble" # trixie
          armbian_target: "build"
          armbian_ui: "minimal" # server xfce
          armbian_runner_clean: "yes" # recommended for Github runners
```

此 Action 会构建镜像，在仓库中创建 GitHub Release，并上传产物。

### 输入参数参考 { #inputs-reference }

| 输入参数 | 必填 | 默认值 | 说明 |
|---|---|---|---|
| `armbian_token` | **是** | — | GitHub 访问令牌（`GITHUB_TOKEN` 或 PAT） |
| `armbian_board` | 否 | `uefi-x86` | 硬件平台，例如 `orangepi5` 或 `rock-5b` |
| `armbian_target` | 否 | `kernel` | 构建目标：`kernel` 或 `build`（完整镜像） |
| `armbian_branch` | 否 | `main` | Armbian 构建框架分支 |
| `armbian_kernel_branch` | 否 | `current` | 内核分支，例如 `current` 或 `edge` |
| `armbian_release` | 否 | `noble` | 用户空间发行版代号，例如 `noble`、`bookworm` 或 `trixie` |
| `armbian_ui` | 否 | `minimal` | `minimal`、`server` 或桌面环境名称，例如 `xfce` 或 `gnome` |
| `armbian_version` | 否 | 自动 | 覆盖版本号；未设置时依据 `stable.json` 自动增加补丁版本号 |
| `armbian_compress` | 否 | `sha,img,xz` | 输出格式与压缩方式 |
| `armbian_extensions` | 否 | — | 要启用的构建扩展，多个扩展用逗号分隔 |
| `armbian_pgp_key` | 否 | — | 镜像签名的 GPG 私钥，应存为 GitHub Secret |
| `armbian_pgp_password` | 否 | — | GPG 密钥口令，应存为 GitHub Secret |
| `armbian_release_title` | 否 | `Armbian image` | GitHub Release 标题 |
| `armbian_release_body` | 否 | 构建工具链接 | GitHub Release 正文 |
| `armbian_release_tag` | 否 | 自动 | GitHub Release 标签，默认采用计算得出的版本号 |
| `armbian_release_prerelease` | 否 | `false` | 发布为预发行版本，适用于矩阵构建，可稍后转为正式版 |
| `armbian_download_base_url` | 否 | `https://dl.armbian.com` | 镜像发布的基础 URL，用于生成产物清单的 URL |
| `armbian_download_repository` | 否 | `archive` | `<base>/<board>/<repo>/` 中的仓库路径段，设为空字符串可省略该段 |
| `armbian_index_url` | 否 | `https://github.armbian.com/armbian-images.json` | 用来补充条目信息的 `armbian-images.json`，设为空字符串可跳过此步骤 |
| `armbian_artifacts` | 否 | `build/output/images/` | 要上传的构建产物路径 |
| `armbian_runner_clean` | 否 | — | 设置为任意非空值，可释放 GitHub 托管运行器的磁盘空间 |

### 自定义构建 { #customisation }

如果仓库中已有 `userpatches/`，工作流会自动将其合并到构建框架。你可以直接添加自定义内核配置、补丁或覆盖文件，无需派生构建仓库。

---

**上一篇：** [构建框架概览](index.md)

**下一篇：** [构建命令](commands/index.md)

参考资料：[构建命令](commands/index.md)、[构建选项](switches/index.md)、[用户配置](user-configurations.md)、[开发板配置](board-configuration.md)和[扩展](extensions/index.md)。
