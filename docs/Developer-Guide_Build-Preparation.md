# Armbian 构建框架快速入门指南

## 要求

- x86_64 / aarch64 / riscv64 机器
- 至少 8GB（非 [BTF](https://docs.kernel.org/bpf/btf.html) 构建需要更少）内存和约 50GB 磁盘空间，用于 VM、容器或裸机安装
- **Armbian / Ubuntu Noble 24.04.x** 用于原生构建，或任何支持 Docker 的 Linux 用于容器化
- **Windows 10/11 带 WSL2 子系统**运行 Armbian / Ubuntu Noble 24.04.x
- 超级用户权限（配置的 sudo 或 root 访问权限）。
- 确保您的系统是最新的！过时的 Docker 二进制文件，例如，可能会导致问题


## 克隆仓库

```bash
git clone https://github.com/armbian/build
cd build  
```
!!! note
    - 确保构建脚本的完整路径**不包含空格**
    - 对于稳定分支，使用最后一个点发布 `--branch=v24.11`


    ``` mermaid
    gitGraph
       commit
       commit
       checkout main
       commit id: "v24.08" tag: "v24.08"
       branch v24.08
       commit
       commit
       commit
       commit
       checkout main
       commit id: "v24.11" tag: "v24.11"
       branch v24.11
       commit
       commit
       commit
       commit
       checkout main
       commit
       commit
       commit
       commit
       commit
       commit
       commit id: "main" type: REVERSE tag: "Trunk"
    ```


## 交互式

运行框架：

```bash
./compile.sh
```

??? info "视频"
    <iframe width="939" height="529" src="https://www.youtube.com/embed/kQcEFsXEJEE" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>


## CLI

```bash
./compile.sh [command] [switch...] [config...]
```

!!! tip "故障排除：'unknown terminal type' 错误"
    运行脚本时，特别是从现代终端模拟器（如 Ghostty、Kitty、WezTerm）运行时，您可能会遇到如下错误

    'xterm-ghostty': unknown terminal type

    **快速解决方法：** 您可以在运行脚本之前强制使用更常见的终端类型：
    ```bash
    env TERM=xterm-256color ./compile.sh
    ```

只能指定一个命令。

开关是构建框架本身使用的参数设置
（例如 `DEBUG=yes`）或特定命令。

配置文件是按指定顺序
加载的 bash shell 脚本。它们主要用于设置开关，但也可能设置钩子
函数。它们必须位于 `userpatches` 目录中，并且必须
命名为 `config-${arg}.conf` 或 `config-${arg}.conf.sh`（其中 `${arg}` 是
命令行参数）：两者之一，但不能同时存在。

命令行上设置的开关会覆盖配置文件中的设置，
无论它们在命令行上出现的顺序如何。

构建[命令](Developer-Guide_Build-Commands.md)和[开关](Developer-Guide_Build-Switches.md)的完整列表

示例：

```bash
./compile.sh build \
BOARD=uefi-x86 \
BRANCH=current \
BUILD_DESKTOP=yes \
BUILD_MINIMAL=no \
DESKTOP_APPGROUPS_SELECTED='browsers chat desktop_tools' \
DESKTOP_ENVIRONMENT=gnome \
DESKTOP_ENVIRONMENT_CONFIG_NAME=config_base \
KERNEL_CONFIGURE=no \
RELEASE=noble
```

或者，使用配置文件 `userpatches/config-myboard.conf`
设置所有这些开关：

```bash
./compile.sh build \
myboard
```

!!! question "解释？"

    此命令将为基于 Intel 的硬件（**uefi-x86**）生成基于 **Ubuntu 24.04 Noble** 的 **Gnome 桌面**环境镜像。除了裸桌面外，它还将包含来自 **browsers** 和 **desktop_tool** 部分的软件包，并将使用来自 **current kernel** 分支的未更改内核。


## 日志记录


日志写入 **output/logs**。旧日志（除当前构建外的所有日志）
被压缩并移动到 **output/logs/archive**。

日志格式为：

- ANSI - 带有用于颜色编码的 ANSI 转义符的文本 - \*.log.ans
- ASCII（如果可用 ansi2txt）- 不带颜色编码转义符的文本 - \*.log
- Markdown 摘要 - \*.md
- Raw（如果 RAW_LOG=yes）- 包含所有原始日志的 tar 文件 - \*.raw.tar

要获得更详细的日志，请设置开关 'DEBUG=yes'。

## GitHub Actions

如果您没有合适的设备自行构建镜像，可以使用我们的 [GitHub Action](https://github.com/marketplace/actions/rebuild-armbian)。
