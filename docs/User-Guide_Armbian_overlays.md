# 设备树覆盖层

大多数板内和基于 GPIO 的接口（SPI、I2C、I2S、UART 等）没有检测和识别连接到总线的设备的机制，
因此必须明确告知 Linux 内核设备及其配置详细信息。

虽然设备树是向内核描述硬件配置的一种方式，但设备树覆盖层是修改 DT 的一种方式，
以便向内核和内核驱动程序提供有关外部设备的详细信息或激活默认禁用的接口。

注意：从 Linux 内核维护者的角度来看，所有使用 GPIO 引脚的未使用板内类型接口都应默认禁用，引脚接头或焊盘上的所有引脚都将配置为标准 GPIO。

注意：从 Linux 内核维护者的角度来看，所有连接到焊盘或引脚接头而不是专用插座（如 USB 插座、以太网插座或 3.5mm 插孔）的专用接口（如 USB、以太网或模拟音频）将默认禁用。

## Armbian 特定说明

- DT 覆盖层是一个正在进行中的（WIP）功能，**仅存在于某些镜像**中。
- 请注意，不同的 SoC 将具有不同的可用覆盖层集合。

## 快速开始

1. 在 `/boot/dtb/overlay/`（32 位 SoC）或 `/boot/dtb/allwinner/overlay/`（64 位 SoC）中检查 `README.<soc-id>-overlays`，以获取提供的覆盖层列表、它们的必需和可选参数
2. 将要激活的覆盖层名称添加到 `/boot/armbianEnv.txt` 中的 `overlays=` 行，用空格分隔
3. 将必需参数及其值添加到 `/boot/armbianEnv.txt`，每行一个
4. 如果要更改默认值，将可选参数及其值添加到 `/boot/armbianEnv.txt`，每行一个
5. 如果您没有找到所需的覆盖层或想要更改提供的覆盖层之一，请参阅"使用自定义覆盖层"部分
6. 重启

## 使用自定义覆盖层

1. 在[此处](https://github.com/armbian/sunxi-DT-overlays/tree/master/examples)查看一些示例覆盖层
2. 在设备上复制或创建覆盖层文件（扩展名为 `.dts`）
3. 如有必要，更改 I2C 或 SPI 总线编号、GPIO 和 pinctrl 引脚、`compatible` 字符串以匹配您的 SoC
4. 以 root 身份运行 `armbian-add-overlay <overlay_file.dts>` 编译并激活覆盖层，即 `sudo armbian-add-overlay sht15.dts`
5. 重启

## armbianEnv.txt 条目参考

- `overlay_prefix` - DT 和覆盖层文件名的前缀，在 OS 镜像创建时设置
- `overlays` - 要从内核目录激活的覆盖层列表
- `user_overlays` - 要从 `/boot/overlay-user/` 目录激活的覆盖层列表
- `param_*` - 覆盖层参数

## 内核提供与用户提供的覆盖层

覆盖层可以从 2 个位置加载：

- `/boot/dtb/overlay/`（64 位 SoC 为 `/boot/dtb/allwinner/overlay/`）- 内核提供的覆盖层
- `/boot/overlay-user/` - 用户提供的覆盖层

这些位置之间的主要区别：

- 内核提供的覆盖层随内核包更新，对此目录的任何更改（包括新文件）在内核升级时将丢失
- 内核提供的目录可能包含不同 SoC 的覆盖层，因此覆盖层文件名模式将为 `<prefix>-<name>`，例如 `sun8i-h3-i2c0.dtbo`，其中 `sun8i-h3` 是前缀，`i2c0` 是名称
- 内核提供的覆盖层通过覆盖层名称（即 `i2c0`）激活，前缀在 OS 镜像创建时设置
- 用户提供的覆盖层目录默认为空，用于存储和使用内核包中不存在或修改的库存覆盖层的用户创建的覆盖层
- 用户提供的覆盖层通过文件名（不包括扩展名）激活，即对于文件 `adafruit13m.dtbo`，覆盖层名称将是 `adafruit13m`

## 激活

DT 覆盖层通过编辑 u-boot 环境文件 `/boot/armbianEnv.txt` 激活

- 内核提供的覆盖层通过向 `overlays` 变量添加名称来激活
- 用户提供的覆盖层通过向 `user_overlays` 变量添加名称来激活
- 环境文件中最多只能有一个 `overlays` 行和一个 `user_overlays` 行
- 多个名称应用空格分隔
- 如果激活的覆盖层具有标记为"必需"的参数，则必须将这些参数设置为适当的值
- 任何更改都需要重启才能生效

## 覆盖层参数

某些覆盖层具有可以设置的附加参数。

如果激活了具有这些参数的覆盖层，则必须设置标记为"必需"的参数，如果默认值合适，其他参数不是必需的。

通过将参数名称和值添加到 `/boot/armbianEnv.txt` 来设置参数，每个参数应在新行上添加。

请参阅 `/boot/dtb/overlay/`（64 位 SoC 为 `/boot/dtb/allwinner/overlay/`）目录中的 `README.<SoC_prefix>-overlays` 文件以获取支持的参数，例如基于 H3 的开发板为 `README.sun8i-h3-overlays`。

`pin` 类型的参数需要特殊格式：

- 值由字母 `P`、表示引脚组的字母和组中的引脚编号组成
- 字母应为大写
- 数字不应包含前导零
- 示例：好的 - `PA9`、`PG12`；坏的 - `pa2`、`PG08`

## 覆盖层总线选择

SoC 可能包含多个相同类型的总线控制器，即 Allwinner H3 包含 2 个 SPI 控制器，Allwinner A20 包含 4 个 SPI 控制器。

请参阅您的开发板文档和原理图，以确定哪些引脚连接到引脚接头，从而确定每种情况下应使用哪个总线编号。

## 覆盖层引脚复用冲突

某些控制器在某些配置中可能共享 SoC 引脚。例如，在 Allwinner H3 上，UART 3 和 SPI 1 使用相同的引脚 - `PA13`、`PA14`、`PA15`、`PA16`。
在这种情况下，同时激活 UART 3 和 SPI 1 会导致冲突，实际上只有一个接口（SPI 或 UART）可以在这些引脚上访问。

如果您不确定在激活使用共享（复用）引脚的控制器的多个覆盖层时可能发生的冲突，请检查 SoC 特定的 README、开发板原理图、SoC 数据表或其他文档。

## 覆盖层设备端点冲突

使用地址或类似机制（即 SPI 片选）的设备的覆盖层如果地址（片选）相同，则不能同时激活。

例如，A20 SPI 控制器 1 只有一个硬件片选，因此如果 `spi-spidev` 和 `spi-jedec-nor` 覆盖层使用相同的总线编号和片选，则不能同时激活它们。

## 覆盖层兼容性

不同平台和 SoC 的设备树覆盖层不直接兼容。
例如，这意味着 H3 的覆盖层可能需要进行一些更改才能在 A20 上工作，而 Raspberry Pi 覆盖层需要进行调整才能在基于 Allwinner 的开发板上使用。

重新设计可能包括更改标签、引用（phandles）和 pinconf 绑定。

## 关于 SPI 和 I2S 覆盖层的说明

在 SPI 或 I2S 总线上激活设备可能需要多个覆盖层。
如果目标 SoC 存在总线覆盖层（如 `spi0` 或 `i2s0`），则需要激活它们以及从设备覆盖层（提供的或自定义/用户制作的）。
请注意，这些覆盖层（`spi0`、`i2s0`）不会启用任何从设备（如 spidev 或 I2S 编解码器）。  
在[某些情况下](https://forum.armbian.com/topic/18824-spi-communication-nonfunctional-no-data-received/)，可能需要将 `param_spidev_spi_bus` 更改为 `1`。

## 调试

由于覆盖层和覆盖层参数由 u-boot 应用，无法从 OS 获取任何调试信息（如错误消息）。

UART 0 上的串口控制台是调试 DT 覆盖层相关问题的**必需**。

## `/boot/armbianEnv.txt` 内容示例：

	verbosity=1
	console=serial
	overlay_prefix=sun8i-h3
	rootdev=UUID=bd0ded76-1188-4b52-a20a-64f326c1f193
	rootfstype=ext4
	overlays=w1-gpio uart1 i2c0 spi-spidev
	param_w1_pin=PA20
	param_w1_pin_int_pullup=1
	param_uart1_rtscts=1
	param_spidev_spi_bus=0

## 使用多个覆盖层时的串口控制台日志示例：

	## Executing script at 43100000
	U-boot loaded from SD
	Boot script loaded from mmc
	265 bytes read in 182 ms (1000 Bytes/s)
	5074230 bytes read in 532 ms (9.1 MiB/s)
	5702664 bytes read in 579 ms (9.4 MiB/s)
	Found mainline kernel configuration
	32724 bytes read in 269 ms (118.2 KiB/s)
	882 bytes read in 277 ms (2.9 KiB/s)
	Applying kernel provided DT overlay sun8i-h3-w1-gpio.dtbo
	506 bytes read in 326 ms (1000 Bytes/s)
	Applying kernel provided DT overlay sun8i-h3-uart1.dtbo
	374 bytes read in 377 ms (0 Bytes/s)
	Applying kernel provided DT overlay sun8i-h3-i2c0.dtbo
	788 bytes read in 347 ms (2 KiB/s)
	Applying kernel provided DT overlay sun8i-h3-spi-spidev.dtbo
	4327 bytes read in 268 ms (15.6 KiB/s)
	Applying kernel provided DT fixup script (sun8i-h3-fixup.scr)
	## Executing script at 44000000
	tmp_bank=A
	tmp_pin=20
	## Loading init Ramdisk from Legacy Image at 43300000 ...
	   Image Name:   uInitrd
	   Image Type:   ARM Linux RAMDisk Image (gzip compressed)
	   Data Size:    5074166 Bytes = 4.8 MiB
	   Load Address: 00000000
	   Entry Point:  00000000
	   Verifying Checksum ... OK
	## Flattened Device Tree blob at 43000000
	   Booting using the fdt blob at 0x43000000
	   reserving fdt memory region: addr=43000000 size=9000
	   Loading Ramdisk to 49b29000, end 49fffcf6 ... OK
	   Loading Device Tree to 49b1d000, end 49b28fff ... OK

	Starting kernel ...

