---
seo_title: "Armbian 存储配置：eMMC、ZFS 与 NFS"
description: "使用 armbian-config 将 Armbian 安装到 eMMC、SATA 或 NVMe，并配置 ZFS、NFS 和只读根文件系统。"
comments: true
---

# 存储 { #storage }


安装到内部存储，配置 ZFS、NFS 和只读根文件系统

## 安装 { #install }


将正在运行的系统安装到内部存储


<!--- header START from tools/include/markdown/STO001-header.md --->
- 复制当前运行的操作系统。
- 保留系统设置、配置、已安装的软件包及用户数据。
- 可将现有系统迁移到内部或外部存储。

此选项将**正在运行的 Armbian 系统**迁移到另一块存储设备，例如 eMMC、SSD 或 USB 存储设备。系统设置、软件包和用户数据会一并复制。

<!--- header STOP from tools/include/markdown/STO001-header.md --->


~~~ bash title="安装"
armbian-config --cmd STO001
~~~


## 下载并写入镜像 { #download-and-flash }


下载全新的官方 Armbian 镜像并写入目标设备


<!--- section image START from tools/include/images/FLASH1.png --->
![下载并写入镜像](/images/FLASH1.png)
<!--- section image STOP from tools/include/images/FLASH1.png --->


<!--- header START from tools/include/markdown/FLASH1-header.md --->
可以用这个工具完成以下操作：

- 将 Armbian 安装到内部 **eMMC、SSD 或其他存储设备**。
- 为受支持板型制作**可启动的 SD 卡或 U 盘**。
- **重新写入全新镜像**以恢复系统。
- 切换**系统版本、内核分支或预装应用组合**。
- 为开发、测试和自动化快速进行可重复的部署。

<!--- header STOP from tools/include/markdown/FLASH1-header.md --->


~~~ bash title="下载并写入镜像"
armbian-config --cmd FLASH1
~~~


<!--- footer START from tools/include/markdown/FLASH1-footer.md --->

<!--- footer STOP from tools/include/markdown/FLASH1-footer.md --->


~~~ bash title="移除缓存的镜像"
armbian-config --cmd FLASH2
~~~



## 更新 LUKS 卷密钥 { #luks-re-key }


为加密的根文件系统生成新的卷密钥


~~~ bash title="更新 LUKS 卷密钥"
armbian-config --cmd LUKS01
~~~


~~~ bash title="查看 LUKS 卷密钥更新进度"
armbian-config --cmd LUKS02
~~~



## 只读文件系统 { #read-only-fs }


启用只读根文件系统


<!--- header START from tools/include/markdown/ROO001-header.md --->
只读模式通过 overlayroot 在根文件系统上方添加临时可写层。运行时的修改写到内存或其他可写存储，底层系统保持原样。重启后，系统恢复到原始状态。适合自助终端、专用设备、基于 SD 卡的系统，以及需要提高耐久性和便于恢复的场景。

<!--- header STOP from tools/include/markdown/ROO001-header.md --->


~~~ bash title="启用只读根文件系统"
armbian-config --cmd ROO001
~~~


~~~ bash title="禁用只读根文件系统"
armbian-config --cmd ROO002
~~~



## NFS


启用网络文件系统（NFS）支持


~~~ bash title="启用 NFS 支持"
armbian-config --cmd NETF01
~~~


~~~ bash title="禁用 NFS 支持"
armbian-config --cmd NETF02
~~~



#### NFS 服务端 { #nfs-server }


启用 NFS 守护进程


~~~ bash title="启用 NFS 服务端"
armbian-config --cmd NETF04
~~~


~~~ bash title="配置 NFS 守护进程"
armbian-config --cmd NETF05
~~~


~~~ bash title="移除 NFS 守护进程"
armbian-config --cmd NETF06
~~~


~~~ bash title="查看 NFS 服务端客户端"
armbian-config --cmd NETF07
~~~





#### 查找 NFS 服务器 { #find-nfs-servers }


查找子网中的 NFS 服务器并挂载共享


~~~ bash title="查找 NFS 服务器"
armbian-config --cmd NETF09
~~~


~~~ bash title="查看并管理 NFS 挂载"
armbian-config --cmd NETF10
~~~



## ZFS


启用 ZFS 文件系统支持


<!--- section image START from tools/include/images/ZFS001.png --->
![ZFS](/images/ZFS001.png)
<!--- section image STOP from tools/include/images/ZFS001.png --->


<!--- header START from tools/include/markdown/ZFS001-header.md --->
ZFS 是面向数据完整性和可扩展性的高性能文件系统与卷管理器。它支持写时复制快照、原生压缩、数据去重、自动修复和存储池管理。ZFS 最初由 Sun Microsystems 开发，可用于可靠地管理大量数据。

启用 ZFS 支持时，Armbian 会检查当前内核是否兼容，按需安装匹配的内核头文件，并自动构建 ZFS DKMS（动态内核模块支持）模块。

=== "调整 ARC 缓存"

    **ARC（自适应替换缓存）**是 ZFS 的缓存机制。

    **建议设置**
    
    - **ARC 最小值**：内存的 1/8。
    - **ARC 最大值**：内存的 1/2。

    对于内存受限的 ARM 设备（1 至 2 GB 内存）：
    
    - 可考虑将 ARC 限制在 256 至 512 MB，为应用留出内存。
    - ARC 最大值设为 0 时使用自动上限，小内存系统可能需要显式限制。

    **影响**
    
    - 提高 ARC 上限有助于加快读取常用数据。
    - 上限过高可能导致系统频繁使用交换空间，降低性能。

=== "调整脏数据上限"

    **脏数据**是已经修改但尚未写入磁盘的数据。

    **建议设置**
    
    - 内存的 **4%**，或 ARC 大小的 4%，取较小值。

    **影响**
    
    - 上限较高有助于提高写入性能，但断电时可能丢失更多尚未写入的数据。
    - 上限较低可减少断电时的数据损失，但会增加磁盘写入频率。

=== "调整 TXG 超时"

    **TXG（事务组）**的超时设置影响 ZFS 将更改写入磁盘的频率。

    **建议设置**
    
    - **5 秒**（默认）。

    **范围：**1 至 30 秒。

    **影响**
    
    - 较低值（1 至 3 秒）：未写入数据较少，写盘更频繁，性能可能下降。
    - 较高值（10 至 30 秒）：可能提高性能，但断电时未写入数据可能更多。

=== "压缩"

    ZFS 压缩对应用透明，并可通过减少 I/O 改善性能。

    **可选值**
    
    - **lz4**：速度快，压缩率适中，适用于多数场景。
    - **zstd**：压缩率更高，CPU 开销略高。
    - **gzip**：压缩率高，速度最慢。
    - **off**：关闭压缩。

    **注意：**此设置只影响新建的数据集，现有数据集保留原有压缩设置。

=== "应用配置"

    配置保存在 `/etc/modprobe.d/zfs.conf`，重新加载 ZFS 模块后生效：

    ```bash
    # Option 1: Reboot (simplest)
    reboot

    # Option 2: Reload module (requires exporting all ZFS pools)
    zpool export -a
    rmmod zfs
    modprobe zfs
    ```

=== "恢复默认设置"

    调优界面的「恢复默认设置」选项会：

    - 移除 `/etc/modprobe.d/zfs.conf` 中的自定义配置。
    - 将所有参数恢复为 ZFS 默认值。
    - 需要重新加载模块才会生效。

=== "导入存储池"

    可导入当前未挂载的 ZFS 存储池，常见场景包括：

    - 在不同系统之间迁移存储池。
    - 启动另一个系统，访问现有的 ZFS 存储池。
    - 存储池已导出，需要重新导入。

    **导入选项**

    - **扫描**：列出可导入的全部存储池。
    - **按原挂载点导入**：池中的数据集挂载到原先配置的位置。
    - **使用备用挂载点导入**：数据集挂载到自定义根目录下。

    **强制导入**

    导入功能使用 `-f` 强制导入，用于处理：

    - 系统之间的 HostID 不匹配。
    - 存储池状态异常。
    - 存储池仍标记为在其他系统上活动。仅在确认其他系统不再使用此存储池时执行。

    **备用挂载点**

    指定备用根目录（`altroot`）导入时：

    - 数据集会挂载到指定路径下，例如 `/mnt/pool`。
    - 存储池原有的挂载点设置会保留。
    - 适合临时访问和恢复场景。

    **注意：**默认使用存储池原有的挂载点，以获得较好的兼容性。

<!--- header STOP from tools/include/markdown/ZFS001-header.md --->


~~~ bash title="启用 ZFS"
armbian-config --cmd ZFS001
~~~


<!--- footer START from tools/include/markdown/ZFS001-footer.md --->
##### 主要功能 { #key-features }

###### 数据完整性 { #data-integrity }
- **写时复制（CoW）**：将修改写到新位置，避免覆写正在使用的数据。
- **校验和**：检测静默数据损坏（位腐烂），可在存在健康冗余副本时修复。

###### 存储管理 { #storage-management }
- **存储池**：动态管理全部存储空间，无需传统的固定分区规划。
- **快照与克隆**：可快速生成时间点副本，初始复用现有数据块，后续改动可能增加占用。

###### 性能和扩展性 { #performance-scalability }
- **压缩与去重**：可以减少存储占用，实际开销取决于数据和硬件。
- **动态条带化与缓存**：将数据分布到多个磁盘，以优化读写速度。

###### 安全与保护 { #advanced-security }
- **原生加密**：支持数据集级加密。
- **RAID-Z**：提供带冗余的磁盘阵列布局，用于避免传统 RAID 写入空洞问题。


<!--- footer STOP from tools/include/markdown/ZFS001-footer.md --->


~~~ bash title="移除 ZFS 支持"
armbian-config --cmd ZFS002
~~~


~~~ bash title="调整 ZFS 参数"
armbian-config --cmd ZFS003
~~~


~~~ bash title="导入 ZFS 存储池"
armbian-config --cmd ZFS004
~~~





## 内存 { #memory }


启用内存管理功能


<!--- section image START from tools/include/images/MEM001.png --->
![内存管理](/images/MEM001.png)
<!--- section image STOP from tools/include/images/MEM001.png --->


<!--- header START from tools/include/markdown/MEM001-header.md --->
ZRAM 是 Linux 内核的压缩内存块设备。它把页面压缩后保存在 RAM 中，以一定的 CPU 开销换取更多可用内存。在内存有限的设备上，它有助于提高响应速度并缓解内存耗尽。

启用时，如果系统尚未安装 `zram-config`，Armbian 会安装该软件包，启用 `armbian-zram-config` 服务，并设置适合 ZRAM 交换空间的 `swappiness`。

*主要功能*

- **内存压缩**：通过对应用透明的 ZRAM 交换空间扩展可用内存。
- **并行压缩**：多个 ZRAM 设备可利用多个 CPU 核心。
- **选择算法**：按硬件需要选用 lzo、lz4、zstd 或 lzo-rle。
- **交换调优**：根据 ZRAM 在内存中工作的特点调整 `swappiness`。
- **扩展交换空间**：可以设置大于物理内存的逻辑交换容量。
- **默认设置**：按物理内存大小选择初始参数。

---

适用于内存有限，且磁盘交换会产生大量 I/O 的 ARM 单板计算机、小型 PC 和服务器。

<!--- header STOP from tools/include/markdown/MEM001-header.md --->


~~~ bash title="启用内存管理"
armbian-config --cmd MEM001
~~~


<!--- footer START from tools/include/markdown/MEM001-footer.md --->
=== "建议设置"

    系统会根据物理内存大小自动选择设置：

    | 系统内存 | ZRAM 大小 | 物理内存限制 | Swappiness |
    |--------|-----------|--------------|------------|
    | 小于 4 GB | 50% | 50% | 100 |
    | 4 GB 及以上 | 25% | 25% | 80 |

    - **设备数量上限**：按 CPU 核心数设置，最多 8 个。
    - **算法**：lzo 通常适合 ARM，lz4 在 x86 上速度较快，zstd 压缩率较高、速度较慢。

=== "调优参数"

    - **ZRAM 比例**（10–300%）：逻辑交换空间相对于物理内存的大小。对 2 GB 的主机，50% 对应 1 GB 的逻辑交换空间。数据可压缩时，占用的物理 RAM 会少于逻辑容量。
    - **物理内存限制**（10–100%）：限制 ZRAM 实际使用的物理内存，通常与 ZRAM 百分比相匹配。
    - **Swappiness**（1–100）：控制内核使用 ZRAM 交换的倾向。上游在此建议 ZRAM 用 80–100，磁盘交换的默认值为 60。
    - **设备数量上限**（1–8）：ZRAM 设备数，通常按 CPU 核心配置，以利用并行压缩。

=== "故障排查"

    - **ZRAM 未运行**：检查 `systemctl status armbian-zram-config` 和 `swapon --show`。
    - **CPU 占用高**：内存压力大时可能出现。可降低 `ZRAM_PERCENTAGE` 或改用 `lzo`。
    - **仍然发生内存不足**：可考虑增大 `ZRAM_PERCENTAGE`。上游针对读取为主的负载给出的上限示例为 200–300%。
    - **不支持指定算法**：运行 `cat /sys/block/zram0/comp_algorithm` 查看可用算法。
    - **修改未生效**：运行 `systemctl restart armbian-zram-config` 或重启。

=== "高级配置"

    更高级的设置可以直接编辑 `/etc/default/armbian-zram-config`：

    ```sh
    # Backup first
    cp /etc/default/armbian-zram-config /etc/default/armbian-zram-config.bak

    # Edit configuration
    nano /etc/default/armbian-zram-config

    # Restart to apply
    systemctl restart armbian-zram-config
    ```

    **ZRAM 后备设备**：适用于有高速 NVMe 存储的系统。

    ```sh
    # Add to /etc/default/armbian-zram-config
    ZRAM_BACKING_DEV=/dev/nvme0n1p4
    ```

    **监控**

    ```sh
    # Check compression ratio
    echo "scale=2; $(cat /sys/block/zram0/orig_data_size) / $(cat /sys/block/zram0/compr_data_size)" | bc

    # Monitor swap usage
    watch -n 1 'swapon --show && free -h'
    ```

=== "配置文件与查看命令"

    - **`/etc/default/armbian-zram-config`**：ZRAM 主配置文件。
    - **`/etc/sysctl.d/99-armbian-memory.conf`**：交换倾向和虚拟内存参数。
    - **`zramctl`**：查看 ZRAM 设备详细统计信息。
    - **`swapon --show`**：显示已启用的交换设备，包括 ZRAM。

<!--- footer STOP from tools/include/markdown/MEM001-footer.md --->


~~~ bash title="内存管理"
armbian-config --cmd MEM002
~~~


~~~ bash title="调整内存参数"
armbian-config --cmd MEM003
~~~




## 调优方案 { #tuning-profile }


针对设备用途调整内核和 CPU 设置


<!--- section image START from tools/include/images/TUNE01.png --->
![调优方案](/images/TUNE01.png)
<!--- section image STOP from tools/include/images/TUNE01.png --->


<!--- header START from tools/include/markdown/TUNE01-header.md --->
Armbian 默认设置面向从存储卡启动、内存只有几百 MB 的单板计算机。为了减少卡上的擦写，系统将回写延后两分钟，让多次小写入合并，并优先将交换页面压缩到内存中，以减少对磁盘交换设备的依赖。

同一套用户空间也可在配有 NVMe 的多核构建服务器、NAS 和桌面设备上运行。对于有几十 GB 页缓存的主机，两分钟可能积累大量待回写数据。要求数据落盘的操作必须先等待回写完成。相关进程可能陷入不可中断的等待，CPU 在此期间基本空闲。

调优方案用于让配置匹配设备的实际用途。

*调优范围*

- **交换倾向**：内核将匿名页面换出内存的倾向。
- **脏数据上限**：写入进程被限速前可积累的待回写数据量。
- **回写间隔**：回写线程多久运行一次，以及页面变脏多久后可被回写。
- **日志提交间隔**：ext4 批量处理元数据、提交到磁盘的间隔。
- **CPU 能耗与性能偏好**：控制处理器在功耗和性能之间的取舍。

---

**无需重启。** 设置会立即应用并持久化。内核参数通过 `sysctl` 应用，并写入 `/etc/sysctl.d/`；文件系统提交间隔通过重新挂载应用，并写入 `/etc/fstab`；CPU 偏好直接应用，并由 systemd 单元在启动时设置。执行 `reset` 可用相同方式恢复发行版默认值。

<!--- header STOP from tools/include/markdown/TUNE01-header.md --->


~~~ bash title="应用调优方案"
armbian-config --cmd TUNE01
~~~


<!--- footer START from tools/include/markdown/TUNE01-footer.md --->
=== "方案列表"

    | 方案 | 用途 | Swappiness | 脏数据上限 | 回写间隔 | ext4 提交间隔 | CPU 偏好 |
    |---------|-----|------------|-------------|-----------|-------------|----------|
    | `sbc` | 从 SD 卡或 eMMC 启动 | 100 | 内存的 20% | 120 秒 | 120 秒 | power |
    | `balanced` | 通用 | 60 | 内存的 20% | 5 秒 | 5 秒 | default |
    | `desktop` | 交互式使用 | 10 | 10%，最多 2 GiB | 5 秒 | 15 秒 | balance_performance |
    | `builder` | 在 SSD 或 NVMe 上编译、运行 CI | 1 | 10%，最多 4 GiB | 5 秒 | 30 秒 | performance |
    | `nas` | 文件服务器 | 10 | 20%，最多 8 GiB | 15 秒 | 30 秒 | balance_power |

    `sbc` 最接近 Armbian 以往的默认设置。如果设备从存储卡启动，且未调整过参数，当前设置大致与之相同。

    **脏数据上限随主机容量调整。** 同样是 20%，1 GB 的开发板约是 200 MB，128 GB 的服务器则约是 25 GB。25 GB 很难在一次回写中迅速清空。百分比适应较小主机，上限约束大型主机积压的数据量，32 MiB 的最小值可避免小型开发板的写入进程频繁被限速。上限限制数据量，实际回写时间仍取决于存储速度。

=== "如何选择方案"

    - **从存储卡启动**：使用 `sbc`，以减少写入和降低卡的磨损。
    - **从 SSD、NVMe 或机械盘运行通用任务**：使用 `balanced`。交互式工作站可选 `desktop`。
    - **编译、构建镜像或运行 CI**：使用 `builder`，以降低 `sync` 等待回写的成本。
    - **提供文件服务**：使用 `nas`。较大的缓冲区可以吸收持续写入，同时限制积压的数据量。

    同一时间只启用一套方案。切换会重写配置，不会叠加前一个方案。

=== "参数说明"

    - **`vm.swappiness`**（此处方案使用 0–100）：内核换出匿名页的倾向。高值适用于在内存中压缩页面的 ZRAM。内存充足时可选较低值。`builder` 使用 1 而非 0，使交换空间仍可作为后备。此值不会阻止 OOM killer，无交换空间或达到 cgroup 限制时，提高它也没有帮助。
    - **脏数据上限**（`vm.dirty_bytes` 或 `vm.dirty_ratio`）：允许留在 RAM 中未写回的数据量。上限越高，完整回写通常越慢。字节和比例形式互斥，设置其中一个会将另一个清零。
    - **`vm.dirty_writeback_centisecs`**：回写线程的唤醒频率。SBC 默认值为 12000，即每两分钟唤醒一次，间隔中发起主动回写的操作可能遇到较多尚未写盘的数据。
    - **`vm.dirty_expire_centisecs`**：脏页达到该年龄后，回写线程才会将其纳入处理。
    - **ext4 的 `commit`**：日志批量提交元数据的间隔。间隔较长时，写入更少但事务更大，强制提交的工作更多，其他进程可能等待日志提交。
    - **CPU 能耗与性能偏好**：仅 `intel_pstate` 和 `amd-pstate-epp` 提供。大多数 ARM cpufreq 驱动没有该设置，此时方案会跳过它。

=== "为什么要限制回写积压"

    延后回写将写盘的成本移到之后。下一次 `fsync`、`sync`、卸载文件系统或软件包管理器提交安装时，就需要处理积压的数据。

    延后时间越长，积压可能越多。有大量页缓存的机器在两分钟内可以累积数 GB 的数据，回写需要处理完相应数据才能返回。

    等待还会带来以下现象：

    - **等待回写的进程可能无法中断**。进程处于不可中断睡眠状态，连 `SIGKILL` 也要等它退出该状态才会生效；设置超时无法立即取消这种等待。
    - **系统负载会计入这些进程**。因此即使 CPU 大多空闲，负载数值也可能升到数百。
    - **`sync` 作用于整个系统**。它会刷新所有文件系统，一个任务可能要等待其他任务累积的未写回数据。

    常见表现是平均负载远高于 CPU 核心数，同时观察到较高的 `%wa` 和 `%id`，并有很多进程处于 `D` 状态。

    ```sh
    uptime                                    # load average
    vmstat 1 5                                # look at the wa and id columns
    ps -eo state,comm | awk '$1=="D"'         # processes blocked on I/O
    ```

    因此，面向磁盘的调优方案会限制积压数据量。回写时间仍取决于存储设备，但要写的数据量有明确上限。在持续写入速度可达数百 MB/s 的设备上，通常能在数秒内完成。

    存储卡面临不同的取舍。`sbc` 将多次小写入合为较少的大写入，以减少磨损，代价是偶尔要等待较长的回写。

=== "命令行"

    ```sh
    # What is available, and what each is for
    armbian-config --api module_tuning_profile list

    # Apply one
    armbian-config --api module_tuning_profile apply builder

    # Active profile plus the values actually in effect
    armbian-config --api module_tuning_profile status

    # Back to distribution defaults
    armbian-config --api module_tuning_profile reset
    ```

    未启用方案时，`status` 会以非零状态退出，因此可以在脚本中用作判断条件：

    ```sh
    if ! armbian-config --api module_tuning_profile status >/dev/null; then
        armbian-config --api module_tuning_profile apply nas
    fi
    ```

=== "故障排查"

    - **实际 Swappiness 与方案不符**：另一个配置文件覆盖了设置。`systemd-sysctl` 按文件名顺序应用 `/etc/sysctl.d/` 中的配置，最后设置同名参数的文件生效。方案使用 `99-zz-armbian-tuning-profile.conf`，通常排在 `99-sysctl.conf`（指向 `/etc/sysctl.conf`）之后。若还有排得更靠后的文件，`apply` 会指出最终生效的文件：

      ```
      WARNING: vm.swappiness is 100, profile asked for 1
               overridden by /etc/sysctl.d/99-sysctl.conf
               (which is a link to /etc/sysctl.conf)
      ```

      移除所报告文件中的冲突设置，否则重启后方案不会保持。直接应用时数值可能正确，直到系统重新加载全部配置时，覆盖才会出现。
    - **`vm.dirty_ratio` 为 0**：使用 `desktop`、`builder` 或 `nas` 时属于正常现象。这些方案使用字节上限，设置 `vm.dirty_bytes` 会清零比例值。
    - **`reset` 后 CPU 偏好仍在生效**：设置它的服务已移除，但硬件中的值仍保留，到下次启动才会恢复平台默认。其他受 `reset` 管理的设置会立即恢复。
    - **`apply` 提示未改变提交间隔**：根挂载项不符合预期，程序未编辑 fstab。常见原因是有多个条目挂载 `/`。原文件保持不变，可用 `grep ' / ' /etc/fstab` 检查。
    - **未应用 CPU 偏好**：运行 `ls /sys/devices/system/cpu/cpu0/cpufreq/energy_performance_preference` 检查接口是否存在。大多数 ARM 开发板没有此接口，方案会跳过它。
    - **非 ext4 根文件系统未改变提交间隔**：该参数是 ext4 挂载选项。btrfs、f2fs 和 xfs 会跳过此项，内核参数和 CPU 偏好仍按方案应用。

=== "配置文件"

    - **`/etc/sysctl.d/99-zz-armbian-tuning-profile.conf`**：内核参数。每次应用方案时都会重写，应修改方案本身。
    - **`/etc/systemd/system/armbian-tuning-profile.service`**：启动时应用 CPU 偏好，只安装在支持该设置的设备上。
    - **`/etc/default/armbian-tuning-profile`**：记录当前方案及应用时间。
    - **`/etc/fstab`**：根挂载项中的 ext4 提交间隔。将挂载选项放在此处，便于保持 `findmnt` 的实际结果与 fstab 一致。

    修改 fstab 时只会变更根挂载项中的 `commit=`，其他选项和行保持原样。原文件带时间戳备份为 `/etc/fstab.armbian-tuning.<date>`。写入前会检查是否只有一个根挂载项、设备与文件系统类型及挂载点是否未变，以及选项是否符合要求。检查失败时会恢复备份。

<!--- footer STOP from tools/include/markdown/TUNE01-footer.md --->


~~~ bash title="查看调优方案"
armbian-config --cmd TUNE02
~~~


~~~ bash title="CPU 频率"
armbian-config --cmd TUNE03
~~~



