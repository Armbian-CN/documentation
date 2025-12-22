---
comments: true
---

# 系统范围和管理设置

## 硬件


替代内核、头文件、覆盖层、启动环境

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/Kernel-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/Kernel-header.md)  
#### 替代内核


使用替代内核


<!--- section image START from tools/include/images/KER001.png --->
[![Alternative kernels](/images/KER001.png)](#)
<!--- section image STOP from tools/include/images/KER001.png --->


<!--- header START from tools/include/markdown/KER001-header.md --->
在不同内核版本之间切换可能会显著影响设备的功能。较新或较旧的内核可能会引入硬件兼容性、驱动程序和系统稳定性的变化。某些功能可能会停止工作，而其他功能可能会改善或重新引入。

!!! danger "内核更改具有固有风险！"

    - 不匹配或不兼容的内核可能导致**启动失败**，使系统无响应。
    - 某些外围设备或硬件组件（例如，Wi-Fi、GPU 加速或电源管理）可能不再正常工作。
    - 自定义配置或第三方模块可能需要重新编译或调整才能与新内核一起工作。

    切换内核前的预防措施
    在切换内核之前，**强烈建议**：

    1. **备份您的系统**以防止数据丢失。
    2. **验证兼容性**，确保您的硬件和基本驱动程序与目标内核版本兼容。
    3. **保留救援方法**，例如可启动的 SD 卡/USB 驱动器或串行控制台访问，以便在必要时恢复系统。

    如果启动失败，恢复步骤
    如果您的设备在内核更改后无法启动，您可能需要：

    - 使用恢复选项**恢复到之前工作的内核**。
    - **使用串行控制台或调试模式**来诊断问题。
    - 如果没有可用的恢复选项，则**重新安装系统**。

    **切换内核时要谨慎，特别是在生产系统或恢复选项有限的设备上。**

<!--- header STOP from tools/include/markdown/KER001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/KER001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/KER001-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd KER001
~~~


#### 内核头文件


安装 Linux 头文件


<!--- section image START from tools/include/images/HEAD01.png --->
[![Kernel Headers](/images/HEAD01.png)](#)
<!--- section image STOP from tools/include/images/HEAD01.png --->


<!--- header START from tools/include/markdown/HEAD01-header.md --->
内核头文件是构建模块（驱动程序）或直接与 Linux 内核接口的软件所需的文件。安装头文件可确保在编译自定义驱动程序、DKMS 模块（如 ZFS、WireGuard）或更新需要访问内核内部的第三方软件时的兼容性。安装的头文件与您正在运行的内核版本匹配，对于系统扩展和硬件支持至关重要。

<!--- header STOP from tools/include/markdown/HEAD01-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/HEAD01-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/HEAD01-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd HEAD01
~~~


~~~ bash title="删除 Linux 头文件:"
armbian-config --cmd HEAD02
~~~



#### 设备树覆盖层


管理设备树覆盖层


<!--- section image START from tools/include/images/DTO001.png --->
[![Device Tree Overlays](/images/DTO001.png)](#)
<!--- section image STOP from tools/include/images/DTO001.png --->


<!--- header START from tools/include/markdown/DTO001-header.md --->
设备树覆盖层允许您在运行时动态修改 Linux 设备树，而无需重新构建内核。它们用于在单板计算机上启用或配置特定的硬件功能（如 GPIO 引脚、I²C、SPI、传感器、显示器）。覆盖层是可以添加、更改或删除硬件描述部分的小片段，使系统能够灵活地适应不同的外围设备，而无需重新编译完整的设备树。

<!--- header STOP from tools/include/markdown/DTO001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/DTO001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/DTO001-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd DTO001
~~~


#### Odroid 板配置


选择 Odroid 板配置

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/ODR001-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/ODR001-header.md)  
__状态:__ 预览  
__架构:__ <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span>  

~~~ custombash
armbian-config --cmd ODR001
~~~


#### 启动环境


编辑启动环境


<!--- section image START from tools/include/images/BOOT01.png --->
[![Boot Environment](/images/BOOT01.png)](#)
<!--- section image STOP from tools/include/images/BOOT01.png --->


<!--- header START from tools/include/markdown/BOOT01-header.md --->
编辑启动环境允许您修改存储在 `/boot/armbianEnv.txt` 中的关键启动设置。您可以调整选项，例如根文件系统位置、内核参数、覆盖层、启动目标，或启用高级功能（如早期串行控制台）。这对于微调硬件支持、故障排除或优化系统启动行为至关重要。

<!--- header STOP from tools/include/markdown/BOOT01-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/BOOT01-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/BOOT01-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd BOOT01
~~~


## Storage


安装到内部介质、ZFS、NFS、只读根文件系统

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/Storage-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/Storage-header.md)  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  
#### 安装


将正在运行的 Armbian 系统复制到另一个设备


<!--- header START from tools/include/markdown/STO001-header.md --->
- 克隆您当前的实时操作系统安装
- 保留您的设置、配置、已安装的软件包和用户数据
- 本质上就是"将我现有的系统传输到内部/外部存储"

使用此选项将**您当前的实时 Armbian 系统**传输到另一个存储设备（eMMC、SSD、USB 等）。这将完全按照原样复制您现有的安装——包括设置、已安装的软件包和用户数据。

<!--- header STOP from tools/include/markdown/STO001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/STO001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/STO001-header.md)  
__状态:__ 预览  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd STO001
~~~


#### 下载和刷写


下载全新的官方 Armbian OS 镜像并将其写入设备


<!--- section image START from tools/include/images/FLASH1.png --->
[![Download and flash](/images/FLASH1.png)](#)
<!--- section image STOP from tools/include/images/FLASH1.png --->


<!--- header START from tools/include/markdown/FLASH1-header.md --->
此工具可以做什么？

- 将 Armbian 安装到内部 **eMMC、SSD 或其他存储设备**
- 为任何支持的板创建**可启动的 SD 卡或 USB 驱动器**
- 通过**重新刷写干净镜像**来恢复系统
- 在不同**操作系统变体、内核分支或预装应用程序**之间切换
- 通过**快速、可重复的部署**加速开发和自动化测试

<!--- header STOP from tools/include/markdown/FLASH1-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/FLASH1-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/FLASH1-header.md)  
__状态:__ 预览  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span>  
__维护者:__ @igorpecovnik  

~~~ custombash
armbian-config --cmd FLASH1
~~~


<!--- footer START from tools/include/markdown/FLASH1-footer.md --->

<!--- footer STOP from tools/include/markdown/FLASH1-footer.md --->


~~~ bash title="删除缓存的镜像:"
armbian-config --cmd FLASH2
~~~



#### 只读文件系统


启用只读文件系统


<!--- header START from tools/include/markdown/ROO001-header.md --->
只读文件系统使用 overlayroot 启用，这是一个在系统根文件系统上放置临时可写层的实用程序。运行时所做的更改被重定向到 RAM 或替代的可写存储，而底层系统保持不变。这确保了在重启后，系统返回到干净的原始状态。它非常适合信息亭、设备、基于 SD 卡的系统，以及长期文件系统持久性和恢复至关重要的场景。

<!--- header STOP from tools/include/markdown/ROO001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/ROO001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/ROO001-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd ROO001
~~~


~~~ bash title="禁用只读文件系统:"
armbian-config --cmd ROO002
~~~



#### NFS


启用网络文件系统 (NFS) 支持

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/NETF01-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/NETF01-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd NETF01
~~~


~~~ bash title="禁用网络文件系统 (NFS) 支持:"
armbian-config --cmd NETF02
~~~



###### NFS 服务器


启用网络文件系统 (NFS) 守护进程

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/NETF04-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/NETF04-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd NETF04
~~~


~~~ bash title="Configure network filesystem (NFS) daemon:"
armbian-config --cmd NETF05
~~~


~~~ bash title="Remove network filesystem (NFS) daemon:"
armbian-config --cmd NETF06
~~~


~~~ bash title="Show network filesystem (NFS) daemon clients:"
armbian-config --cmd NETF07
~~~





###### 查找 NFS 服务器


在子网中查找 NFS 服务器并挂载共享

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/NETF09-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/NETF09-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd NETF09
~~~


~~~ bash title="显示和管理 NFS 挂载:"
armbian-config --cmd NETF10
~~~



#### ZFS


ZFS 文件系统 - 启用支持


<!--- section image START from tools/include/images/ZFS001.png --->
[![ZFS](/images/ZFS001.png)](#)
<!--- section image STOP from tools/include/images/ZFS001.png --->


<!--- header START from tools/include/markdown/ZFS001-header.md --->
ZFS 是一个先进的高性能文件系统和卷管理器，专为数据完整性、可扩展性和易用性而设计。它提供写时复制快照、本机压缩、数据去重、自动修复和高效存储池等功能。ZFS 最初由 Sun Microsystems 开发，非常适合以最少的维护可靠地处理大量数据。

启用 ZFS 支持时，Armbian 会检查正在运行的内核是否支持 ZFS，必要时安装匹配的内核头文件，并自动构建 ZFS DKMS（动态内核模块支持）模块。

<!--- header STOP from tools/include/markdown/ZFS001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/ZFS001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/ZFS001-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd ZFS001
~~~


<!--- footer START from tools/include/markdown/ZFS001-footer.md --->
##### 主要特性

###### 数据完整性
- **写时复制 (CoW):** 通过从不覆盖实时数据来防止数据损坏。
- **校验和:** 检测并纠正静默数据损坏（位衰减）。

###### 存储管理
- **存储池:** 消除了对传统分区的需求；所有存储都是动态管理的。
- **快照和克隆:** 创建即时备份而无需使用额外存储。

###### 性能和可扩展性
- **高效压缩和去重:** 减少存储使用而不会损失性能。
- **动态条带化和缓存:** 在多个磁盘上分布数据以优化读写速度。

###### 高级安全
- **本机加密:** 支持数据集级加密以安全存储数据。
- **RAID-Z:** 一种优于 RAID 的替代方案，可防止写入漏洞问题。

<!--- footer STOP from tools/include/markdown/ZFS001-footer.md --->


~~~ bash title="ZFS 文件系统 - 删除支持:"
armbian-config --cmd ZFS002
~~~



## SSH 守护进程


管理 SSH 守护进程选项，启用 2FA

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/Access-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/Access-header.md)  
#### 原生


禁用 root 登录


<!--- section image START from tools/include/images/ACC001.png --->
[![Native](/images/ACC001.png)](#)
<!--- section image STOP from tools/include/images/ACC001.png --->


<!--- header START from tools/include/markdown/ACC001-header.md --->
管理原生 SSH 守护进程允许您配置 SSH 服务器设置，例如登录安全性、身份验证方法和连接限制。它还支持设置双因素身份验证 (2FA)，使用基于时间的代码 (TOTP) 进一步保护 SSH 访问，在密码之外增加额外的保护层。

<!--- header STOP from tools/include/markdown/ACC001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/ACC001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/ACC001-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd ACC001
~~~


~~~ bash title="Enable root login:"
armbian-config --cmd ACC002
~~~


~~~ bash title="Disable password login:"
armbian-config --cmd ACC003
~~~


~~~ bash title="Enable password login:"
armbian-config --cmd ACC004
~~~


~~~ bash title="Disable Public key authentication login:"
armbian-config --cmd ACC005
~~~


~~~ bash title="Enable Public key authentication login:"
armbian-config --cmd ACC006
~~~


~~~ bash title="Disable OTP authentication:"
armbian-config --cmd ACC007
~~~


~~~ bash title="Enable OTP authentication:"
armbian-config --cmd ACC008
~~~


~~~ bash title="Generate new OTP authentication QR code:"
armbian-config --cmd ACC009
~~~


~~~ bash title="Show OTP authentication QR code:"
armbian-config --cmd ACC010
~~~


~~~ bash title="Disable last login banner:"
armbian-config --cmd ACC011
~~~


~~~ bash title="Enable last login banner:"
armbian-config --cmd ACC012
~~~













#### 容器化


沙盒化和容器化的 SSH 服务器


<!--- section image START from tools/include/images/SSH001.png --->
[![Containerised](/images/SSH001.png)](#)
<!--- section image STOP from tools/include/images/SSH001.png --->


<!--- header START from tools/include/markdown/SSH001-header.md --->
沙盒化和容器化的 SSH 服务器允许 SSH 访问，而无需向整个服务器提供密钥。通过私钥提供 SSH 访问通常意味着授予对服务器的完全访问权限。此容器创建一个有限的沙盒环境，其他人可以 SSH 进入。用户只能访问映射的文件夹和在此容器内运行的进程。
<!--- header STOP from tools/include/markdown/SSH001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/SSH001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/SSH001-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__维护者:__ @igorpecovnik  
__文档:__ [链接](https://docs.linuxserver.io/images/docker-openssh-server/#server-mode)  

~~~ custombash
armbian-config --cmd SSH001
~~~


<!--- footer START from tools/include/markdown/SSH001-footer.md --->
=== "访问 SSH 服务器"

    - `ssh username@<your.IP> -p 2222`

=== "目录"

    - 安装目录: `/armbian/openssh-server`
    - 配置目录: `/armbian/openssh-server/config`
    - 共享存储目录: `USER_DEFINED`

=== "查看日志"

    ```sh
    docker logs -f openssh-server
    ```

<!--- footer STOP from tools/include/markdown/SSH001-footer.md --->


~~~ bash title="Remove sandboxed SSH server:"
armbian-config --cmd SSH002
~~~


~~~ bash title="Purge sandboxed SSH server with data folder:"
armbian-config --cmd SSH003
~~~




## Shell 和 MOTD


更改 shell，调整 MOTD

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/User-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/User-header.md)  
#### 更改 shell


将系统范围的 shell 更改为 ZSH


<!--- section image START from tools/include/images/SHELL1.png --->
[![Change shell](/images/SHELL1.png)](#)
<!--- section image STOP from tools/include/images/SHELL1.png --->


<!--- header START from tools/include/markdown/SHELL1-header.md --->
ZSH 是一个功能强大且可自定义的 shell，旨在作为 BASH 的增强替代品。当与集成在 `armbian-zsh` 中的 Oh My Zsh 结合使用时，它提供了广泛的插件系统、美观的主题以及自动建议、语法高亮和更轻松的导航等生产力功能。

<!--- header STOP from tools/include/markdown/SHELL1-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/SHELL1-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/SHELL1-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd SHELL1
~~~


~~~ bash title="将系统范围的 shell 更改为 BASH:"
armbian-config --cmd SHELL2
~~~



#### 调整 MOTD


调整欢迎屏幕 (motd)

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/MOTD01-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/MOTD01-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd MOTD01
~~~


## 操作系统更新


操作系统更新和发行版升级

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/Updates-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/Updates-header.md)  
__状态:__ 活跃  
#### 固件


启用 Armbian 固件升级


<!--- section image START from tools/include/images/UPD001.png --->
[![Firmware](/images/UPD001.png)](#)
<!--- section image STOP from tools/include/images/UPD001.png --->


<!--- header START from tools/include/markdown/UPD001-header.md --->
**启用 Armbian 固件升级**管理 Armbian 固件（内核 + u-boot + 固件）软件包在软件包管理器中的保持或取消保持状态。通过删除或设置保持，它控制固件更新是否通过常规 `apt update` 和 `apt upgrade` 过程自动应用。这允许用户要么冻结固件版本以保持稳定性，要么启用更新以改善硬件支持。

<!--- header STOP from tools/include/markdown/UPD001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/UPD001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/UPD001-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd UPD001
~~~


~~~ bash title="禁用 Armbian 固件升级:"
armbian-config --cmd UPD002
~~~



#### 滚动更新


将系统切换到滚动更新软件包仓库


<!--- header START from tools/include/markdown/ROLLIN-header.md --->
每日滚动更新仓库提供直接从开发分支频繁更新的软件包。它提供对最新功能、错误修复和硬件支持改进的访问，但可能会引入不稳定性或回归。此渠道适用于测试、开发以及需要最新更新但可以接受稳定性降低的用户。

<!--- header STOP from tools/include/markdown/ROLLIN-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/ROLLIN-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/ROLLIN-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd ROLLIN
~~~


#### 稳定版


将系统切换到稳定版软件包仓库


<!--- header START from tools/include/markdown/STABLE-header.md --->
稳定版仓库提供经过充分测试的软件包，用于生产环境。此渠道的更新优先考虑稳定性、长期可靠性和最小风险，确保系统保持安全和运行，而不会出现意外更改。只有在经过广泛测试后才会引入关键错误修复和基本改进。

<!--- header STOP from tools/include/markdown/STABLE-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/STABLE-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/STABLE-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd STABLE
~~~


#### 稳定版发行版升级


发行版升级到最新稳定版 / LTS


<!--- header START from tools/include/markdown/STD001-header.md --->
稳定版 / LTS 升级将您的系统移动到 Debian 或 Ubuntu 的较新版本，带来更新的系统软件包以及长期安全修复和错误补丁。这使它们成为可靠日常使用的最安全选择。

!!! Warning "稳定版升级的风险"

    发行版升级是实验性的，**Armbian 不支持**。使用风险自负。

    即使是 LTS → LTS 升级（例如，**Debian Bookworm → Trixie**，**Ubuntu Jammy → Noble**）也存在一些风险：

    - **依赖关系损坏** – 某些软件包可能无法升级或被删除。  
    - **配置覆盖** – 本地更改可能被默认值替换。  
    - **停机时间** – 失败的升级可能需要控制台访问、手动恢复或完全重新安装。  

    由于 Armbian 将上游 Debian/Ubuntu 与自定义板支持包集成，升级仍可能在某些设备上触发**意外故障**。  

<!--- header STOP from tools/include/markdown/STD001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/STD001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/STD001-header.md)  
__状态:__ 稳定  

~~~ custombash
armbian-config --cmd STD001
~~~


<!--- footer START from tools/include/markdown/STD001-footer.md --->
最佳实践

1. **备份您的数据**（系统和配置）。  
2. **在升级生产系统之前，在备用设备或 SD 卡上测试**。  
3. **阅读目标发行版的官方发布说明**：  
- [Armbian 常见问题：我可以升级我的用户空间版本吗？](/User-Guide_FAQ/#can-i-upgrade-my-userspace-flavor-like-bullseye-to-bookworm-or-jammy-to-noble)  
- [Debian 升级说明](https://www.debian.org/releases/trixie/release-notes/upgrading.en.html)  
- [Ubuntu 发行版升级指南](https://documentation.ubuntu.com/server/how-to/software/upgrade-your-release/)  
4. **确保您有控制台访问权限**（串行、HDMI + 键盘、SSH）。  
5. **如果正常运行时间和稳定性比保留旧环境更重要，请考虑全新安装**。  

<!--- footer STOP from tools/include/markdown/STD001-footer.md --->


#### 不稳定版发行版升级


发行版升级到滚动不稳定版


<!--- header START from tools/include/markdown/UNS001-header.md --->
非 LTS 版本适用于想要最新功能的**开发人员、测试人员和爱好者**——**不适用于生产系统**。  

!!! Warning "不稳定版升级的风险"

    发行版升级是实验性的，**Armbian 不支持**。使用风险自负。

    - **高故障风险** – 依赖关系、引导加载程序或内核可能失败。  
    - **生命周期短** – 需要频繁重新升级（每约 6-9 个月）。  
    - **未完成的功能** – 软件包可能是实验性的或未完全支持。  
    - **Armbian 兼容性** – 与板支持包的集成测试较少。  

<!--- header STOP from tools/include/markdown/UNS001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/UNS001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/UNS001-header.md)  
__状态:__ 稳定  

~~~ custombash
armbian-config --cmd UNS001
~~~


#### Docker 镜像


启用自动更新 Docker 容器基础镜像


<!--- section image START from tools/include/images/WTC001.png --->
[![Docker images](/images/WTC001.png)](#)
<!--- section image STOP from tools/include/images/WTC001.png --->


<!--- header START from tools/include/markdown/WTC001-header.md --->
Watchtower 是一个轻量级工具，可在新镜像版本可用时自动监控和更新正在运行的 Docker 容器。
它检查远程注册表以获取更新的镜像，拉取它们，停止旧容器，并使用更新版本重新启动它们——所有这些都无需手动干预。
Watchtower 完全可配置，允许您控制更新频率、选择特定容器和管理通知设置。

<!--- header STOP from tools/include/markdown/WTC001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/WTC001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/WTC001-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__维护者:__ @igorpecovnik  
__文档:__ [链接](https://containrrr.dev/watchtower/)  

~~~ custombash
armbian-config --cmd WTC001
~~~


~~~ bash title="禁用自动更新 Docker 容器基础镜像:"
armbian-config --cmd WTC002
~~~



#### 软件包


启用自动软件包更新。


<!--- section image START from tools/include/images/UNAT01.png --->
[![Packages](/images/UNAT01.png)](#)
<!--- section image STOP from tools/include/images/UNAT01.png --->


<!--- header START from tools/include/markdown/UNAT01-header.md --->
无人值守升级会在您的系统上自动安装安全更新和重要的软件包更新，而无需手动干预。它通过静默应用补丁来帮助保持系统安全、稳定和最新。行为完全可配置——您可以控制哪些软件包被升级、设置重启选项以及自定义通知或日志记录。

<!--- header STOP from tools/include/markdown/UNAT01-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/UNAT01-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/UNAT01-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd UNAT01
~~~


~~~ bash title="Configure automatic package updates:"
armbian-config --cmd UNAT02
~~~


~~~ bash title="Disable automatic package updates:"
armbian-config --cmd UNAT03
~~~



