---
title: 构建流程
seo_title: "Armbian 构建框架如何生成镜像"
description: "了解 Armbian 默认构建的处理流程，包括配置汇总、产物与远程缓存、生成根文件系统和组装镜像。"
---
# 构建流程 { #how-a-build-runs }

本页概述 `./compile.sh` 构建标准镜像的主要阶段。具体实现位于[构建仓库](https://github.com/armbian/build)的 `lib/functions/` 目录。

## 执行顺序 { #order-of-operations }

1. **入口和参数解析。** `compile.sh` 读取命令（如 `build`、`kernel-config`），并把每个 `KEY=value` 参数设为后续使用的配置变量。

2. **准备构建环境。** 框架默认在 **Docker 容器中**运行（`PREFER_DOCKER=yes`）。它会构建或拉取构建镜像，并在容器中安装所需的依赖。交叉工具链使用发行版的软件包，例如目标架构的 GCC 和 binutils。也可以在受支持的主机上原生构建。

3. **汇总配置。** 配置分层加载：先根据开发板选择所属板型系列，再加载板型系列、通用和目标架构的默认配置。后加载的设置可以覆盖前面的值，还会合并 `userpatches/` 自定义内容和启用的[扩展](extensions/index.md)。最终配置包含内核与 U-Boot 的源码和分支、补丁目录及软件包清单等。

4. **构建或获取产物。** U-Boot、内核、固件、`armbian-bsp-cli` 和根文件系统等组件都是独立产物。框架根据各产物的输入计算内容哈希，包括 Git 修订、补丁、`.config`、框架代码和变量，然后：
    - 在本地缓存和远程 OCI 注册表（`ghcr.io/armbian/os`）中查找哈希。
    - 有匹配产物时直接下载，无需编译。
    - 否则检出源码，依次应用框架补丁和 `userpatches/` 中的补丁，构建为 `.deb` 软件包或压缩包，再推送到缓存以供后续复用。

5. **生成根文件系统。** 根文件系统也是一种可缓存的产物。若无缓存，框架会通过 `mmdebstrap` 初始化指定版本的 Debian 或 Ubuntu，再在 chroot 中安装 Armbian 软件包、板级支持包（`armbian-bsp-cli`）以及内核和 U-Boot 的 `.deb` 软件包。

6. **组装镜像。** 框架在环回设备上创建原始镜像文件，进行分区和格式化，再复制完整的根文件系统。随后按板型和板型系列执行后处理，例如将 U-Boot 写到指定偏移，并组装二级程序加载器。

7. **完成镜像。** 在 `/etc/armbian-release` 中写入镜像标识，生成校验和与指纹文件，然后压缩镜像。

## 输出目录 { #where-the-output-lands }

- **`output/images/`**：最终压缩镜像、校验和、指纹文件和可能提供的其他镜像格式。
- **`output/debs/`**：构建好的 `.deb` 软件包，包括内核、U-Boot 和 `armbian-*`。
- **`output/logs/`**：每次运行产生的构建日志。需要求助时，可用 `SHARE_LOG=yes` 把日志上传到 `paste.armbian.com`。

## 构建说明 { #notes }

- 用 `BRANCH=` 指定内核分支，例如 `legacy`、`current`、`edge`。部分板型还支持 `vendor`。
- 用 `RELEASE=` 指定 Debian 或 Ubuntu 版本的代号，例如 `trixie`、`noble`。
- 可以单独运行 `kernel-config`、`kernel-patch`、`rewrite-kernel-config` 或 `artifact` 等阶段，无需每次都构建整个镜像。参见[命令参考](commands/index.md)。
- 用 `ENABLE_EXTENSIONS=` 启用 `image-output-*` [扩展](extensions/index.md)，可生成 ISO、qcow2、VHDX 或 OVF 等其他镜像格式。
- 定制通过**钩子**完成。[扩展](extensions/index.md)和 `userpatches/` 可以接入补丁处理、根文件系统配置或镜像后处理等预定义位置，无需编辑框架本身。
