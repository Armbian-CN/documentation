---
seo_title: "Armbian 基础构建命令：build、kernel 和 uboot"
description: "使用 compile.sh 构建完整的 Armbian 镜像，或单独构建内核和 U-Boot 引导加载程序。"
---

# 基础命令 { #basic-commands }

本页列出构建完整镜像、内核或 U-Boot 引导加载程序的常用命令。

## requirements

安装构建主机所需的软件包和工具。在首次原生构建前运行一次即可。默认的 Docker 构建环境已包含这些依赖，只有在实体机或 WSL2 环境中原生构建时才需要此命令。

用法：
```bash
./compile.sh requirements
```

## build

默认命令。按选定的板型和发行版构建完整镜像，也可根据选项只构建需要的产物。运行 `./compile.sh` 时不带命令，或显式指定 `build`，都会执行这个命令。

用法：
```bash
./compile.sh build BOARD=uefi-x86 BRANCH=current RELEASE=trixie
```

## kernel

仅构建内核和设备树（如果适用），将软件包放入 `output/debs`。

用法：
```bash
./compile.sh kernel BOARD=nanopi-r5c BRANCH=edge
```

## kernel-config

调用内核的 `make menuconfig`，以便交互式增减模块或功能。

用法：
```bash
./compile.sh kernel-config BOARD=nanopi-r5c BRANCH=edge
```

## uboot

仅构建 U-Boot 引导加载程序，并将软件包放入 `output/debs`。

用法：
```bash
./compile.sh uboot BOARD=nanopi-r5c BRANCH=edge
```

## uboot-config

调用 U-Boot 的 `make menuconfig`，以便交互式更改引导加载程序的配置，用途与内核的 `kernel-config` 类似。

用法：
```bash
./compile.sh uboot-config BOARD=nanopi-r5c BRANCH=edge
```
