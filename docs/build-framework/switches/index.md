---
seo_title: "Armbian 构建选项参考"
description: "按构建目标、镜像、内核、文件系统和主机等用途查阅 Armbian 构建框架的 compile.sh 可选参数。"
---

# 构建选项 { #build-switches }

构建选项是传给 `./compile.sh` 的可选参数，也可以写在[构建配置文件](/build-framework/getting-started/#cli)中。它们控制构建的目标和执行方式。各选项的默认值见对应条目。

```bash
./compile.sh PARAM=value OTHER_PARAM=value [<configfile> ...] [<command>]
```

!!! info "构建选项与开发板配置"
    构建选项对**单次构建**生效。描述**开发板**名称、系列、引导加载程序和内核目标的变量位于对应板型的 `.conf` 文件中，参见[开发板配置](/build-framework/board-configuration/)。`BOARD` 用于选择这份配置，例如 `BOARD=bananapim5` 会加载 `config/boards/bananapim5.conf`。

按选项的用途查阅：

| 页面 | 用途 |
|---|---|
| [构建目标](target.md) | 选择开发板、内核分支和发行版 |
| [镜像类型](image-type.md) | 选择精简版或桌面版镜像，以及桌面环境 |
| [镜像内容](image-contents.md) | 配置镜像中的软件包、固件、网络和首次启动行为 |
| [品牌定制](branding.md) | 设置厂商和系统标识，包括名称、地址、标志、登录提示颜色和维护者 |
| [内核](kernel-uboot.md) | 设置内核源码、配置、编译器和引导加载程序 |
| [文件系统](filesystem.md) | 配置根文件系统、分区、卷标、大小和压缩 |
| [构建主机](host-docker.md) | 配置构建主机和 Docker 构建容器 |
| [镜像站与代理](proxies-mirrors.md) | 设置 HTTP 代理、下载镜像站和 Git 代理 |
| [APT 缓存](apt-cache.md) | 配置 apt-cacher-ng 和本地 `.deb` 软件包缓存 |
| [性能](performance.md) | 设置 ccache、tmpfs、并行度和原生 armhf 构建加速 |
| [补丁](patching.md) | 在 Git 提交与补丁文件之间转换，调试补丁应用 |
| [诊断](diagnostics.md) | 配置构建日志和调试输出 |

## 弃用和重命名的选项 { #deprecated-and-renamed-switches }

部分选项可能重命名。为了兼容既有构建配置和命令行，旧名称会继续可用：

- **只设旧名称**：框架会将其值转给新选项，并输出弃用警告。建议改用新名称。
- **同时设置两个名称**：采用新名称的值，忽略旧名称，并输出警告。

新配置请使用现行名称。此兼容机制只处理单值选项（一个 `PARAM=value`），不适用于列表或数组。

!!! tip "看到 Deprecated switch 警告？"
    表示传入的选项已重命名。这次构建仍会处理原值，请按警告提示更新配置或命令行。

!!! note "维护者如何登记重命名"
    在 [`lib/functions/general/deprecations.sh`](https://github.com/armbian/build/blob/main/lib/functions/general/deprecations.sh) 的 `DEPRECATED_SWITCH_ALIASES` 映射中添加一行，将旧名称映射到新名称，例如 `[OLD_NAME]="NEW_NAME"`。调用方可以随后迁移。

### 已移除的选项 { #retired-switches }

这些选项已不再生效。框架不会转发其值，只会输出警告并指出替代选项。

| 选项 | 替代方式 |
|---|---|
| [`USE_CCACHE`](performance.md#use_ccache) | 在命令行使用 `ENABLE_EXTENSIONS=ccache`，或在 userpatches 配置文件中使用 `enable_extension "ccache"`。参见 [ccache](performance.md#ccache)。 |
