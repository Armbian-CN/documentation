---
seo_title: "Armbian 构建输出与诊断选项"
description: "使用 SHARE_LOG、SHOW_LOG 和 SHOW_DEBUG 上传构建日志、实时查看命令输出或启用详细调试。"
---

# 诊断 { #diagnostics }

设置构建日志和诊断输出。

#### DEBUG

`string` · 默认：`no`

调试详细程度的总开关。`DEBUG=yes` 会同时启用 `SHOW_LOG`（实时显示每条命令的输出）和 `SHOW_DEBUG`（显示调试信息和额外的状态记录）。详情见这两个选项。

```sh
./compile.sh build BOARD=... BRANCH=... DEBUG=yes
```

#### SHARE_LOG

`string`

- `yes`
- `no`（默认）

构建结束后，框架将整次运行汇总为一个 ANSI 日志文件。如果设置了 `SHARE_LOG=yes`，框架会依次尝试向 `paste.armbian.com` 及其镜像上传文件，成功后输出分享链接。在 GitHub Actions 中也会通过 `logs_url` 提供该链接。上传需要联网，并会公开日志中的本地路径和环境信息，因此默认关闭。关闭时，构建只输出供手动上传的 `curl` 命令。报告构建故障时，可以先检查日志内容，再决定是否分享完整日志。

```sh
./compile.sh SHARE_LOG=yes
```

#### SHOW_LOG

`string` · 当标准输出连接终端时默认：`yes`

构建期间把每条命令的输出实时显示在终端，添加前缀并与构建进度信息交错显示。默认在标准输出连接终端时启用；在 CI 中或设置了 `DEBUG=yes` 时也会强制启用。关闭后，终端仅显示阶段标记，命令失败时才显示捕获的输出。无论是否启用，完整日志都会写入 `output/logs`。重定向到文件或管道时，也可以用 `yes` 强制实时输出。

#### SHOW_DEBUG

`string` · 默认：`no`

将日志详细程度提升到调试级别。启用后会显示 `display_alert` 的 `debug` 级信息、输出额外的状态和变量，在 chroot 中移除 `apt` 的 `-qq` 参数以显示 `Conf`、`Inst` 行，并提高用于汇总配置的 Python 工具的日志级别。默认关闭。`DEBUG=yes` 会自动启用此选项。

#### RAW_LOG

`string` · 默认：`no`

设为 `RAW_LOG=yes` 后，框架会保留未经压缩的原始日志，并打包到 `output/logs` 内的 `*.raw.tar` 中，与常规 ANSI、ASCII 和 Markdown 日志一起保存，便于深入分析。
