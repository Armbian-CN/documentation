# 欢迎使用 Armbian 构建框架文档！

概述：

### (ANSI) 日志记录

日志输出存储在 `output/logs` 中，并以几种不同的格式提供。ANSI 颜色编码应用于屏幕和日志文件本身。  
_请_添加 `SHARE_LOG=yes` 以自动将日志上传到我们的粘贴服务，并在报告问题时向我们提供给定的 url。  
这将允许我们在 Web 浏览器中检查日志并保持正确的格式。

## 命令行语法已更改

通用 CLI 语法：`./compile.sh PARAM=value OTHER_PARAM=other_value [<configfile> <configfile> ...] [<command>]`

- 其中 `command` 如果未指定，默认为 `build`；也可以是 `kernel-config` 或 `u-boot` 等...
- 配置文件名称_不得_与可能的 `<command>` 同名（系统会检查并在这种情况下报错）
- 另外：不再有 `default` 配置 -- 您必须明确指定
- 另外：不再有 `docker` 配置 -- Docker 现在完全自动管理。如果您有一个，系统会报错。
- 像 `PARAM=value`、`<configfile>` 或 `<command>` 这样的参数可以按_任何顺序_应用。

## 不再有 `config-default.conf`，配置文件名称需要在命令行中指定

- 不再自动加载"default"配置。默认配置导致不可重现的失败构建，并且是混乱的根源。
- 配置仍然放在同一位置，`userpatches/config-xyz.conf` -- 但必须向构建系统提供名称，
  例如 `./compile.sh BOARD=xxx xyz`；否则工作方式相同。

## 工件、缓存，什么...？

`armbian/build` 系统目前正在进行重构以改进其结构。以前，构建系统
是一个单一的、非常复杂的 bash 脚本，它将 `.deb` 软件包的构建与镜像的创建混合在一起。

这被重新设计为 `1-to-N` 镜像到工件的依赖树；某个镜像构建将依赖于 N 个可能的
"工件"。工件是 `.deb` 软件包、多个 `.deb` 软件包的 `.tar` 或 `rootfs.tar.zstd`。每个
工件可以单独构建，并且具有特定的名称和_版本_。

每个工件现在也**默认缓存**，使用 ghcr.io（GitHub 容器注册表）的 OCI 存储。为了实现
_一致的缓存_，每个工件都会生成一个版本，该版本包括其组成文件、变量、
补丁、钩子、外部 git SHA1 引用等的_哈希_。这样，我们可以一致地检查远程 OCI 缓存以查找先前构建的
工件，并可能让镜像构建者不必构建重型软件包就能生成镜像。

### 关于工件和缓存的 TL;DR：

- `KERNEL_ONLY=yes` 和 `KERNEL_ONLY=no` 已弃用。请改用 `kernel` CLI 命令。
- `ARTIFACT_IGNORE_CACHE=yes` 可以帮助解决误报。请同时报告问题，并提供完整的日志文件。

## 自动 Docker/sudo 启动器

- `compile.sh` 如果检测到 Docker 已安装并正在运行，将优先使用 Docker。
    - 这处理 macOS/Darwin 下的 Docker Desktop 和 Rancher Desktop（在 Docker 仿真模式下），包括 Apple
      M1/M2。
    - 您**不需要，实际上也不能有旧的 docker 配置文件**。
- 如果未安装 Docker，它将尝试使用 `sudo` 以 root 身份运行构建。
- 如果您直接以 root 身份运行，它会发出警告并要求在没有 `sudo` 的情况下运行。

## 内核 Git 树：shallow 与 full

在构建期间，根据命中的本地或远程缓存，可能需要从头构建 Linux 内核。

内核的 git 仓库非常大。大多数构建系统都直接从上游 git 服务器获取"shallow"树，
以节省带宽。不幸的是，这会在 git 服务器上产生巨大的额外 CPU 负载。为了避免这个问题，
Armbian 在 ghcr.io OCI 仓库中生成每日自动化的 git 树导出缓存，并且仅使用 `git fetch` 来
从上游 git 服务器更新相对较小的新更改。

有两种类型的缓存内核 git 树：

- `full` 是完整的 git 树，包括 Torvald 的所有 `master` 和所有当前支持的 `stable`
  分支。
    - `full` 是非常大的下载，需要大量磁盘空间。
    - `full` 随着时间的推移更有用，并且在同一台机器上构建多个不同内核时，例如 CI
      服务器或开发人员工作站。
- `shallow` 是特定 `stable` 分支的浅树
    - `shallow` 是更小的下载，需要更少的磁盘空间
    - `shallow` 适用于受限设备，如将构建单个内核的 SBC

**TL;DR：** `KERNEL_GIT=full` 或 `KERNEL_GIT=shallow` 或让系统为您决定。

## 考虑在克隆仓库之前先 fork

在克隆仓库之前，请考虑先 fork 它。这将允许您进行更改并提交拉取请求。
您需要一个 GitHub 账户才能执行此操作；
有关更多信息，请参阅 [GitHub 文档](https://docs.github.com/en/github/getting-started-with-github/fork-a-repo)。
如果您 fork，请确保通过 rebase 您的 fork 来保持您的 fork 与主仓库同步。

## 仍然存在一些真正令人困惑的东西

这（到目前为止）不是一个完整的列表：

- wifi/其他内核驱动程序仍在使用 pre-armbian-next 代码，并且很难使用。不仅是
  内容一团糟，整个工作方式导致越来越多的复合工作。更糟糕的是，系列
  补丁有时需要修补驱动程序代码，导致开发人员的悲伤循环。我们仍在制定
  计划来完全替换它，以免我们大多数人发疯。
- 尽管"聚合"已在 Python 中重写，但它仍然主要使用传统原则，通过扫描
  目录和文件以非常复杂且容易出错的方式。这是许多错误和混乱的根源。我们计划
  最终用纯扩展替换它。
- 我们为 5.10+ 提供了大部分可用的内核头文件（linux-headers pkg），包括一些供应商内核

## 同一板卡的多个 u-boot

我们可以使用 `UBOOT_TARGET_MAP` 构建 u-boot 两次。我在 https://github.com/armbian/build/blob/main/config/boards/odroidhc4.conf#L15-L20 中做的一些示例可能会有所帮助。


