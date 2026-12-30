---
seo_title: "Armbian 高级构建命令"
description: "了解如何处理内核、U-Boot、TF-A 和 crust 补丁，验证设备树，构建根文件系统，写入镜像，以及查询开发板和扩展钩子。"
---

# 高级命令 { #advanced-commands }

本页涵盖构建容器管理、内核和引导加载程序开发、板级适配、发布及检查工具。

## docker

显式在 Armbian 构建容器内执行常规构建，与默认的 `./compile.sh` 在容器内重新启动时的行为相同。其后可传入常规构建选项。

用法：
```bash
./compile.sh docker BOARD=rockpi-4a BRANCH=current RELEASE=trixie
```

## docker-shell

在 Armbian 构建容器内打开交互式 Shell，可用于修改源码、排查构建错误，或手动运行单个构建阶段。

用法：
```bash
./compile.sh docker-shell BOARD=rockpi-4a BRANCH=edge RELEASE=trixie
```

## docker-purge

删除构建容器、关联的命名卷及已缓存的构建镜像，以释放磁盘空间。

用法：
```bash
./compile.sh docker-purge
```

## flash

将已有镜像写入块设备（如 SD 卡、USB 存储设备或 eMMC）。必须指定目标设备。如果没有指定镜像，默认选择 `output/images` 中最新的镜像。

用法：
```bash
./compile.sh flash CARD_DEVICE=/dev/sdX
```

必须设置 `CARD_DEVICE`。请用 `lsblk` 确认设备名称。

!!! danger "先确认设备名称"

    `CARD_DEVICE` 上的全部数据都会被覆盖。指定错误的磁盘会造成数据丢失。

用 `BOARD`、`RELEASE` 或 `BRANCH` 缩小镜像选择范围，也可用 `IMAGE` 直接指定文件。

写入后会读回镜像并与校验和比对。如需跳过此校验，可设置 `SKIP_VERIFY=yes`。

## rootfs

仅为指定的发行版和架构构建根文件系统产物，也就是压缩的用户空间缓存，不组装完整镜像。

用法：
```bash
./compile.sh rootfs BOARD=uefi-x86 BRANCH=current RELEASE=trixie
```

## rewrite-kernel-config

自动检查内核配置改动及依赖关系。手动编辑指定板型系列和分支的内核配置后，需要运行此命令，以便改动在 CI 中得到保留。

用法：
```bash
./compile.sh rewrite-kernel-config BOARD=xxxxx BRANCH=current
```

## dts-check

验证 DTS 文件，用于开发板和补丁开发。

此命令会根据设备树绑定规范验证所选板型的 DTS 或 DTB 文件，并输出验证日志。可用于添加新板型或开发、改进 DTS 文件。

用法：
```bash
./compile.sh dts-check BOARD=nanopi-r5c BRANCH=edge 
```

## inventory-boards

输出 CSV 格式的开发板清单，每行对应一个板型。

将 `TARGETS_FILE` 设为不存在的文件，使框架使用 `targets-default.yaml`。除非在 `userpatches` 中添加了板型，否则各自得到的清单应相同。

用法：
```bash
./compile.sh inventory-boards
```
输出到 `output/info/boards-inventory.csv`。

## kernel-dtb

仅构建设备树二进制文件（DTB），并输出完整的预处理 DTS 源码。

在 `output/` 写入所选开发板的预处理 DTS 源码。此外还会通过 `dtc` 将 DTS 重新输出为 DTS，以便在统一格式下比较。

用法：
```bash
./compile.sh kernel-dtb BOARD=xxxxx BRANCH=edge
```

## kernel-patch

生成内核补丁。命令会暂停，等待你修改内核源码，再把改动写成补丁。工作方式和输出说明可参见后面的 `uboot-patch`。

用法：
```bash
./compile.sh kernel-patch BOARD=nanopi-r5c BRANCH=edge
```

## uboot-patch

生成 U-Boot 补丁。

补丁输出到：
**output/patch/u-boot-${LINUXFAMILY}-${[BRANCH](https://docs.armbian.com/build-framework/switches/target/#branch)}.patch**.
要在后续构建中应用，请将其复制到 `patch/u-boot` 下与目标匹配的目录。参见[用户提供的补丁](https://docs.armbian.com/build-framework/user-configurations/#user-provided-patches)。

命令会把工作树和暂存区中的未提交改动先提交，以获得干净的工作树。运行 `uboot-patch` 前，最好先确保没有未提交的改动。

如果上述路径已经有补丁文件，框架可能先应用该补丁，再继续运行。

出现 `Press <ENTER\> after you are done editing in ${pwd}` 提示时，请在另一个终端进入指定目录完成改动。编辑结束后，回到运行 `uboot-patch` 的终端并按 Enter。

框架会展示用来重现 U-Boot 改动的补丁，并询问 **Are you happy with this patch?**。输入 `yes` 接受并生成补丁文件，输入 `stop` 结束且不生成补丁，输入其他内容则返回编辑流程。

新建设备树文件时，请直接放在 `patch/u-boot` 对应的 `dt` 目录下；新的 `_defconfig` 文件放在相应的 `configs` 目录下。虽然在 `uboot-patch` 运行期间创建文件也会被收录到补丁中，但框架推荐直接在对应目录添加。

## atf-patch

为 Arm Trusted Firmware（TF-A）创建补丁，沿用 `uboot-patch` 的交互流程：先编辑，再生成补丁。

用法：
```bash
./compile.sh atf-patch BOARD=nanopi-r5c BRANCH=edge
```

## crust-patch

为 crust 管理处理器固件创建补丁，用于搭载 AR100 协处理器的全志开发板，操作方式与 `uboot-patch` 相同。

用法：
```bash
./compile.sh crust-patch BOARD=orangepizero BRANCH=edge
```

## rewrite-uboot-patches

准备 Git 工作树，将补丁应用到 Git 后重新导出。对于没有 mbox 提交信息的补丁，会尝试从 Git 历史还原相关信息。

注意：应设置 `MAINTAINER` 和 `MAINTAINEREMAIL`。

- 也提供 `uboot-patches-to-git` 别名。需要重新生成补丁时可使用改写命令。
- 内核和 U-Boot 共用配置函数。

用法：
```bash
./compile.sh rewrite-uboot-patches BOARD=xxxx BRANCH=edge 
```

## rewrite-kernel-patches

准备 Git 工作树，将补丁应用到 Git 后重新导出。对于没有 mbox 提交信息的补丁，会尝试从 Git 历史还原相关信息。

用法：
```bash
./compile.sh rewrite-kernel-patches BOARD=xxxx BRANCH=edge 
```

## targets

生成 `output/info/git_sources.json`，记录源码仓库的 URL、分支和 Git 提交哈希。

可运行 `./compile.sh targets` 为全部板型生成此文件。发布时将 `output/info/git_sources.json` 复制到 `config/sources/git_sources.json`。对于只指定分支、未指定标签或提交的 Git 仓库，构建时便会按文件中的提交哈希获取源码。

用法：
```bash
./compile.sh targets
```

## show-extensions

列出构建源码中的[扩展钩子](/build-framework/extensions/hooks/)，也可附带钩子的内联文档。

命令静态扫描 `lib/`、`extensions/` 和 `config/` 中调用 `call_extension_method` 的位置。结果对应当前检出的源码，其中也包含扫描范围内由用户补丁加入的钩子，无需运行构建。

此命令无需指定板型，不会进入 Docker 容器，也不安装主机依赖。

用法：

```bash
./compile.sh show-extensions
```

按字母顺序输出钩子，每行一个名称。

```bash
./compile.sh show-extensions SHOW_EXTENSIONS=docs
```

输出包含每个钩子说明的 Markdown 文档。[扩展钩子](/build-framework/extensions/hooks/)页面即通过此方式生成。
