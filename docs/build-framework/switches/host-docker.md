---
seo_title: "Armbian 构建主机与 Docker 选项"
description: "配置 Armbian 构建主机、Docker 基础镜像、自动拉取、清理级别、OCI 缓存和专家模式。"
---

# 构建主机与 Docker { #host }

配置运行构建作业的主机及 Docker 容器。

#### EXPERT

`string`

- `yes`

在交互菜单中显示开发中的功能、板型、内核分支及发行版。默认关闭，因此菜单只提供 Armbian 正式支持的组合。明确需要构建尚未达到支持级别的组合时，可设为 `yes`。此项只影响交互菜单，通过命令行传入参数时不受该筛选限制。

#### CLEAN_LEVEL

以逗号分隔的列表

指定构建前要清除的缓存和产物，用逗号分隔以下目标。源码修改后需要重新编译，或发现过期产物被复用时，可以清除对应目标。`make-kernel` 会触发完整内核重编译，耗时较长。

- `make-atf`：构建 TF-A 时对其执行 make clean。
- `make-uboot`：构建 U-Boot 时对其执行 make clean。
- `make-kernel`：构建内核时对其执行 make clean，耗时较长。<br>
- `debs`、`alldebs`：删除 `./output/debs` 下的全部软件包。
- `images`：删除 `./output/images`。
- `cache`：删除 `./output/cache`。
- `sources`：删除 `cache/sources`，即已下载的源码。
- `oldcache`：删除旧的根文件系统缓存，仅保留最新的 8 份。
- `extras`：删除 `output/debs/extra` 中为当前发行版生成的额外软件包。

#### CARD_DEVICE

`string`

- `/dev/sdX`

构建成功后，将成品镜像写入指定块设备，并通过回读和比较 SHA-256 校验和验证。默认留空，此时仅生成镜像文件。若需要在同一次运行中写卡，请用 `lsblk` 确认设备节点再设置。指定的设备会被完全覆盖，请仔细核对。

#### PREFER_DOCKER

`string`

- `yes`（默认）
- `no`

默认在 Docker 容器中构建，以便将工具链与主机隔离，并在不同机器上获得一致的环境。Docker 不可用，或已安装全部构建依赖时，可设为 `no` 在主机上原生构建。原生构建对主机操作系统有更严格的要求。

#### DOCKER_ARMBIAN_BASE_IMAGE

`string`

- `debian:trixie`（默认）
- `debian:bookworm`
- `ubuntu:jammy`
- `ubuntu:noble`
- `ubuntu:resolute`

指定 Docker 构建容器（默认运行方式）使用的基础发行版。镜像列表根据 [`config/distributions`](https://github.com/armbian/build/tree/main/config/distributions) 生成，跳过标为 `eos` 的发行版和 `sid`、`forky`。参见[已发布的构建容器镜像](https://github.com/armbian/docker-armbian-build/pkgs/container/docker-armbian-build)。

#### ARMBIAN_DOCKER_AUTO_PULL

`string`

- `yes`：通过系统 cron 任务启用每 12 小时自动拉取 Docker 镜像。
- `no`：关闭自动拉取，并移除已有的定时任务。
- 未设置（默认）：不自动拉取，需要时手动拉取。

启用后，系统 cron 任务每 12 小时在后台更新 Docker 构建镜像，缩短构建时等待拉取的时间。它也会清理旧镜像，每个标签只保留最新的两份。

```sh
# Enable auto-pull cronjob
./compile.sh docker ARMBIAN_DOCKER_AUTO_PULL=yes

# Disable and remove auto-pull cronjob
./compile.sh docker ARMBIAN_DOCKER_AUTO_PULL=no
```

!!! tip "生成的文件"

    启用该可选功能时会创建：
    - `/usr/local/bin/armbian-docker-pull`：供 cron 调用的脚本。
    - `/etc/cron.d/armbian-docker-pull`：每天 00:00 和 12:00 执行的任务。
    - `/var/lib/armbian/docker-pull.hash`：用于检测配置变化的哈希文件。

#### DOCKER_FORCE_PULL

`string`

- `yes`：跳过本地拉取缓存，重新拉取 Docker 基础镜像。
- `no`（默认）：本地已有镜像且距上次拉取不足约 24 小时时复用。

默认只有本地镜像缺失或拉取记录已超过约 24 小时，才会拉取基础镜像。设置 `DOCKER_FORCE_PULL=yes` 可立即获取最新发布的镜像，无需先手动删除镜像或等待缓存到期。

```sh
# Force a fresh pull of the base image for this build
./compile.sh DOCKER_FORCE_PULL=yes BOARD=uefi-x86 BRANCH=current
```

#### DOCKER_PRUNE

`string`

- `yes`：在每次构建开始时清理本地 Docker 服务中的旧版 Armbian 构建镜像。
- `no`（默认）：保留现有镜像。

选择是否在构建准备阶段自动清理旧镜像以释放磁盘空间。默认关闭，适用于多个作业共用 Docker 服务的主机。例如多个自托管 GitHub Actions 运行器并行构建时，清理操作可能和另一作业提交新镜像的操作冲突，出现 `failed to get digest sha256:…: no such file or directory` 并导致正在进行的构建中止。

如需在独立构建环境中自动回收磁盘空间，可设为 `yes`。

!!! warning "默认清理行为已变更"

    早期版本会自动清理。现在默认设为 `no`，需要自动清理时，请显式设置 `DOCKER_PRUNE=yes`。

#### CI

`string`

- `true`
- `false`（默认）

标记构建在持续集成环境中运行。设置为 `true` 时，Docker 构建容器会收到主机的 Docker 凭据（`${HOME}/.docker/config.json`）及 `OCI_TARGET_BASE` 环境变量，以便登录注册表并推送缓存产物。普通本地构建请保持 `false`，只应向受信任的构建容器提供凭据。

#### OCI_SERVER

`string` · 默认：`ghcr.io`

存放 OCI 缓存产物和 Git 树的注册表。构建从该处读写产物。要搬迁到另一注册表，可设置此项。

#### OCI_PATH

`string` · 默认：`armbian/os`

`OCI_SERVER` 中的软件产物路径，用于存放编译好的内核、U-Boot 和根文件系统等。

#### OCI_GIT_PATH

`string` · 默认：`armbian/shallow`

`OCI_SERVER` 中预生成的内核和 U-Boot Git 树路径。

#### OCI_PROXY

`string` · `host[:port]`

`OCI_SERVER` 的只读缓存，例如本地注册表缓存。构建可以通过它读取产物和 Git 树，上传仍直接发往原注册表。代理失败或缺少内容时，框架回退到 `OCI_SERVER`。框架不会对比代理及源注册表的内容，因此只应使用可信代理。

示例：

```sh
./compile.sh OCI_PROXY=172.17.0.1:5000 ...
```

!!! note
    构建仅对端口为 `5000` 的注册表地址使用明文 HTTP。

#### OCI_TARGET_BASE

`string` · 已弃用

产物完整基础路径，例如 `registry.example.com/armbian/os/`，会覆盖 `OCI_SERVER` 和 `OCI_PATH`。新配置请分别设置这两个选项。

#### GHCR_MIRROR_ADDRESS

`string`

`GHCR_MIRROR=dockerproxy` 时所用的只读镜像主机名，默认是 `ghcr.dockerproxy.net`。

示例：

```sh
./compile.sh GHCR_MIRROR=dockerproxy GHCR_MIRROR_ADDRESS=ghcr.libcuda.so
```

#### GITHUB_TOKEN

`string`

构建期间访问 GitHub API 使用的令牌。部分扩展会通过 API 查询最新发布版本，例如 `uefi-edk2-rk3588`。不带令牌时受未认证限额约束，超限可能出现 `403 (unauthenticated - 60 requests/hour per IP)`。设置令牌后使用认证限额。框架通过请求头发送令牌，并将其传入 Docker 容器。

示例：

```sh
GITHUB_TOKEN=$(gh auth token) ./compile.sh build BOARD=rock-5-itx
```

#### USERPATCHES_PATH

`string` · 默认：`userpatches/`

更改 `userpatches` 目录位置，用于保存自定义补丁、覆盖文件、配置钩子、板型定义和首次启动文件。默认位于构建目录内。可指定绝对路径，以独立维护自定义文件或在几个检出目录之间共用。

#### NO_HOST_RELEASE_CHECK

`string` · 默认：`no`

默认情况下，框架会在开头拒绝未经验证的主机系统版本，以免构建中途才失败。设为 `yes` 可在较新的或衍生的发行版上继续尝试构建，但可能遇到兼容性问题。

#### SYNC_CLOCK

`string` · 默认：`yes`

生成镜像前，通过 `ntpdate` 与 `NTP_SERVER` 对时，避免明显的时钟偏差导致 TLS 证书验证失败或文件时间戳错误。默认开启。若 `ntpd` 已在运行，则自动跳过。对时失败不会中止构建。主机已经自行对时或无法访问 NTP 服务器时可设为 `no`。

#### OFFLINE_WORK

`string` · 默认：`no`

设置 `yes` 后，框架跳过 Git 下载和更新、主机对时及主机检查，并使用已有缓存，即使缓存超过常规过期时间。适合完全离线的主机，或复用已固定的源码版本。缺少所需缓存时，构建会失败而不触发下载。

#### FORCE_USE_RAMDISK

`string`

覆盖框架对是否在 tmpfs 内存盘中构建根文件系统和镜像的判断。默认按可用内存和预计根文件系统大小自动决定。设为 `yes` 可强制使用内存盘，速度较快但需要充足内存；内存不足时可设为 `no`。

#### DISABLE_IPV6

`string` · 默认：`true`

默认为 `true`，只让 aria2c 使用 IPv4，以免主机虽然配置了 IPv6 但路由不通，造成下载卡住。确认网络支持 IPv6 时可设为 `false`。

#### DOCKER_NICE

`integer`，范围为 -20 至 19

设置 Docker 容器内构建进程的 nice 值。框架会自动读取首次运行 `compile.sh` 时的 `nice` 值，并传入容器。通常无需手动设置，较低的值意味着较高的优先级，较高的值会为其他工作让出 CPU 时间。

#### DOCKER_PRIVILEGED

`string` · 默认：`yes`

控制构建容器是否使用 Docker 的 `--privileged` 参数。默认 `yes`，因为组装镜像要使用环回设备、挂载等主机级功能。设为 `no` 可缩小授权范围（提供 loop-control 设备，并使用 unconfined seccomp），但可能不支持所有构建类型。特权容器应只运行可信源码和镜像。

#### DOCKER_SKIP_CARD_DEVICE

`string` · 默认：`no`

设置 `CARD_DEVICE` 后，框架默认会把目标设备传给容器，构建完成后写入镜像。如果希望在主机上手动写入，可设为 `yes`，不向容器提供该设备。

#### FAST_DOCKER

`string` · 默认：`no`

跳过启动前重新生成 Dockerfile 和重建容器镜像的步骤，直接使用现有镜像。默认关闭，以便容器跟上框架变化。已确认镜像为当前版本时可设为 `yes`，例如 CI 已在准备阶段统一拉取或构建了镜像。

#### PRE_PREPARED_HOST

`string` · 默认：`no`

告知框架主机已安装所有依赖，跳过主机准备阶段的检查和软件包安装。只在已预先配置好的系统中设为 `yes`，例如专用 CI 运行器或预装构建工具的容器。在依赖不全的环境中启用可能导致后续步骤找不到工具。

#### ARMBIAN_DOCKER_PULL_USER

`string` · 默认：`$SUDO_USER`

指定运行 Docker 镜像自动拉取 cron 任务的账户（参见 `ARMBIAN_DOCKER_AUTO_PULL`）。通过 sudo 运行时默认用 `$SUDO_USER`，否则用当前用户。如果希望使用专用构建账户，可显式指定。

#### NEEDS_BINFMT

`string` · 默认：`no`

要求配置 `binfmt_misc` 和 `qemu-user-static`，使构建能在根文件系统中执行不同架构的程序，例如在 x86 主机上运行 arm64 工具。一般默认关闭，但组装根文件系统或镜像时会强制开启，因为这些任务需要在 chroot 中运行目标架构程序。无需进入不同架构 chroot 的轻量任务可以跳过该配置。
