---
seo_title: "Armbian 构建扩展钩子参考"
description: "查阅 custom_kernel_config、post_family_config、run_after_build 等构建钩子及其可定制阶段。"
---

# 扩展钩子 { #extension-hooks }

- 本页上游内容由 armbian/build 源码生成。要获取当前源码树的钩子和文档，请运行 [`./compile.sh show-extensions SHOW_EXTENSIONS=docs`](/build-framework/commands/advanced/#show-extensions)。该命令也会列出 userpatches 添加的钩子。
- 本页按字母顺序展示钩子。实际执行顺序取决于构建代码。
- 可以[跳过个别钩子实现](/build-framework/extensions/#how-to-opt-out-of-a-specific-hook-function)。

### `add_host_dependencies`
> *安装构建主机依赖前运行。*

把待安装的软件包追加到 `EXTRA_BUILD_DEPS` 数组，例如 `EXTRA_BUILD_DEPS+=("pkg")`。
可以给软件包加 Docker 镜像层分组前缀，例如 `EXTRA_BUILD_DEPS+=("fs-tools::pkg")`。无前缀时归入 core 组。

### `armbian_kernel_config`
> *Armbian 核心在 olddefconfig 之前修改内核配置的默认钩子。*

这是 Armbian 内部钩子，请勿在用户扩展中使用。
请改用随后运行的 `custom_kernel_config`，它可以覆盖此步骤的改动。
此钩子可能多次运行，其中部分调用时可能没有 .config。
修改配置前请检查文件，例如 `if [[ -f .config ]]; then`。
钩子必须把可以代表本次改动的值追加到 `kernel_config_modifying_hashes` 数组，以计算内核配置哈希。
手动修改选项不会验证 .config 是否有效，请查看构建日志中的警告。

### `artifact_kernel_version_parts`
> *自定义内核产物版本字符串的组成部分。*

在收集完内置版本字段后调用。
扩展可修改：
- artifact_version_parts：保存 key=value 对的关联数组。
  - 添加：artifact_version_parts["T"]="gcc13.3"
  - 删除：unset artifact_version_parts["B"]
  - 修改：artifact_version_parts["S"]="custom"
- artifact_version_part_order：索引数组，每项为 "NNNN-KEY"，用于按序插入。
  - 添加：artifact_version_part_order+=("0085-_T")
  - 删除：删除数组条目，或取消设置 artifact_version_parts 中对应的键。
  键名以 "_" 开头时，输出只使用该项的值。

### `atf_make_config`
> *定制 TF-A 构建环境。*

在 TF-A 的编译器检查和 make 之前调用。make 继承构建环境，可以导出或取消设置相关变量，也可以设置 CCACHE 或 ATF_COMPILER，由它们生成 CC 和 CROSS_COMPILE。

### `btrfs_root_add_subvolumes`
> 在创建 Btrfs 根文件系统后添加子卷。

根文件系统为 Btrfs，且已创建 `@` 子卷后调用。扩展可创建其他子卷，并准备其挂载点和 fstab 条目。例如：
```bash
run_host_command_logged btrfs subvolume create $MOUNT/@home
run_host_command_logged btrfs subvolume create $MOUNT/@var
run_host_command_logged btrfs subvolume create $MOUNT/@var_log
run_host_command_logged btrfs subvolume create $MOUNT/@var_cache
run_host_command_logged btrfs subvolume create $MOUNT/@srv
```

### `btrfs_root_add_subvolumes_fstab`
> 添加 Btrfs 子卷的 fstab 条目。

在 `btrfs_root_add_subvolumes` 后运行，挂载额外的子卷，并写入 `/etc/fstab`。例如：
```bash
run_host_command_logged mkdir -p $MOUNT/home
run_host_command_logged mount -odefaults${mountopts[$ROOTFS_TYPE]},subvol=@home $rootdevice $MOUNT/home
echo "$rootfs /home btrfs defaults${mountopts[$ROOTFS_TYPE]},subvol=@home 0 2" >> $SDCARD/etc/fstab
run_host_command_logged mkdir -p $MOUNT/var
run_host_command_logged mount -odefaults${mountopts[$ROOTFS_TYPE]},subvol=@var $rootdevice $MOUNT/var
echo "$rootfs /var btrfs defaults${mountopts[$ROOTFS_TYPE]},subvol=@var 0 2" >> $SDCARD/etc/fstab
run_host_command_logged mkdir -p $MOUNT/var/log
run_host_command_logged mount -odefaults${mountopts[$ROOTFS_TYPE]},subvol=@var_log $rootdevice $MOUNT/var/log
echo "$rootfs /var/log btrfs defaults${mountopts[$ROOTFS_TYPE]},subvol=@var_log 0 2" >> $SDCARD/etc/fstab
run_host_command_logged mkdir -p $MOUNT/var/cache
run_host_command_logged mount -odefaults${mountopts[$ROOTFS_TYPE]},subvol=@var_cache $rootdevice $MOUNT/var/cache
echo "$rootfs /var/cache btrfs defaults${mountopts[$ROOTFS_TYPE]},subvol=@var_cache 0 2" >> $SDCARD/etc/fstab
run_host_command_logged mkdir -p  $MOUNT/srv
run_host_command_logged mount -odefaults${mountopts[$ROOTFS_TYPE]},subvol=@srv $rootdevice $MOUNT/srv
echo "$rootfs /srv btrfs defaults${mountopts[$ROOTFS_TYPE]},subvol=@srv 0 2" >> $SDCARD/etc/fstab
```

### `build_custom_uboot`
> *允许扩展自行构建 U-Boot。*

适用于下游 U-Boot 等构建。
设置 `EXTENSION_BUILT_UBOOT=yes` 后跳过常规编译。

### `build_host_tools`
> *在构建主机编译所需工具。*

源码获取完成后，编译构建所需的主机工具。

### `ccache_post_compilation`
> *由 ccache 包装的编译成功或失败结束后调用。*

可用于显示远程缓存统计或其他编译后信息。

### `check_uboot_produced_binary_file`
> *检查单个生成的 U-Boot 二进制文件。*

将 U-Boot 二进制文件打包进 .deb 前，针对每个文件调用一次。
可用此钩子检查生成结果或从中提取信息。
binfile 包含二进制文件的完整路径，base_binfile 只包含文件名。

### `compile_prepare_vars`
> *为 ccache、sccache 或相似后端准备编译缓存环境。*

在 main_default_start_build 中调用一次。此时扩展的 prepare_config 钩子已执行，但内核、U-Boot、TF-A 和 Crust 尚未调用 make。实现应导出后端所需变量（CCACHE、CCACHE_DIR、CCACHE_UMASK、SCCACHE_DIR 等），使后续生成参数数组时可以读取它们。如果需要命令包装目录，也可修改 PATH。后端应将自己的名称追加到 COMPILE_CACHE_BACKENDS；同时启用多个后端会报错。

### `compile_wrapper_post`
> *编译缓存包装器等工具使用的编译后钩子。*

包装后的编译命令成功、失败或中断后调用一次。可输出统计、将远程缓存的写入缓冲刷盘，或关闭辅助服务等。

### `compile_wrapper_pre`
> *编译缓存包装器及其他不依赖后端的编译前设置。*

在执行包装后的编译命令前调用一次。实现可以清零统计数据、启动后台辅助进程、验证能否访问远程后端等。即使后续的前置钩子失败或构建中断，对应的 compile_wrapper_post 也会运行，因此可用它清理此处启动的资源。

### `create_partition_table`
> *仅在 USE_HOOK_FOR_PARTITION=yes 时调用，用于创建完整分区表。*

实现负责自行对 ${SDCARD}.raw 分区。

### `crust_make_config`
> *定制 Crust 构建环境。*

在 Crust 的编译器检查与 make 之前调用（先 defconfig，再构建目标）。make 继承构建环境，因而可以导出或取消设置变量，也可以设置用于生成 CROSS_COMPILE 的 CCACHE 或 CRUST_COMPILER。

### `custom_apt_repo`
> *定制 apt sources.list.d 或部署软件仓库密钥。*

核心已经在 SDCARD 的 /etc/apt/sources.list.d/ 中配置 debian.sources 或 ubuntu.sources，以及 armbian.sources，之后才调用该钩子。
若 SKIP_ARMBIAN_REPO=yes，文件名为 armbian.sources.disabled。
全局 Armbian GPG 公钥已解除 ASCII 装甲并部署到 SDCARD 中的 ${APT_SIGNING_KEY_FILE}。
可实现此钩子，添加、移除或修改 sources.list.d 条目，或者部署其他 GPG 公钥。
请遵循 $CUSTOM_REPO_WHEN。其值为 rootfs 时，不要加入含 armbian/build 产出的 .deb 的仓库或组件。
当 `$CUSTOM_REPO_WHEN==image-early` 时，也应避免加入可能冲突的仓库。
上游说明称 `$CUSTOM_APT_REPO==image-late` 在镜像构建的最后阶段传入，此时所有软件包已安装或升级。变量名不同，使用前请对照实际构建源码。

### `custom_kernel_config`
> *内核 .config 已就位，仍保持与 Git 版本一致。*

放置 ${LINUXCONFIG}.config（.config）后调用。
可以直接定制 .config。
Armbian 默认的 Kconfig 更改已经应用，可在此处覆盖。
此钩子可能多次运行，其中部分调用时可能没有 .config。
修改配置前请检查文件，例如 `if [[ -f .config ]]; then`。
钩子必须把可以代表本次改动的值追加到 `kernel_config_modifying_hashes` 数组，以计算内核配置哈希。
手动修改选项不会验证 .config 是否有效，请查看构建日志中的警告。

### `custom_kernel_make_params`
> *编译前定制内核的 make 参数。*

在所有标准 make 参数设定完成后、实际调用 make 前运行。
扩展可修改以下数组：
- `common_make_params_quoted`：传给 make 的参数，例如 CROSS_COMPILE_COMPAT。
- `common_make_envs`：make 使用的环境变量。

### `extension_finish_config`
> *让扩展在配置完成前做最后的调整。*

在选定内核版本、确定软件包名等步骤后运行。
此钩子运行较晚，是完成配置前的最后一步。
只应修改由其他变量推导或允许用户设置的值。

### `extension_metadata_ready`
> *扩展元数据已就绪。*

实现可以读取和使用扩展管理器生成的元数据。
可用内容包括：
- `"${EXTENSION_MANAGER_TMP_DIR}/hook_point_calls.txt"`：按调用顺序列出已运行的钩子。
- 清单中的每个 hook_point 还有以下元数据文件。
  - `${EXTENSION_MANAGER_TMP_DIR}/hook_point.orig.md`：调用处的内联钩子文档，通常为 Markdown。
  - `${EXTENSION_MANAGER_TMP_DIR}/hook_point.compat`：兼容名称。
  - `${EXTENSION_MANAGER_TMP_DIR}/hook_point.exports`：已导出的环境变量。
  - `${EXTENSION_MANAGER_TMP_DIR}/hook_point.vars`：全部环境变量。
- `${defined_hook_point_functions}`：全部已定义的钩子函数与所属扩展的映射。
- `${hook_point_function_trace_sources}`：实际调用过的钩子函数与 BASH_SOURCE 信息的映射。
- `${hook_point_function_trace_lines}`：同一组函数对应的 BASH_LINENO 信息。
此钩子运行结束后会删除 `${EXTENSION_MANAGER_TMP_DIR}`。

### `extension_prepare_config`
> *用户配置已完成，允许扩展准备自己的配置。*

实现应保留已预设的变量，可以填补默认值或校验现有值。
在 user_config 之后调用。只应修改由其他变量推导或允许用户设置的值。

### `fetch_custom_uboot`
> *允许扩展获取额外的 U-Boot 源码。*

适用于下游 U-Boot 等构建。
在 `fetch_from_repo` 之后、实际编译 U-Boot 之前运行。

### `fetch_sources_tools`
> *下载构建主机所需的工具源码。*

在准备阶段调用，可用 fetch_from_repo 或其他方式取得所需工具的源码。

### `format_partitions`
> *格式化自行创建的分区。*

此时环回设备已经关联，${LOOP}p1 对应该设备的第一个分区，依此类推。

### `grub_early_config`
> 在早期配置 GRUB。

在 `configure_grub` 和清理 /boot/dtb* 之后调用。
此时尚未挂载 chroot（$MOUNT）。

### `grub_late_config`
> 在后期配置 GRUB。

在 grub-install 和 update-grub 后调用。
此时 chroot（$MOUNT）已挂载，接下来会运行合理性检查。

### `grub_pre_install`
> 安装 GRUB 并运行 update-grub 之前的最后调整机会。

此时 chroot（$MOUNT）已挂载。

### `host_dependencies_known`
> *构建主机的依赖已全部确定，但尚未安装。*

此时可读取 `${FINAL_HOST_DEPS}`，但修改不会生效。
此时已确定全部依赖，包括默认依赖及通过 `EXTRA_BUILD_DEPS` 数组追加的依赖，尚未安装。

### `host_dependencies_ready`
> *构建主机的全部依赖已安装。*

此时可读取 `${FINAL_HOST_DEPS}`，但修改不会生效。
全部依赖均已安装，包括默认依赖及通过 `EXTRA_BUILD_DEPS` 数组追加的依赖。系统时钟还未同步。

### `host_pre_docker_launch`
> *在主机上启动 Docker 容器前调用。*

扩展可向 DOCKER_EXTRA_ARGS 追加 Docker 参数。
每个数组元素应是一项完整参数，例如分别添加 "--env" 和 "MY_VAR=value"。
示例：DOCKER_EXTRA_ARGS+=("--env" "MY_VAR=value" "--mount" "type=bind,src=/a,dst=/b")
可用变量：
  - DOCKER_ARGS[@]：当前 Docker 参数，不要直接修改。
  - DOCKER_EXTRA_ARGS[@]：传给 docker run 的附加参数。
  - DOCKER_ARMBIAN_TARGET_PATH：容器中的路径（/armbian）。

### `image_specific_armbian_env_ready`
> *构建镜像时定制 armbianEnv.txt，只针对当前镜像，不修改 BSP。*

此时已存在 `"${SDCARD}/boot/armbianEnv.txt"`，可向其写入内容。

### `kernel_copy_extra_sources`
> *将额外的内核源码复制到正在编译的内核源码树。*

### `kernel_extra_create_patches`
> *在内核驱动补丁之后准备额外的内核补丁。*

在 kernel_drivers_create_patches（wifi-drivers）之后、实际应用补丁之前调用。由于这时已计算哈希，可以在此准备树外驱动等自定义补丁并放入 userpatches，而不改变内核版本或哈希。

### `kernel_make_config`
> *定制内核的 make 环境及参数。*

紧接在为内核编译调用 make 之前运行。
可以修改的数组：
  - common_make_envs[@]：通过 "env -i" 传入的环境变量，例如 CCACHE_REMOTE_STORAGE。
  - common_make_params_quoted[@]：make 命令参数，例如自定义编译选项。
可读取的变量：
  - KERNEL_COMPILER, ARCHITECTURE, BRANCH, LINUXFAMILY

### `late_family_config`
> *在最后阶段设置默认值或覆盖配置，主要用于确定 KERNELSOURCE、KERNELBRANCH、BOOTSOURCE 和 BOOTBRANCH 等值。*

### `mainline_kernel_decide_version`
> *根据板型系列或 KERNEL_MAJOR_MINOR 等信息选择 KERNELBRANCH。*

当板型系列使用主线内核（未设置 KERNELSOURCE），但尚未通过系列、板型或钩子确定 KERNELBRANCH（标签、分支或提交）时运行。钩子按常规顺序调用，最后一次赋值生效。
可在此执行下列操作：
- 内核处于候选发布阶段时，例如将 6.7 转为 tag:v6.7-rc7。
- 将某个或全部系列锁定到特定标签，例如将 6.6 转为 tag:v6.6.6。
- 更新 KERNELSOURCE，以适配尚未进入稳定内核 Git 树的较新候选版本。

### `post_aggregate_packages`
> *汇总软件包完成后调用。*

在汇总所有软件包列表后调用。
软件包还没安装，但选择结果已不能在此钩子中更改。

兼容旧版本时也称为：
- `user_config_post_aggregate_packages`

### `post_armbian_repo_customize_image`
> *在 post_customize_image 之后调用，仅在启用 Armbian 标准软件源时运行。*

此时所有软件源均已启用，包括 Armbian 仓库和自定义仓库。
可以在此从 Armbian 仓库安装软件包。

### `post_build_image`
> *镜像构建后的自定义钩子。*

成品 .img 已构建完成，尚未写入 SD 卡或其他目标设备。
- **注意**：早期版本用参数 $1 传入生成的镜像。
  - 现在通过环境变量 `${FINAL_IMAGE_FILE}` 提供。
这是调整 `$CARD_DEVICE` 的最后机会。

### `post_build_image_write`
> *镜像构建或写盘后的自定义钩子。*

成品 .img 镜像已经生成，并且可能已写入 SD 卡，之后调用。
镜像完整路径由 `${built_image_file}` 提供。

### `post_config_uboot_target`
> *配置 U-Boot 目标后、开始编译前进行额外准备。*

某些 U-Boot 目标在编译前需要额外的配置或预处理。
这是编译前修改 U-Boot .config 的最后机会。
也是修改局部数组 `uboot_cflags_array` 的唯一阶段。

### `post_create_partitions`
> *在全部分区创建完毕、尚未格式化时调用。*

### `post_customize_image`
> *customize-image.sh 执行后的钩子。*

在 customize-image.sh 完成且 overlay 已卸载后运行。
此时只启用发行版默认软件源，不可使用 Armbian 或自定义仓库。

兼容旧版本时也称为：
- `image_tweaks_post_customize`

### `post_determine_cthreads`
> *允许配置以编程方式调整 CTHREADS。例如，构建服务器可预留一个逻辑线程。*

在开始任何编译之前运行。

兼容旧版本时也称为：
- `config_post_determine_cthreads`

### `post_family_config`
> *允许配置覆盖板型系列或架构的默认值。*

加载系列配置（`sources/families/xxx.conf`）之后调用。
系列配置可能覆盖用户配置和板型配置。此钩子可再次调整相应值。

兼容旧版本时也称为：
- `config_tweaks_post_family_config`

### `post_family_config_branch_<branch>`
> *按内核分支覆盖板型系列或架构的默认值。*

在加载 `sources/families/xxx.conf` 并运行 `post_family_config()` 后调用。
可为不同分支定义各自的函数，避免在板型配置中为 $BRANCH 编写 case ... esac。

### `post_family_tweaks`
> *在 $LINUXFAMILY 的 family_tweaks 之后再定制。*

在根文件系统内的软件包安装完毕、额外服务启用之前运行。
可在安装结束后直接操作根文件系统（`${SDCARD}`）。

### `post_family_tweaks_bsp`
> *在 family_tweaks_bsp 后再次调整 BSP。*

可在板型和系列调整完毕后，由配置实现此钩子来修改 BSP。
可以向 `$destination` 写入文件，随后会一起打包。
还可向 `preinst_functions`、`postinst_functions` 和 `postrm` 数组追加函数。这些函数的内容会分别加入 preinst、postinst 和 postrm 脚本。

### `post_install_kernel_debs`
> *在安装内核和头文件之后追加处理。*

在 chroot 中已安装软件包、U-Boot、内核和头文件，但尚未安装 BSP 时运行。

### `post_post_debootstrap_tweaks`
> *在撤销重定向、移除 QEMU 并卸载 chroot 后运行。*

这是把 `${SDCARD}` 文件系统复制到最终介质前的最后修改机会。

兼容旧版本时也称为：
- `config_post_debootstrap_tweaks`

### `post_repo_customize_image`
> *在 post_customize_image 之后及软件源启用后调用。*

此时已启用包括自定义仓库在内的软件源，但不保证启用了 Armbian 仓库。
可以从默认 Debian、Ubuntu 仓库或自定义仓库安装软件包。
若需从 Armbian 仓库安装，请使用 post_armbian_repo_customize_image。

### `post_uboot_custom_postprocess`
> *在 uboot_custom_postprocess 后执行额外的 U-Boot 后处理。*

用于在编译和默认后处理完成后修改 U-Boot 二进制文件。

### `post_umount_final_image`
> *允许在卸载后追加镜像处理。*

卸载 `/root` 和 `/boot` 后调用。

兼容旧版本时也称为：
- `config_post_umount_final_image`

### `post_write_sdcard`
> *镜像写入 SD 卡后运行。*

镜像写入 `${device}` 之后、验证之前运行。
仍可设定 SKIP_VERIFY=yes 跳过验证。

### `post_write_uboot_platform`
> *仅在构建镜像时，执行自定义的 U-Boot 写入操作。*

在 `write_uboot_platform()` 后调用。
传入 `UBOOT_CHROOT_DIR`，即 chroot 中 U-Boot 目录的完整路径。
此钩子只会在构建系统内调用。
板端更新 U-Boot 时也会调用 `write_uboot_platform()`，例如使用 nand-sata-install，但不会触发此钩子。

### `pre_config_uboot_target`
> *配置和编译 U-Boot 目标前进行额外准备。*

某些 U-Boot 目标在编译前需要额外的配置或预处理。
例如可以替换 `${BIN_WORK_DIR}/python` 符号链接来更改 Python 版本。

### `pre_customize_image`
> *在 customize-image.sh 之前运行。*

在 `customize-image-host.sh` 运行之后、挂载覆盖层之前调用。
可用于与 `customize-image-host.sh` 相同的操作。
此时只启用发行版默认软件源，不能安装 Armbian 或自定义仓库中的软件包。
如果需要这些源，请使用 `post_armbian_repo_customize_image` 或 `post_repo_customize_image`。

兼容旧版本时也称为：
- `image_tweaks_pre_customize`

### `pre_install_distribution_specific`
> *在 install_distribution_specific 前执行自定义操作。*

在 `create_rootfs_cache`（解包缓存或从头创建基础根文件系统）之后、`install_distribution_specific`（安装发行版和板型专用应用）之前调用。

兼容旧版本时也称为：
- `config_pre_install_distribution_specific`

### `pre_install_kernel_debs`
> *在安装 Armbian 构建的内核 deb 软件包之前调用。*

可在此设置 `KERNELSOURCE='none'` 以跳过安装内核。

### `pre_package_kernel_headers`
> *在打包之前处理内核头文件。*

部分旧内核和厂商内核需要在打包前预处理生成的头文件。
使用该钩子就地修改 `${headers_target_dir}` 中的文件。
内核源码位于 `${kernel_work_dir}`。

### `pre_package_kernel_image`
> *在打包内核前处理 Image、uImage 或 zImage。*

部分旧内核和厂商内核需要在打包前预处理生成的 Image、uImage 或 zImage。
使用该钩子就地修改 `${kernel_pre_package_path}` 中的文件。
将使用的最终文件位于 `${kernel_image_pre_package_path}`，请勿更改该变量。

### `pre_package_uboot_image`
> *在 U-Boot 打包前追加最后的改动。*

此钩子供配置在板型或系列完成调整后再次处理 U-Boot 软件包。
可以向 `$destination` 写入文件，并纳入软件包。
可以向 `postinst_functions` 数组追加函数，函数内容会写入 postinst 脚本。

### `pre_prepare_partitions`
> *定制 mkfs 选项。*

可以在此更改 mkfs 参数及文件系统类型等设置。

兼容旧版本时也称为：
- `prepare_partitions_custom`

### `pre_umount_final_image`
> *在卸载前对镜像做最后的处理。*

卸载 `/root` 和 `/boot` 前调用。

兼容旧版本时也称为：
- `config_pre_umount_final_image`

### `pre_update_initramfs`
> *允许调整 initramfs 创建流程。*

rsync 完成目标文件同步后、调用 `update_initramfs` 前运行。上游在此将同步路径重复写成 `/root`，具体同步范围请以构建源码为准。

兼容旧版本时也称为：
- `config_pre_update_initramfs`

### `prepare_image_size`
> *允许按 $rootfs_size 动态计算镜像大小。*

在得到 `${rootfs_size}` 后、采用 `${FIXED_IMAGE_SIZE}` 前调用。
可在此根据 `rootfs_size` 确定 `FIXED_IMAGE_SIZE`。
`UEFISIZE` 设为 0 时不创建 UEFI 分区，也可指定所需的 MiB 大小。
这是设置 `USE_HOOK_FOR_PARTITION`=yes 并使用 create_partition_table 钩子创建分区表的最后机会。

兼容旧版本时也称为：
- `config_prepare_image_size`

### `prepare_root_device`
> *存储扩展可在此将根设备转换为映射设备。*

此时 ${rootdevice} 已定义，指向环回设备上的分区。映射根设备的扩展需要相应更新 rootdevice。

### `run_after_build`
> *构建结束后运行的钩子，例如更改 `$SRC` 的所有者。*

这是构建快结束时调用的最后几个钩子之一。
- **注意**：只有构建过程中未发生错误时才会运行。

### `uboot_make_config`
> *定制 U-Boot 的 make 环境。*

紧接在调用 make 编译 U-Boot 之前运行。
可以修改的数组：
  - uboot_make_envs[@]：通过 "env -i" 传入的环境变量，例如 CCACHE_REMOTE_STORAGE。

### `user_config`
> *调用用户覆盖配置。*

允许覆盖在其他地方设置的配置值。
