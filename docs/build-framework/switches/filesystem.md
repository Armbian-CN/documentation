---
seo_title: "Armbian 文件系统与镜像构建选项"
description: "设置根文件系统、Btrfs、LUKS 加密、分区大小和卷标、扇区大小及镜像压缩。"
---

# 文件系统 { #filesystem }

配置根文件系统类型、加密、分区大小和卷标，以及成品镜像的压缩方式。

## 根文件系统 { #root-filesystem }

#### ROOTFS_TYPE

`string` · 默认：`ext4`

- `ext4`（默认）
- `f2fs`
- `btrfs`
- `nilfs2`
- `xfs`
- `nfs`

可使用默认 `ext4` 以外的根文件系统。如果选择 F2FS，须将 `FIXED_IMAGE_SIZE` 设为小于目标 SD 卡实际容量的值。

#### BTRFS_CHECKSUM

`string`

- `crc32c`
- `xxhash`
- `sha256`
- `blake2`

覆盖 `btrfs` 文件系统的默认[校验和算法](https://btrfs.readthedocs.io/en/stable/Checksumming.html)。未指定 `BTRFS_CHECKSUM` 时，由 `mkfs.btrfs` 自动选择，默认使用 `crc32c`。

!!! tip "选择校验和算法"

    设置 `BTRFS_CHECKSUM=blake2` 可获得更强的校验能力，但会增加 CPU 开销。

#### BTRFS_COMPRESSION

`string` · 默认：`zlib`

- `lzo`
- `none`
- `zlib`（默认）
- `zstd`

选择 `ROOTFS_TYPE=btrfs` 时，可指定 `btrfs` 的压缩方法和级别。默认使用 `zlib`。

!!! tip "压缩参数的生效范围"

    脚本不会校验压缩级别，例如会接受内核不支持的 `zlib:1234`。此选项只影响镜像创建时的压缩，不会更改 `/etc/fstab`。如果系统日常运行时也需要压缩，请自行设置挂载选项。对随机 I/O 密集的负载，较重的压缩算法可能明显降低性能。

#### BTRFS_ROOT_SUBVOLUME

`string`

使用 Btrfs 时，根目录 `/` 默认位于 `btrfs` 子卷 `@`。构建也会把该子卷设为默认挂载子卷，因此挂载镜像时不必指定 `subvol=@`。

使用 `BTRFS_ROOT_SUBVOLUME` 可为根文件系统指定其他子卷名称：

```sh
./compile.sh ROOTFS_TYPE=btrfs BTRFS_ROOT_SUBVOLUME=@root
```

#### CRYPTROOT_ENABLE

`string`

- yes
- no

LUKS（Linux Unified Key Setup）是用来加密块设备的规范，定义了磁盘上的数据格式及口令与密钥的管理规则。LUKS 通过 dm-crypt 模块使用内核的设备映射子系统。

```title="启用 LUKS 时需提供的其他参数"
CRYPTROOT_PASSPHRASE="MYSECRECTPASS"             # Mandatory, except with CRYPTROOT_AUTOUNLOCK
CRYPTROOT_AUTOUNLOCK="yes"                       # Default: no. Unattended unlocking with a keyfile; CRYPTROOT_PASSPHRASE is not used
CRYPTROOT_SSH_UNLOCK="yes"                       # Default: yes
CRYPTROOT_SSH_UNLOCK_PORT="2222"                 # Default: 2022
CRYPTROOT_MAPPER=armbian-root                   # Default: armbian-root
CRYPTROOT_PARAMETERS="custom cryptsetup options" # Default: --pbkdf pbkdf2
```

!!! tip "设置提示和注意事项"

    - 将用于 SSH 解锁的客户端**公钥**写入 `$USERPATCHES_PATH/dropbear_authorized_keys`，或由构建在 `output/images/*.key` 中生成密钥。不要将客户端私钥写入授权公钥列表。参见 [Dropbear 授权密钥说明](https://manpages.debian.org/trixie/dropbear-bin/dropbear.8.en.html)。
    - 如需从头配置加密，参见[论坛教程](https://forum.armbian.com/topic/15618-full-root-filesystem%C2%A0encryption%C2%A0on-an-armbian-system-new-replaces-2017-tutorial-on-this-topic/)。
    - 此功能在部分发行版中可能无法正常工作。
    - `CRYPTROOT_MAPPER` 名称可能影响并行镜像构建。
    - `CRYPTROOT_PARAMETERS` 中不能含有 `=`，选项用空格分隔。
    - `CRYPTROOT_AUTOUNLOCK` 将加密密钥写入 `/etc/rootfs.key`。
    - 使用 `CRYPTROOT_AUTOUNLOCK` 时，构建仅使用生成的密钥文件格式化根文件系统，不使用 `CRYPTROOT_PASSPHRASE`。
    - 启用 `CRYPTROOT_AUTOUNLOCK` 时，同一镜像的所有副本在初始状态下共用卷密钥。首次启动时，`armbian-luks-rekey` 会为每个安装生成独立密钥文件，并用新的卷密钥对根文件系统在线重新加密。在此期间系统可能较慢，登录提示和桌面通知会显示进度。重启后会继续重新加密，更换密钥后才会执行分区扩容。
    - 更换密钥需要 LUKS2（默认）。如果根文件系统使用 LUKS1（在 `CRYPTROOT_PARAMETERS` 中指定 `--type luks1`），会保留原镜像的密钥。
    - 登录提示消失后，请检查日志最后是否为 `done`，确认已完成更换。服务在跳过更换时（如使用 LUKS1）也会自行关闭。失败时仍可用原镜像密钥解锁，常见原因是 `/boot` 空间不足，见 `BOOTSIZE`。下次启动会再次尝试。
    - `CRYPTROOT_AUTOUNLOCK` 可避免多个镜像副本继续共用同一卷密钥，但密钥在未加密的 `/boot` 分区中的 initramfs 里，无法防范磁盘被盗后读取数据。需要防范此类风险时，请关闭自动解锁并设置 `CRYPTROOT_PASSPHRASE`。用 `CRYPTROOT_SSH_UNLOCK` 可通过 SSH 输入口令。

```bash title="检查首次启动时的卷密钥更新"
systemctl is-enabled armbian-luks-rekey          # disabled: finished or skipped
sudo tail -n 3 /var/log/armbian-luks-rekey.log   # last line: "<date> | done"
```

## 分区、大小与卷标 { #partitions-sizes-and-labels }

#### SECTOR_SIZE

数值

- `512`（默认，适用于 SD 卡、eMMC 等）。
- `4096`（用于 UFS，需要 util-linux 高于 2.41；上游在 Debian Trixie 构建主机上测试过）。

镜像分区和挂载时，构建框架向 `sfdisk --sector-size` 和 `losetup -b` 传入逻辑扇区大小，以便针对目标介质对齐分区表。SD 卡、eMMC 及多数介质使用默认的 `512`。只为使用 4 KiB 扇区的 UFS 设备设为 `4096`，并确保构建主机的 util-linux 高于 2.41。

#### UEFISIZE

`integer`（MiB）· 默认：`0`

设置 EFI 系统分区（ESP）的大小，单位为 MiB。x86 和部分 ARM64 板型从 UEFI 启动时，引导加载程序位于此分区。`0` 表示不创建该分区，适用于多数从 U-Boot 启动的 Armbian 板型。GRUB 镜像默认使用 512 MiB。要在 GRUB 镜像中创建独立的 `/boot`，可设置 `BOOTFS_TYPE=ext4` 或 `ext2`，并设置 `BOOTSIZE`，此时 ESP 挂载到 `/boot/efi`。若启用 `CRYPTROOT_ENABLE=yes` 且没有单独的 `/boot`，ESP 就是 `/boot`；大小由 `BOOTSIZE` 决定，并可由 `UEFISIZE` 覆盖。此处 `BOOTSIZE` 为 1 至 8 时使用默认的 512 MiB。

#### BIOSSIZE

`integer`（MiB）· 默认：`0`

传统 BIOS 启动分区的大小，单位为 MiB。只有在 GPT 镜像还要通过旧式 x86 BIOS 或 CSM 启动时，才需要这个小分区容纳 GRUB 核心。默认 `0` 表示不创建，适用于 UEFI 或多数 ARM 板型。MBR 分区表不接受非零值。

#### BOOTSIZE

`integer` · 默认：`256`（需要独立的 `/boot` 时）

指定独立 `/boot` 分区的大小。根文件系统无法放置启动文件时（例如 `ROOTFS_TYPE` 为 Btrfs、F2FS、NILFS2 等），或板型要求独立启动分区时，会创建该分区。GRUB 镜像在 `BOOTFS_TYPE` 为 `ext4` 或 `ext2` 时也会创建，详见 `UEFISIZE`。若 GRUB 镜像启用 `CRYPTROOT_ENABLE=yes` 且没有独立的 `/boot`，则由 `BOOTSIZE` 设置作为 `/boot` 的 ESP 大小。桌面镜像要留出两份 initramfs 的空间，可设 `BOOTSIZE=2048`，空间不足可能导致 CRYPTROOT_AUTOUNLOCK 首次启动时更换卷密钥失败。部分板型会覆盖此值。需要启动分区但未设置或所设值过小时，框架会回退到默认的 256。

#### FIXED_IMAGE_SIZE

`integer`

将成品镜像固定为指定大小（单位按框架的镜像大小选项处理）。默认只分配足以容纳根文件系统的空间。如果要匹配特定存储卡、预留空间，或使用需要预设镜像大小的 F2FS，可设置此选项。

#### EXTRA_ROOTFS_MIB_SIZE

`integer` · 默认：`0`

在框架按根文件系统内容计算出的分区大小上，再增加指定的 MiB 空间。适用于首次启动需要新增软件包、日志或数据的场景，不必用 `FIXED_IMAGE_SIZE` 固定整个镜像。

#### BOOT_FS_LABEL

`string` · 默认：`armbi_boot`

为独立的 `/boot` 分区写入文件系统卷标，使 `/etc/fstab` 和启动脚本可以引用稳定的名称，而不依赖可能改变的设备节点。一般使用默认的 `armbi_boot`；板型的引导加载程序或外部工具有指定要求时才覆盖。

#### ROOT_FS_LABEL

`string` · 默认：`armbi_root`

为根分区写入文件系统卷标，使系统和内核命令行可以通过 `root=LABEL=...` 定位根分区，而不依赖随板型和适配器变化的设备路径。通常保留 `armbi_root`，只有下游工具明确要求特定卷标时才更改。

#### UEFI_FS_LABEL

`string` · 默认：`armbi_efi`

FAT32 格式的 EFI 系统分区卷标。由于 FAT32 卷标不区分大小写且通常用大写，构建会在运行 `mkfs.fat` 前转成大写，例如 `armbi_efi` 最终显示为 `ARMBI_EFI`。Windows 或 macOS 用户挂载该卡时会看到此卷标。

#### UEFI_MOUNT_POINT

`string` · 默认：`/boot/efi`

EFI 系统分区在镜像中的挂载目录，也是写入 `/etc/fstab` 的路径。通常是 `/boot/efi`。例如 Raspberry Pi 会将其设为 `/boot/firmware`，因为引导加载程序和配置在那里。应按板型的固件布局设置。

#### UEFI_MOUNT_POINT_SKIP_FSTAB

`string` · 默认：`no`

控制是否为 EFI 分区在 `/etc/fstab` 中写入生效条目。设为 `no` 时正常自动挂载；设为 `yes` 时，框架会注释该条目。如果固件直接访问 ESP、不应由系统自动挂载，或要自行管理挂载，可使用此项。

#### CHECK_LOOP_FOR_SIZE

`string` · 默认：`yes`

防止环回设备刚连接、内核还没报告实际大小时继续构建，否则可能生成截断或损坏的镜像。默认 `yes` 会等待并核对设备报告的大小。只有确认主机检查异常且接受取消此项保护时，才设为 `no`。

#### FORCE_BOOTSCRIPT_UPDATE

`string`

- yes | no

- yes：板级支持包升级时强制更新启动脚本。

默认情况下，启动脚本（`boot.cmd` 或 `boot.scr`）安装后允许用户编辑，升级板级支持包时会保留本地改动。设为 `yes` 后，每次升级都会覆盖脚本。部分板型要求启动脚本与软件包同步并已设置此项，一般无需手动更改。

## 镜像压缩 { #image-compression }

#### SKIP_COMPRESSING

以逗号或空格分隔的文件扩展名列表

- 例如 `iso,qcow2`：即使 `COMPRESS_OUTPUTIMAGE` 启用了 `xz` 或 `zstd`，也不压缩这些格式。
- 空值（默认）：压缩所有适用格式。

全局设置由逗号或空格分隔的扩展名列表，用于在 `COMPRESS_OUTPUTIMAGE` 启用了 `xz` 或 `zstd` 的情况下跳过匹配的镜像格式。若设置了 `sha`，仍会生成校验和。可用于要直接导入虚拟化软件的 `qcow2`，或作为虚拟光驱挂载的 `iso`，省去使用前的解压步骤。

#### COMPRESS_OUTPUTIMAGE

以逗号分隔的列表

选择分发镜像时的后处理步骤，包括校验和、GPG 签名及压缩。用逗号分隔下方的选项。如果留空或设为 `no`，框架回退到 `sha,img`，生成未压缩镜像及 SHA-256 校验和。加入 `xz` 或 `zstd` 可压缩镜像，加入 `gpg` 可签名，压缩级别可用下方的嵌套选项调节。

- sha：生成镜像的 SHA-256 校验和。
- gpg：用 GPG 对镜像签名。
- xz：使用 xz 格式压缩镜像。
  - **IMAGE_XZ_COMPRESSION_RATIO**（0–9）：xz 压缩级别。未设置时由主机条件决定，稳定构建（`BETA=no`）则强制设为 `0`。级别越高，可能消耗越多内存。
- zstd：使用 zstd 格式压缩镜像。
  - **ZSTD_COMPRESSION_LEVEL**（1–22）：zstd 压缩级别。未设置时按主机条件选择，通常从 `9` 起，在有更多线程与内存时可到 `22`。较高的级别可能消耗更多内存。

#### IMAGE_XZ_MEMLIMIT

`string` · 默认：约 10 GiB

通过 `xz --memlimit-compress` 为镜像压缩设置内存硬上限，让编码器在内存不足时自动降低线程数。框架通常使用约 10 GiB；主机可用内存更少时会自动调低。资源有限的主机可显式设为 `4GiB` 等值；内存充足时也可提高，以增加 xz 的并行度。

#### ROOTFS_COMPRESSION_RATIO

`integer` · 默认：`5`

打包根文件系统 tar 包时的 zstd 压缩级别。普通构建默认使用较快的 `5`。生成供多次构建复用的根文件系统缓存产物时，级别提高为 `15`，以更多 CPU 时间换取更小的下载包。可按本地归档大小与构建速度的需要上调或下调。

#### COMPRESS_MAX_THREADS

`integer` · 默认：`16`

xz 或 zstd 压缩镜像与根文件系统时的线程上限。构建通常使用主机可用线程，最多 `16`；更高的线程数通常增加内存占用，但缩短的时间有限。可调低以保留 CPU 和内存，也可在资源充足的主机上调高。非数值或零值会回退到默认 `16`。
