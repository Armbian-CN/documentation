# 构建命令

### kernel

构建内核和设备树（如适用）并将其放置到 `output/debs`

用法：
```bash
./compile.sh kernel BOARD=nanopi-r5c BRANCH=edge
```

### kernel-config

自动调用内核的 `make menuconfig`（添加或删除模块或功能）

用法：
```bash
./compile.sh kernel-config BOARD=nanopi-r5c BRANCH=edge
```

### dts-check

验证 dts 文件并改进板卡和补丁开发的整体情况。

此选项根据设备树绑定验证所选板卡的 dts/dtb 文件，并将验证日志输出给用户。在添加新板卡、开发或改进 dts 文件时可以使用。

用法：
```bash
./compile.sh dts-check BOARD=nanopi-r5c BRANCH=edge 
```
### inventory-boards

输出每行一个板卡的 CSV 清单。

将 `TARGETS_FILE` 设置为不存在的文件，因此使用 `default-targets.yaml`（因此每个人的列表相同，除了 userpatched-boards）

用法：
```bash
./compile.sh inventory-boards
```
输出 /info/boards-inventory.csv

### kernel-dtb

仅构建 DTB 并输出完整的预处理 dts 源

将相关板卡的预处理 DTS 源输出到 `output/`
还输出相同的预处理 DTS 源，通过 `dtc` 运行，使用输入和输出 DTS 格式进行"标准化"比较

用法：
```bash
./compile.sh kernel-dtb BOARD=xxxxx BRANCH=edge
```

### uboot-patch

为 u-boot 创建补丁文件。

输出的补丁文件写入
**output/patch/u-boot-${LINUXFAMILY}-${[BRANCH](https://docs.armbian.com/Developer-Guide_Build-Switches/#user-space)}.patch**。
要在后续构建中使用它们，必须将它们复制到 patch/u-boot 目录中的相应目录。
参见：[用户提供的补丁](https://docs.armbian.com/Developer-Guide_User-Configurations/#user-provided-patches)

工作树和索引中的任何未提交更改都会被提交以建立干净的工作树。
最好在运行 `uboot-patch` 时没有未提交的更改。

如果上述指定的输出路径存在现有补丁文件，可能会在继续工作之前应用它。

当提示 `Press <ENTER\> after you are done editing in ${pwd}` 出现时，在单独的窗口中，导航到指定目录并进行任何所需的更改。
更改完成后，返回到运行 `uboot-patch` 命令的窗口并按 `<ENTER>`。

将显示一个用于重现对 u-boot 树所做的更改的补丁，并提示"Are you happy with this patch?"。
您可以响应
`yes` 以按原样接受补丁并生成输出补丁文件，
`stop` 以中止命令而不生成输出补丁文件，
或任何其他内容以循环返回，进行进一步更改。

与其在运行 `uboot-patch` 时创建它们，新的设备树文件应该在 `patch/u-boot` 下的相关 `dt` 目录中创建，新的 _defconfig 文件应该在 `patch/u-boot` 下的相关 `configs` 目录中创建。
虽然如果在运行 `uboot-patch` 时创建这些新文件，`uboot-patch` 命令会将它们添加到补丁中，但这不是添加这些文件的首选方法。

### rewrite-uboot-patches

准备 git，将补丁应用到 git，然后从 git 重写它们
与内核相同，它对无 mbox 的补丁进行 git 考古等。

注意：应设置 MAINTAINER 和 MAINTAINEREMAIL。

- 还添加了 uboot-patches-to-git 别名，但我认为重写更有用。
- 重构内核和 uboot 的通用配置函数。

用法：
```bash
./compile.sh rewrite-uboot-patches BOARD=xxxx BRANCH=edge 
```

### rewrite-kernel-patches

准备 git，将补丁应用到 git，然后从 git 重写它们
与内核相同，它对无 mbox 的补丁进行 git 考古等。

用法：
```bash
./compile.sh rewrite-kernel-patches BOARD=xxxx BRANCH=edge 
```

### targets

生成包含 URL、分支和提交哈希组合的 output/info/git_sources.json 文件。

为所有设备生成文件的最简单方法是运行 `./compile.sh targets`。然后，在发布时，我们将 output/info/git_sources.json 文件复制到 config/sources/git_sources.json。复制文件后，文件中的哈希信息将用于获取指定分支而不是标签或提交的 git 仓库的资源。

用法：
```bash
./compile.sh targets
```
