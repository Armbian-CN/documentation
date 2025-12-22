# 使用 Docker 构建

## 官方支持和测试的 Docker 构建方法

此方法适用于构建 u-boot 和内核包以及构建完整的 OS 镜像。
注意！ 
要将新构建的镜像直接写入 sdcard 或其他块设备，您必须启用 
Docker 以 `privileged`（特权）模式运行。
在文件 `userpatches\config-docker.conf` 或您自己的 docker-config 文件中取消注释行 `DOCKER_FLAGS+=(--privileged)`。

不支持构建其他软件包（`EXTERNAL_NEW`）。

### 要求

- 支持运行最新 Docker 守护进程的 x86/x64/aarch64/armhf Linux 主机。有关详细信息，请参阅 [Docker 文档](https://docs.docker.com/)。
- Docker 版本 17.06 CE 或更高版本。 
- Docker 容器和命名卷使用的存储上有足够的可用磁盘空间。可以使用标准 Docker 工具更改命名卷路径，
  有关详细信息，请参阅 Docker 文档。
  
安装 (https://docs.docker.com/engine/install/)

### 详细信息

有 3 种启动构建过程的选项：

1\. 通过传递配置文件名称（`config-<conf_name>.conf`）作为参数，该文件存储在 `userpatches` 目录中：
```
./compile.sh docker <conf_name>
```
2\. 通过在 `docker` 之后向 `compile.sh` 传递额外的行参数：
```
./compile.sh docker KERNEL_ONLY=yes BOARD=cubietruck BRANCH=current KERNEL_CONFIGURE=yes
```
3\. 在 docker 容器内交互式运行
```
./compile.sh docker-shell BOARD=rockpi-4a BRANCH=edge RELEASE=jammy
```

该过程创建并运行一个名为 `armbian` 的命名 Docker 容器，其中包含两个命名卷 `armbian-cache` 和 `armbian-ccache`，
并挂载本地目录 `output` 和 `userpatches`。

选项 1 和 2 的编译与不使用 Docker 时相同，但在单独的环境中运行，以防止对基础系统进行更改。

创建的容器的 dockerfile 位于 `userpatches` 目录中，所有与容器相关的选项都可以在
`userpatches/config-docker.conf` 文件中更改。这两个文件的模板位于 `config/templates` 目录中。

### docker-shell 交互模式

当您需要做的不仅仅是"制作镜像"时，docker-shell 交互模式很有用。此模式允许您编辑
应用补丁前后的 U-Boot 和内核源代码、调查编译错误等。

此模式还允许您手动运行构建过程的各个步骤。

首先，在主机构建系统上启动 docker-shell：
```
@droid:~/armbian$ ./compile.sh docker-shell RELEASE=bullseye BOARD=rockpi-4a BRANCH=edge
```
从那里，`RELEASE=bullseye BOARD=rockpi-4a BRANCH=edge` 被传递到 shell 并设置为
环境变量。 

接下来，我们可以简单地开始构建镜像：
```
root@75ec76203b65:~/armbian# ./compile.sh
```
或者，您可以运行 compile.sh 脚本中定义的任何函数。

例如，要编译 U-Boot，请使用以下命令准备环境：
```
./compile.sh default prepare_host compile_sunxi_tools install_rkbin_tools
```
然后，构建 U-Boot：
```
./compile.sh default compile_uboot
```
要仅编译源代码而不进行补丁或修改，请运行：
```
./compile.sh default COMPILE_ONLY=yes compile_uboot
```
请注意，您必须在 docker 构建后进入 docker-shell，因为您必须
事先下载所有必需的工具链和源代码。
