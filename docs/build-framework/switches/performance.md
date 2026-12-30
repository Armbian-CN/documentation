---
seo_title: "Armbian 构建缓存与性能选项"
description: "使用 ccache、tmpfs、并行补丁处理、编译并行度和 arm64 主机上的原生 armhf 执行加速构建。"
---

# 性能 { #performance }

本页选项通过调整磁盘、内存和缓存的使用来提高构建速度。

#### CPUTHREADS

`integer`

设置各编译阶段的 `make -j` 并行度，适用于内核、U-Boot、TF-A 和 crust 等。未设置时，框架按检测到的 CPU 核心数的 150% 选择并行度（`nproc + nproc/2`），以便部分任务等待 I/O 时仍能利用 CPU。可指定正整数来限制共享主机的负载，或减少链接阶段的峰值内存。该值也会传进 Docker 构建容器。

#### ccache

扩展 · 在命令行使用 `ENABLE_EXTENSIONS=ccache`，或在 userpatches 配置文件（如 `userpatches/config-my.conf`）中使用 `enable_extension "ccache"`。

将 `/usr/lib/ccache` 放在 `PATH` 前面，通过 `ccache` 调用编译器。未改动的编译单元可从缓存取得。框架已通过 Git worktree 缓存完整的内核和 U-Boot 产物，因此此功能默认关闭。缓存尚未预热时，额外开销可能让首次构建变慢。反复编译同一源码树且本地改动较小时，可开启此扩展。

ccache 是编译缓存的后端之一，同一时间只能启用一个后端。[`ccache-remote`](../extensions/ccache-remote.md) 扩展会自动启用 ccache。设为 `SHOW_CCACHE=yes` 可查看每次编译前后的缓存配置、统计数据和空间变化。

#### USE_CCACHE

`string` · 已弃用

此选项不再生效，请启用 [`ccache`](#ccache) 扩展。在 userpatches 配置文件中把 `USE_CCACHE=yes` 改为 `enable_extension "ccache"`，在命令行中改为 `ENABLE_EXTENSIONS=ccache`。只设 `USE_CCACHE=yes` 而不启用扩展时，框架会警告，并在不使用 ccache 的情况下编译。

#### PRIVATE_CCACHE

`string`

- `yes`
- `no`（默认）

只有启用 [`ccache`](#ccache) 扩展时才生效。单独设置会被忽略，并产生警告。它影响以下两项：

- **缓存目录**：设为 `yes` 时，除非另设 `CCACHE_DIR`，否则使用构建树中的 `$SRC/cache/ccache`。设为 `no` 时，原生构建使用构建用户的默认 ccache 路径 `~/.cache/ccache`。
- **权限**：设为 `no` 时，扩展设置 `CCACHE_UMASK=000`，生成的缓存文件可被任何用户写入。共享同一个 `CCACHE_DIR` 的用户应彼此信任。设为 `yes` 时，扩展不覆盖 ccache 的 umask。

Docker 构建始终将缓存保存在 `$SRC/cache/ccache` 中，因此该选项只影响权限。如果使用 `sudo` 以 root 身份构建，可设为 `yes`，将缓存留在构建树中。`ccache-remote` 扩展会将其设为 `yes`，使原生和 Docker 构建使用相同目录。

#### CCACHE_DIR

`string` · Docker 构建和 `PRIVATE_CCACHE=yes` 时默认：`$SRC/cache/ccache`

ccache 的持久缓存目录，启用 ccache 后在构建内核和 U-Boot 时生效。`CCACHE_TEMPDIR` 不同，它只在工作目录中保存临时文件，工作目录可能在 tmpfs 上。可将持久缓存放到构建树之外的稳定路径或 CI 共享卷，以便跨构建和 worktree 重置保留它。框架仅在 Docker 或 `PRIVATE_CCACHE=yes` 时主动设置此路径；其他原生构建默认采用 `~/.cache/ccache`，也可自行设置 `CCACHE_DIR`。

#### USE_TMPFS

`string`

- `yes`
- `no`（默认）

将构建工作目录挂载到内存支持的 tmpfs，使解包、打补丁和编译的临时写入不落到物理磁盘。它可以加快 I/O 密集型阶段，但挂载上限可达物理内存的 99%，主机需要足够的可用内存容纳整个工作集。只在 Linux 上以 root 身份运行、且不在 Dockerfile 构建过程中启用。其他环境会忽略此设置。默认关闭，适合内存充足且工作目录 I/O 是瓶颈的主机。

#### PREFER_NATIVE_ARMHF

`string`

- `yes`（默认）
- `no`

在内核支持 `CONFIG_COMPAT` 的 arm64 构建主机上，直接运行 armhf 程序（如根文件系统 chroot 和软件包安装后脚本），无需 `qemu-user-static` 模拟。原生运行通常明显更快。主机不支持 32 位 ARM 用户空间（例如 Apple Silicon）时，框架会回退到 QEMU。设为 `no` 可在支持原生执行的主机上也强制使用 QEMU。

如果要构建具备此能力的 arm64 Armbian 主机内核，可通过 `ENABLE_EXTENSIONS` 启用 [arm64-compat-vdso 扩展](/build-framework/extensions/list/#arm64-compat-vdso)。相关内核选项见 [arm64 Kconfig](https://elixir.bootlin.com/linux/latest/source/arch/arm64/Kconfig)：

- `CONFIG_COMPAT=y`：必需，启用 32 位 EL0 支持。
- `CONFIG_COMPAT_VDSO=y`：可选，建议启用，通过 vDSO 加速 32 位进程的 `gettimeofday` 和 `clock_gettime` 调用。

使用以下命令检查主机内核的配置：

```bash
zcat /proc/config.gz | grep -E '^CONFIG_(COMPAT|COMPAT_VDSO)='
```

支持原生 armhf 的主机至少会显示 `CONFIG_COMPAT=y`。如果命令没有输出，或 `CONFIG_COMPAT` 未设置，框架会使用 QEMU，而不考虑此选项的取值。

#### PARALLEL_PATCHES

`string`

- `yes`
- `no`（默认）

通过基于 overlayfs 的工作树并行处理补丁，可把 `rewrite-kernel-patches` 和 `rewrite-uboot-patches` 的并行度提高到最多 `nproc`。框架会预先识别相互依赖的补丁，例如修改同一个文件的补丁，并把它们分组后依次处理，以保留正确的应用上下文。

#### PARALLEL_WORKERS

`integer`

- 正整数：在 `PARALLEL_PATCHES=yes` 时手动设置并行任务数。默认值自动计算，对于 I/O 密集的 Git 操作最多为 32。手动指定时采用该值，不受自动上限限制。

此项限制同时运行的 overlayfs 工作树数量，仅在 `PARALLEL_PATCHES=yes` 时生效。留空时按主机核心数自动选择。若需降低内存峰值或磁盘压力，可指定较少的任务数。负数或其他无效值会被忽略，改用自动值。

#### ARTIFACT_IGNORE_CACHE

`string`

- `yes`
- `no`（默认）

跳过本地缓存和远程 OCI 注册表，从源码重新构建产物，包括内核、U-Boot 和根文件系统。默认关闭，日常构建会复用缓存。怀疑缓存产物过时或损坏，或修改未被缓存键涵盖时，可设为 `yes` 确保重新构建。
