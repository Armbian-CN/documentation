# 扩展钩子

- 此文件由 armbian/build 仓库自动生成。

## 钩子

- 钩子按调用顺序列出。
- 可以[跳过/忽略/选择退出](/Developer-Guide_Extensions#opt-out-of-individual-hook-functions)单个/特定的钩子函数。

### `post_family_config`

> *给配置一个机会来覆盖系列/架构默认值*

在加载系列配置（`sources/families/xxx.conf`）后调用此钩子。由于系列可以
覆盖用户配置和板卡配置中的值，因此通常用于反过来覆盖这些值。

也称为（仅用于向后兼容）：

- `config_tweaks_post_family_config`

### `user_config`

> *使用用户覆盖调用函数*

允许覆盖在其他任何地方设置的配置值。如果存在，它会在加载 `lib.config` 文件后调用，
但在组装任何软件包列表之前。

### `extension_prepare_config`

> *允许扩展在用户配置完成后准备自己的配置*

实现者应该保留预设的变量值，但可以默认值和/或验证它们。这在 *之后* 运行
user_config。不要更改任何不来自其他变量或不是由用户配置的内容。

### `post_aggregate_packages`

> *用于最终用户覆盖，使用函数，在所有聚合完成后*

在聚合所有软件包列表后调用，在 `compilation.sh` 结束之前。软件包仍将在
此调用后安装，因此这是确认或更改任何软件包的最后机会。

也称为（仅用于向后兼容）：

- `user_config_post_aggregate_packages`

### `post_determine_cthreads`

> *给配置一个机会以编程方式修改 CTHREADS。例如，构建服务器可能使用 hyperthreads-1 效果更好。*

在早期调用，在任何编译工作开始之前。

也称为（仅用于向后兼容）：

- `config_post_determine_cthreads`

### `add_host_dependencies`

> *在安装主机依赖项之前运行*

您可以在此处将要安装的软件包添加到 ${EXTRA_BUILD_DEPS}，用空格分隔。

### `fetch_sources_tools`

> *获取工具和构建所需的主机端源代码*

早期运行以 fetch_from_repo 或以其他方式获取所需工具的源代码。

### `build_host_tools`

> *构建构建所需的主机端工具*

获取源代码后，构建构建所需的主机端工具。

### `pre_install_distribution_specific`

> *给配置一个机会在 install_distribution_specific 之前执行*

在 `create_rootfs_cache`（_准备基本 rootfs：解包缓存或从头创建_）之后调用，但
在 `install_distribution_specific`（_安装发行版和板卡特定应用程序_）之前。

也称为（仅用于向后兼容）：

- `config_pre_install_distribution_specific`

### `pre_install_kernel_debs`

> *在安装 Armbian 构建的内核 deb 软件包之前调用*

在这里 `unset KERNELSOURCE` 还不算太晚，可以避免内核安装。

### `post_install_kernel_debs`

> *允许配置对已安装的内核/头文件做更多操作*

在 chroot 中安装软件包、u-boot、内核和头文件后调用，但在安装 BSP 之前。
如果在此之后 `KERNELSOURCE`（仍然？）未设置，则不会安装 Armbian 构建的固件。

### `post_family_tweaks`

> *自定义由 $LINUXFAMILY 特定的 family_tweaks 所做的调整*

它在 rootfs 中安装软件包后运行，但在启用其他服务之前。它允许实现者
在安装软件包后访问 rootfs（`${SDCARD}`）的原始状态。

### `pre_customize_image`

> *在 customize-image.sh 之前运行*

在执行 `customize-image.sh` 之前和挂载 overlay 之前调用此钩子。因此，它可以用于
与 `customize-image.sh` 相同的用途，但没有 overlay。

也称为（仅用于向后兼容）：

- `image_tweaks_pre_customize`

### `post_customize_image`

> *post customize-image.sh 钩子*

在运行 customize-image.sh 脚本并卸载 overlay 后运行。

也称为（仅用于向后兼容）：

- `image_tweaks_post_customize`

### `post_post_debootstrap_tweaks`

> *在移除 diversions 和 qemu 以及卸载 chroot 后运行*

在将 `${SDCARD}` 文件系统复制到最终媒体之前，这是最后的机会。运行任何
chrooted 命令已经太晚了，因为支持的文件系统已经卸载。

也称为（仅用于向后兼容）：

- `config_post_debootstrap_tweaks`

### `pre_prepare_partitions`

> *允许 mkfs 的自定义选项*

更改 mkfs 选项、类型等的好时机。

也称为（仅用于向后兼容）：

- `prepare_partitions_custom`

### `prepare_image_size`

> *允许根据 $rootfs_size 动态确定大小*

在已知 `${rootfs_size}` 后调用，但在考虑 `${FIXED_IMAGE_SIZE}` 之前。这是
根据 `rootfs_size` 确定 `FIXED_IMAGE_SIZE` 的好地方。UEFISIZE 可以设置为 0 表示没有 UEFI 分区，或设置为 MiB 中的大小
以包含一个。这是设置 `USE_HOOK_FOR_PARTITION`=yes 然后实现 create_partition_table hook_point 的最后机会。

也称为（仅用于向后兼容）：

- `config_prepare_image_size`

### `post_create_partitions`

> *在创建所有分区后调用，但尚未格式化*

### `format_partitions`

> *如果您创建了自己的分区，这是格式化它们的好时机*

循环设备已挂载，因此 ${LOOP}p1 是它的第一个分区等。

### `pre_update_initramfs`

> *允许配置进入 initramfs 创建过程*

在 rsync 同步目标上的 `/root` 和 `/root` 后调用，但在调用 `update_initramfs` 之前。

也称为（仅用于向后兼容）：

- `config_pre_update_initramfs`

### `pre_umount_final_image`

> *允许配置在卸载之前进入镜像*

在卸载 `/root` 和 `/boot` 之前调用。

也称为（仅用于向后兼容）：

- `config_pre_umount_final_image`

### `post_umount_final_image`

> *允许配置在卸载后进入镜像*

在卸载 `/root` 和 `/boot` 后调用。

也称为（仅用于向后兼容）：

- `config_post_umount_final_image`

### `post_build_image`

> *自定义构建后钩子*

在构建最终的 .img 文件后调用，在它（可能）写入 SD 写入器之前。

- *注意*：此钩子过去接受一个参数（$1）用于生成的最终镜像。
    - 现在它作为环境变量 `${FINAL_IMAGE_FILE}` 传递
      这是修改 `$CARD_DEVICE` 的最后可能机会。

### `run_after_build`

> *构建后运行的函数钩子，例如更改 `$SRC` 的所有者*

真正是最后调用的钩子之一。构建已结束。恭喜。

- *注意：* 这仅在构建过程中没有错误时才会运行。

### `extension_metadata_ready`

> *元-元时间！*

实现此钩子以使用/处理扩展管理器提供的元数据。要处理的有趣内容：

- `"${EXTENSION_MANAGER_TMP_DIR}/hook_point_calls.txt"` 包含所有调用的钩子点列表，按顺序。
- 对于列表中的每个 hook_point，更多文件将具有关于该钩子点的元数据。
    - `${EXTENSION_MANAGER_TMP_DIR}/hook_point.orig.md` 包含调用站点的钩子文档（内联文档），
      希望是 Markdown 格式。
    - `${EXTENSION_MANAGER_TMP_DIR}/hook_point.compat` 包含钩子的兼容性名称。
    - `${EXTENSION_MANAGER_TMP_DIR}/hook_point.exports` 包含_导出的_环境变量。
    - `${EXTENSION_MANAGER_TMP_DIR}/hook_point.vars` 包含_所有_环境变量。
- `${defined_hook_point_functions}` 是_所有_定义的钩子点函数及其扩展信息的映射。
- `${hook_point_function_trace_sources}` 是所有钩子点函数的映射，_这些函数在构建期间真正被调用_
  及其 BASH_SOURCE 信息。
- `${hook_point_function_trace_lines}` 相同，但是 BASH_LINENO 信息。在此钩子完成后，
  `${EXTENSION_MANAGER_TMP_DIR}` 将被删除。


