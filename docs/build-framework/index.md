---
seo_title: "Armbian 构建框架概览"
description: "了解如何使用 Armbian 构建框架，为资源有限的 ARM 单板计算机构建定制内核、引导加载程序以及 Debian 或 Ubuntu 镜像。"
---

# 构建框架概览 { #build-framework-overview }

## 构建框架能做什么？ { #what-it-does }

- 为资源有限的硬件构建定制**内核**、**镜像**或基于 Debian 的 Linux **发行版**。
- 生成文件系统，并编译底层控制软件、内核镜像和**引导加载程序**。
- 让不同硬件平台遵循统一的系统标准，提供一致的使用体验。

![Armbian 构建框架](../images/armbianbuildframework.png)

[**构建流程**](how-a-build-runs.md)介绍了执行构建时发生的各个阶段，包括汇总配置、利用产物缓存、生成根文件系统和组装镜像。

## 主要优势 { #key-advantages }

- 可以通过交互式图形界面完成常见操作。
- 使用广泛采用、持续维护的用户空间。
- 可以较快上手复杂的构建操作。

下表将 Armbian 构建框架与其他常用构建工具进行比较。

功能 | Armbian | Yocto | Buildroot |
|:--|:--|:--|:--|
| 目标场景 | 通用 | 嵌入式 | 嵌入式与物联网 |
| U-Boot 和内核 | 从源代码编译 | 从源代码编译 | 从源代码编译 |
| 板级支持维护 | 框架直接维护 | 由外部项目提供 | 由外部项目提供 |
| 根文件系统 | 基于 Debian 或 Ubuntu | 定制 | 定制 |
| 软件包管理器 | APT | 自选 | 无 |
| 可配置程度 | 有限 | 高 | 高 |
| 支持 initramfs | 是 | 是 | 是 |
| 上手速度 | 快 | 很慢 | 较慢 |
| 支持交叉编译 | 是 | 是 | 是 |

## 框架目录结构 { #framework-structure }

```text
├── cache                                Work / cache directory
│   ├── aptcache                         Packages
│   ├── ccache                           C/C++ compiler
│   ├── docker                           Docker last pull
│   ├── git-bare                         Minimal Git
│   ├── git-bundles                      Full Git
│   ├── initrd                           Ram disk
│   ├── memoize                          Git status
│   ├── patch                            Kernel drivers patch
│   ├── pip                              Python
│   ├── rootfs                           Compressed userspaces
│   ├── sources                          Kernel, u-boot and other sources
│   ├── tools                            Additional tools like ORAS
│   └── utility
├── config                               Packages repository configurations
│   ├── targets.conf                     Board build target configuration
│   ├── boards                           Board configurations
│   ├── bootenv                          Initial boot loaders environments per family
│   ├── bootscripts                      Initial Boot loaders scripts per family
│   ├── cli                              CLI packages configurations per distribution
│   ├── desktop                          Desktop packages configurations per distribution
│   ├── distributions                    Distributions settings
│   ├── kernel                           Kernel build configurations per family
│   ├── sources                          Kernel and u-boot sources locations and scripts
│   ├── templates                        User configuration templates which populate userpatches
│   └── torrents                         External compiler and rootfs cache torrents
├── extensions                           Extend build system with specific functionality
├── lib                                  Main build framework libraries
│   ├── functions
│   │   ├── artifacts
│   │   ├── bsp
│   │   ├── cli
│   │   ├── compilation
│   │   ├── configuration
│   │   ├── general
│   │   ├── host
│   │   ├── image
│   │   ├── logging
│   │   ├── main
│   │   └── rootfs
│   └── tools
├── output                               Build artifact
│   └── debs                             Deb packages
│   └── images                           Bootable images - RAW or compressed
│   └── logs                             Build logs
│   └── config                           Kernel configuration export location
│   └── patch                            Created patches location
├── packages                             Support scripts, binary blobs, packages
│   ├── blobs                            Wallpapers, various configs, closed source bootloaders
│   ├── bsp-cli                          Automatically added to armbian-bsp-cli package
│   ├── bsp-desktop                      Automatically added to armbian-bsp-desktopo package
│   ├── bsp                              Scripts and configs overlay for rootfs
│   └── extras-buildpkgs                 Optional compilation and packaging engine
├── patch                                Collection of patches
│   ├── atf                              ARM trusted firmware
│   ├── kernel                           Linux kernel patches
|   |   └── family-branch                Per kernel family and branch
│   ├── misc                             Linux kernel packaging patches
│   └── u-boot                           Universal boot loader patches
|       ├── u-boot-board                 For specific board
|       └── u-boot-family                For entire kernel family
├── tools                                Tools for dealing with kernel patches and configs
└── userpatches                          User: configuration patching area
    ├── config-example.conf              User: example user config file
    ├── customize-image.sh               User: script will execute just before closing the image
    ├── atf                              User: ARM trusted firmware
    ├── extensions                       User: Extend build system with specific functionality
    ├── kernel                           User: Linux kernel per kernel family
    ├── misc                             User: various
    └── u-boot                           User: universal boot loader patches
```

---

**下一篇：** [构建入门指南](getting-started.md)

参考资料：[构建命令](commands/index.md)、[构建选项](switches/index.md)、[用户配置](user-configurations.md)和[扩展](extensions/index.md)。
