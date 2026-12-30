---
seo_title: "用 QEMU 测试 Armbian 镜像"
description: "在没有实体板卡时通过 QEMU 测试 Armbian。使用现成的 UEFI 云镜像或自行构建的 QEMU 板型镜像，并通过 SSH 验证连通性。"
---

# 使用 QEMU 测试 { #testing-with-qemu }

没有实体板卡时，也可以用 QEMU 在自己的计算机上创建虚拟机，检查 Armbian 镜像能否启动、联网和接受 SSH 连接，再决定是否写入实体设备。

本页覆盖两种常见场景：

- 使用下载页提供的 `uefi-x86` 云镜像，通过 UEFI 固件启动。
- 自行为某个 QEMU 板型构建镜像，再通过对应的固件启动。

!!! note

    QEMU 只能验证镜像在模拟硬件上的基本功能。真实板卡、板型专用驱动和从板载存储启动的行为，仍需在实体开发板上验证。

## 准备工作 { #what-you-need }

- Linux 主机，下文命令以 Debian 或 Ubuntu 为例。
- QEMU。如需测试 UEFI，还要安装 OVMF 固件包。
- Armbian 镜像，可选下载的 `uefi-x86` 云镜像，或为 QEMU 板型自行构建的镜像。

## 快速测试：使用现成的 UEFI 云镜像 { #quick-test-a-ready-made-uefi-cloud-image }

### 1. 安装 QEMU 和 OVMF { #1-install-qemu-and-ovmf }

```bash
sudo apt install ovmf qemu-system-x86
```

### 2. 下载镜像 { #2-download-the-image }

从 [UEFI x86 下载页](https://www.armbian.com/uefi-x86/)获取当前的 `uefi-x86` 云镜像，选择文件名含 `cloud` 且以 `qcow2` 结尾的文件。以下示例的版本、发行版和内核部分会随发布变化：

```text
Armbian_<version>_Uefi-x86_<release>_cloud_<kernel>_minimal.img.qcow2
```

请在下面的命令中填写实际下载的文件名。旧示例中的名称可能与当前版本不同。

### 3. 启动虚拟机 { #3-run-it }

```bash
qemu-system-x86_64 \
  -bios /usr/share/ovmf/OVMF.fd \
  -m 2048 \
  -display gtk,gl=on \
  -device virtio-net,netdev=net0 \
  -netdev user,id=net0,hostfwd=tcp:127.0.0.1:5800-:22 \
  -drive if=none,id=root,file=./Armbian_<version>_Uefi-x86_<release>_cloud_<kernel>_minimal.img.qcow2,format=qcow2 \
  -device virtio-blk,drive=root
```

QEMU 会打开一个窗口，镜像随即启动。完成测试后，可以登录虚拟机并运行 `poweroff`，或关闭窗口。

### 参数说明 { #what-each-switch-does }

- `-bios /usr/share/ovmf/OVMF.fd`：加载 OVMF 软件包提供的 UEFI 固件。该云镜像需要 UEFI 启动。
- `-m 2048`：为虚拟机分配 2048 MB 内存。
- `-display gtk,gl=on`：在 GTK 窗口显示虚拟机，并启用 OpenGL。
- `-device virtio-net,netdev=net0`：添加连接到 `net0` 的 virtio 网卡。
- `-netdev user,id=net0,hostfwd=tcp:127.0.0.1:5800-:22`：启用用户模式网络，将主机的 5800 端口转发到虚拟机的 22 端口。绑定地址为 `127.0.0.1`，所以只有这台主机可以通过此端口连接虚拟机的 SSH。
- `-drive if=none,id=root,file=...,format=qcow2`：把 qcow2 镜像附加为名叫 `root` 的磁盘。
- `-device virtio-blk,drive=root`：以 virtio 块设备的形式向虚拟机提供该磁盘，以便从它启动。

### 登录 { #logging-in }

可以在图形窗口中登录，也可以从主机通过 SSH 登录：

```bash
ssh -p 5800 root@127.0.0.1
```

初始密码为 `1234`。首次启动时会提示更改 root 密码并创建用户账户，参见[首次启动与登录](/getting-started/first-boot-and-login/)。

图形窗口出现登录提示，只能说明镜像已启动。还需要通过上述命令成功登录 SSH，才能确认此镜像在虚拟机中具备网络连接并接受 SSH 登录。

## 测试自行构建的镜像：QEMU 板型 { #test-an-image-you-built-the-qemu-board-targets }

构建框架提供三个用于 QEMU 测试的板型。下载页不发布这些镜像，需要自行构建：

- `qemu-uefi-x86`：与前面的云镜像一样，通过 UEFI 启动，使用上一节的 OVMF 命令运行。
- `qemu-uboot-x86`：在 x86 上通过 U-Boot 启动。构建会在镜像旁生成 `u-boot.rom`，由 QEMU 通过 `-bios` 作为固件加载。
- `qemu-uboot-arm64`：在 ARM `virt` 机器上通过 U-Boot 启动。构建会在镜像旁生成用于加载固件的 `u-boot.bin`。

构建方式与普通板型相同，例如：

```bash
./compile.sh build BOARD=qemu-uboot-x86 BRANCH=current RELEASE=trixie ENABLE_EXTENSIONS=image-output-qcow2
```

三种目标都需要添加 `ENABLE_EXTENSIONS=image-output-qcow2`。否则只会生成原始的 `.img` 文件，下文 QEMU 命令需要的 `.img.qcow2` 文件不会生成。

构建环境的完整配置见[构建入门指南](/build-framework/getting-started/)。

### 在 x86 上使用 U-Boot { #u-boot-on-x86 }

在支持 KVM 加速的 Linux 上运行：

```bash
qemu-system-x86_64 -accel kvm -machine q35,vmport=off -smp 8 -nographic \
  -bios <version>.u-boot.rom -m 2048 \
  -nic user,model=virtio-net-pci \
  -device virtio-blk-pci,drive=drive0,bootindex=0 \
  -drive if=none,media=disk,id=drive0,file=<version>.img.qcow2,discard=unmap,detect-zeroes=unmap
```

将 `<version>` 替换为实际构建的镜像版本。`-nographic` 表示不打开图形窗口，串口控制台在当前终端中显示。`-accel kvm` 需要 x86 Linux 主机的 KVM 支持。

macOS 上请去掉 `-accel kvm`。按上游示例使用纯模拟模式，以免 U-Boot 在切换加速方式时卡住。纯模拟运行较慢。

```bash
qemu-system-x86_64 -machine q35,vmport=off -smp 8 -nographic \
  -bios <version>.u-boot.rom -m 2048 \
  -nic user,model=virtio-net-pci \
  -device virtio-blk-pci,drive=drive0,bootindex=0 \
  -drive if=none,media=disk,id=drive0,file=<version>.img.qcow2,discard=unmap,detect-zeroes=unmap
```

### 在 ARM64 上使用 U-Boot { #u-boot-on-arm64 }

使用 virtio 网络和存储设备：

```bash
qemu-system-aarch64 -m 2048 -machine virt -nographic -cpu cortex-a72 \
  -bios <version>.u-boot.bin \
  -nic user,model=virtio-net-pci \
  -drive if=none,media=disk,id=drive0,file=<version>.img.qcow2,discard=unmap,detect-zeroes=unmap \
  -device virtio-blk-pci,drive=drive0,bootindex=0
```

在支持 KVM 的 ARM64 主机上，可以尝试为同一条命令加上 `-accel kvm`。若要以 NVMe 磁盘代替 virtio 存储，使用：

```bash
qemu-system-aarch64 -m 2048 -machine virt -nographic -cpu cortex-a57 \
  -bios <version>.u-boot.bin \
  -drive if=none,file=<version>.img.qcow2,id=armbian \
  -device nvme,drive=armbian,serial=serialnumber
```

通过终端中的串口控制台登录。首次启动使用 `root` 和密码 `1234`，之后按提示设置新密码。这些命令未将主机端口转发到虚拟机，请通过控制台操作。

## 使用 Incus 测试 { #other-ways-to-test-incus }

Incus 也能使用同一份 qcow2 镜像运行虚拟机，具体设置可参考 [Incus 文档](https://linuxcontainers.org/incus/docs/main/)。

若要进一步自动检查镜像能否启动、联网和接受 SSH，需要自行配置自动化。本页只提供手动测试示例。
