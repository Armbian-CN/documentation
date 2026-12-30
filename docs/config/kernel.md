---
seo_title: "Armbian 内核、头文件与设备树覆盖层"
description: "通过 armbian-config 切换内核、安装头文件并管理设备树覆盖层和启动环境。"
comments: true
---

# 硬件 { #hardware }


内核切换、内核头文件、设备树覆盖层与启动环境

## 切换内核 { #alternative-kernels }


使用其他内核


<!--- section image START from tools/include/images/KER001.png --->
![切换内核](/images/KER001.png)
<!--- section image STOP from tools/include/images/KER001.png --->


<!--- header START from tools/include/markdown/KER001-header.md --->
切换内核版本可能影响硬件兼容性、驱动和系统稳定性。升级或降级后，有些功能可能失效，另一些功能可能改善或恢复。

!!! danger "切换内核有风险"

    - 内核不匹配或不兼容时，系统可能**无法启动**。
    - Wi-Fi、GPU 加速、电源管理等外设或硬件功能可能无法正常工作。
    - 自定义配置和第三方模块可能需要调整或重新编译。

    切换前的准备
    切换内核前，强烈建议：

    1. **备份系统**，以免数据丢失。
    2. **确认兼容性**，检查硬件和关键驱动能否在目标内核上工作。
    3. **准备恢复手段**，例如可启动的 SD 卡、U 盘或串口控制台。

    启动失败后的恢复步骤
    切换内核后如果无法启动，可以尝试：

    - 通过恢复选项**切回能正常工作的内核**。
    - **通过串口控制台或调试模式**诊断问题。
    - 如果没有其他恢复手段，可以**重新安装系统**。

    **请谨慎切换内核，尤其是在生产系统或恢复手段有限的设备上。**

<!--- header STOP from tools/include/markdown/KER001-header.md --->


~~~ bash title="切换内核"
armbian-config --cmd KER001
~~~


## 内核头文件 { #kernel-headers }


安装 Linux 内核头文件


<!--- section image START from tools/include/images/HEAD01.png --->
![内核头文件](/images/HEAD01.png)
<!--- section image STOP from tools/include/images/HEAD01.png --->


<!--- header START from tools/include/markdown/HEAD01-header.md --->
编译内核模块、驱动或需要直接与内核交互的软件时，要使用与当前内核版本匹配的头文件。自定义驱动、ZFS 等 DKMS 模块，以及依赖内核内部结构的第三方软件，都可能需要这些文件。

<!--- header STOP from tools/include/markdown/HEAD01-header.md --->


~~~ bash title="安装内核头文件"
armbian-config --cmd HEAD01
~~~


~~~ bash title="移除内核头文件"
armbian-config --cmd HEAD02
~~~



## 设备树覆盖层 { #device-tree-overlays }


管理设备树覆盖层


<!--- section image START from tools/include/images/DTO001.png --->
![设备树覆盖层](/images/DTO001.png)
<!--- section image STOP from tools/include/images/DTO001.png --->


<!--- header START from tools/include/markdown/DTO001-header.md --->
设备树覆盖层可在无需重新构建内核的情况下修改设备树。覆盖层可以增加、修改或删除部分硬件描述，用于启用或配置 GPIO、I²C、SPI、传感器和显示器等外设。

<!--- header STOP from tools/include/markdown/DTO001-header.md --->


~~~ bash title="设备树覆盖层"
armbian-config --cmd DTO001
~~~


## 设备树编辑器 { #device-tree-editor }


编辑设备树


<!--- section image START from tools/include/images/DTE001.png --->
![设备树编辑器](/images/DTE001.png)
<!--- section image STOP from tools/include/images/DTE001.png --->


<!--- header START from tools/include/markdown/DTE001-header.md --->
设备树告诉 Linux 内核开发板的硬件布局。设备树编辑器可以将二进制设备树（DTB）反编译成易读的 DTS 源文件，在文本编辑器中打开，验证修改，再编译回二进制格式。

!!! danger "错误的设备树改动可能导致系统无法启动"

    - 修改设备树可能导致**硬件失效**，甚至使**整个系统无法启动**。
    - 应用前请仔细核对改动。
    - 每次修改前都会自动备份，可在模块菜单中恢复。
    - **准备恢复手段**，例如可启动的 SD 卡或串口控制台。

<!--- header STOP from tools/include/markdown/DTE001-header.md --->


~~~ bash title="设备树编辑器"
armbian-config --cmd DTE001
~~~


<!--- footer START from tools/include/markdown/DTE001-footer.md --->
=== "功能"

    - **选择并编辑**设备树目录中的任意 DTB 文件。
    - 根据 `/boot/armbianEnv.txt` 的 `fdtfile` 设置直接编辑当前 DTB。
    - **自动备份**每次修改前的版本，文件名带有时间戳。
    - **从备份恢复**到之前的设备树版本。
    - 应用前**验证**修改后的 DTS 源文件。
    - **查看设备树信息**，包括型号、兼容字符串及 DTC 版本。

=== "要求"

    - 软件包：`device-tree-compiler`，缺少时会自动安装。
    - 设备树目录：`/boot/dtb/`。

=== "备份位置"

    备份保存在 `/boot/dtb/backup/`，文件名格式为：

    ```
    <original-name>.dtb.<YYYYMMDD_HHMMSS>.bak
    ```

<!--- footer STOP from tools/include/markdown/DTE001-footer.md --->


## ODROID 开发板配置 { #odroid-boards-config }


选择 ODROID 开发板配置


~~~ bash title="ODROID 开发板配置"
armbian-config --cmd ODR001
~~~


## 启动环境 { #boot-environment }


编辑启动环境


<!--- section image START from tools/include/images/BOOT01.png --->
![启动环境](/images/BOOT01.png)
<!--- section image STOP from tools/include/images/BOOT01.png --->


<!--- header START from tools/include/markdown/BOOT01-header.md --->
通过编辑 `/boot/armbianEnv.txt` 中的启动环境，可以调整根文件系统的位置、内核参数、设备树覆盖层和启动目标，也可以启用早期串口控制台等功能，用于硬件适配、故障排查和启动优化。

<!--- header STOP from tools/include/markdown/BOOT01-header.md --->


~~~ bash title="启动环境"
armbian-config --cmd BOOT01
~~~

