---
seo_title: "Armbian 补丁与调试构建选项"
description: "通过构建选项在 Git 提交与补丁文件之间转换，创建 TF-A 与 crust 补丁并排查应用失败。"
---

# 补丁 { #patching }

本页面向维护框架补丁集的开发者，介绍如何在补丁和 Git 提交之间转换，以及排查构建问题。另见[用户配置](/build-framework/user-configurations/#patches)。

#### DEBUG_PATCHING

`string` · 默认：`no`

提高 Python 补丁工具的日志级别，显示各分块对应的文件，以及应用失败的位置和原因。默认关闭，以免输出过多。升级源码或内核后补丁无法应用时可启用此项。`SHOW_DEBUG=yes` 已包含该功能，通常无需单独设置。

#### PATCHES_TO_GIT

`string` · 默认：`no`

将应用过补丁的内核或 U-Boot 源码提交到一个工作分支，把每个 `.patch` 文件转换为单独的 Git 提交。这样可以用 Git 调整提交顺序、修改或删除提交，再用 `REWRITE_PATCHES` 重新生成补丁文件。`kernel-patches-to-git` 和 `uboot-patches-to-git` 命令会自动启用它。

#### REWRITE_PATCHES

`string` · 默认：`no`

接续 `PATCHES_TO_GIT` 的处理结果，用 Git 提交重新生成磁盘上的 `.patch` 文件。在 Git 中将补丁移植到新源码、修复不能精确匹配的分块或拆分补丁后，可以用此选项将改动写回补丁集。它会直接覆盖框架追踪的补丁文件，因此默认关闭。`rewrite-kernel-patches` 和 `rewrite-uboot-patches` 命令会自动设置此选项。

#### REWRITE_PATCHES_NEEDING_REBASE

`string` · 默认：`no`

只改写无法直接应用、必须重新移植的补丁。原样应用成功的补丁保持不变，可避免批量改写时重新排版或改动所有补丁的日期。如果只有部分补丁在上游代码更新后需要适配，可使用 `rewrite-*-patches-needing-rebase` 命令。

#### CREATE_PATCHES_ATF

`string` · 默认：`no`

TF-A（Arm Trusted Firmware）应用补丁后暂停构建，供开发者手动编辑源码。恢复构建时，框架会把改动写成新的 TF-A 补丁。启用后需要交互操作，因此默认关闭。建议用 `atf-patch` 命令触发。TF-A 和 crust 使用较旧的 Bash「userpatch」流程。

#### CREATE_PATCHES_CRUST

`string` · 默认：`no`

与 `CREATE_PATCHES_ATF` 类似。框架在应用 crust（全志电源管理协处理器固件）的补丁后暂停，供开发者编辑源码，恢复后生成新的 crust 补丁。默认关闭，可用 `crust-patch` 命令启用。

#### FORCE_CHECK_MD5_PACKAGES

`string` · 默认：`no`

对新构建的根文件系统运行 `debsums`，检查已安装文件是否与 `.deb` 中记录的 MD5 校验和一致，以便发现文件损坏或安装异常。默认跳过，以免延长每次构建时间。即使启用，也只对状态为 `supported` 的发行版运行。怀疑软件包损坏或正式发布前需要附加完整性检查时可使用。

#### WRITE_EXTENSIONS_METADATA

`string` · 默认：`yes`

记录构建中各钩子调用了哪些扩展，让 `show-extensions` 等工具报告调用位置和执行内容。记录开销很小，默认开启，也可以设为 `no` 跳过。某些只获取信息的辅助命令（如 deb 下载工具）会自动关闭此选项，因为它们只处理配置而不执行实际构建。
