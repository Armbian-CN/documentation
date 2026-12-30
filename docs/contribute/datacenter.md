---
seo_title: "Armbian 开发板维护者的数据中心访问权限"
description: "了解如何访问 Armbian 数据中心的硬件实验室，申请加入 GitHub 上的 board-maintainers 团队，并通过 VPN 在实体开发板上调试和测试。"
---

# 数据中心访问权限 { #datacenter-access }

<div class="gallery-row" markdown>
![Armbian 数据中心的开发板测试流程，包括设备发现与 NetBox 清单、GitHub Actions 编排、电源控制和结果发布](../images/datacenter-architecture.png){ data-gallery="datacenter" loading=lazy }
![Armbian 数据中心机架中已接通电源和网络的单板计算机](../images/datacenter-rack-1.jpg){ data-gallery="datacenter" loading=lazy }
![实验室机架侧面，可见开发板、SD 卡切换器和 USB 串行控制台](../images/datacenter-rack-2.jpg){ data-gallery="datacenter" loading=lazy }
![交换机与服务器层，可见网管交换机、PDU 和构建服务器](../images/datacenter-rack-3.jpg){ data-gallery="datacenter" loading=lazy }
![机架正面全景，可见构建服务器、HDMI KVM 切换器、开发板和交换机](../images/datacenter-rack-4.jpg){ data-gallery="datacenter" loading=lazy }
![机架侧面，可见开发板、SD 卡烧录器和交换机上方的 USB 集线器](../images/datacenter-rack-5.jpg){ data-gallery="datacenter" loading=lazy }
![放置开发板的托架、成组的 SD 卡烧录器和 USB 供电集线器](../images/datacenter-rack-6.jpg){ data-gallery="datacenter" loading=lazy }
![俯视控制线路，可见继电器板和 Meanwell 电源](../images/datacenter-rack-7.jpg){ data-gallery="datacenter" loading=lazy }
![带标签的开发板特写，包括 Khadas VIM、ROCK 5T 和 BPI M2 Pro](../images/datacenter-rack-8.jpg){ data-gallery="datacenter" loading=lazy }
![接入有源集线器的一组 USB 串行控制台适配器](../images/datacenter-rack-9.jpg){ data-gallery="datacenter" loading=lazy }
![NetBox 的控制台服务器端口映射，列出各 USB 串口适配器对应的开发板和 TCP 端口](../images/datacenter-netbox-consoles.png){ data-gallery="datacenter" loading=lazy }
![NetBox 的设备接口记录，列出开发板的有线、Wi-Fi 和交换机端口连接](../images/datacenter-netbox-interfaces.png){ data-gallery="datacenter" loading=lazy }
![infra 仓库中操作交换机、电源、控制台和运行器的脚本](../images/datacenter-infra-repo.png){ data-gallery="datacenter" loading=lazy }
</div>

Armbian 运营一个称为**数据中心**的硬件实验室。机架中的实体开发板接入网络，CI 会自动写入镜像、控制电源、启动设备、执行测试并记录测量结果。维护者可以远程访问开发板，在实际硬件上调试、复现问题和验证镜像。

## 实验室能力 { #what-the-lab-can-do }

每个测试台都按硬件能力接线，尽量实现远程控制。自动化测试会利用这些能力执行各项操作。

- **远程写入镜像**。目前仅部分自动化。SoC 能进入厂商 USB 恢复模式的开发板（如 Rockchip、MediaTek 和 Qualcomm）可通过网络重新写入镜像，无需现场操作。少数测试台也能用 SD 卡切换器完成此操作。这两种方式仍在试验中，仅覆盖少部分设备，详见本文末尾的提示。因此大部分测试仍从开发板上的现有系统开始，验证升级流程。
- **NFS 启动**。可以切换为通过 NFS 从实验室服务器挂载根文件系统，使用统一准备的文件系统。内核和 initrd 仍来自本地启动介质。默认从本地启动，只有明确切换后才使用 NFS。[数据中心开发板](/status/boards/)表格记录了各开发板的启动方式。
- **电源控制**。通过继电器 PDU、APC PDU 和 PoE 交换机分别控制各开发板。默认先请求操作系统关机，确认系统已停止后再切断电源，以便安全地在无人值守的情况下重新写入镜像。
- **功耗测量**。通过 PoE 供电的开发板会在整个测试过程中采样功耗，报告包含空闲和峰值功耗。
- **串行控制台服务器**。许多开发板的 UART 接到了可通过网络访问的控制台服务器。实验室有一台 48 端口设备，覆盖多数开发板。测试会记录整个启动过程，包括 U-Boot、内核及可能出现的内核恐慌。开发板无法连网时，只能通过串口查看这些信息。维护者也可交互连接同一个控制台。
- **网络吞吐量**。测试台使用与开发板网卡速率匹配的交换机，例如将 2.5 GbE 端口接到 2.5 GbE 交换机。多接口开发板通常会连接全部接口，避免结果只反映偶然接到的单个端口。实验室使用 iperf3 在**每个**接口上与本地服务器做双向测试。服务器运行四个 iperf3 守护进程，每个负责一项测试，可同时测量四块板。四条 2.5 GbE 链路正好对应服务器的 10 GbE 上行容量，避免各项测量争抢带宽。
- **无线网络和蓝牙**。对配有相关无线硬件的开发板，测试 Wi-Fi 关联及吞吐量，并检查蓝牙控制器。
- **基准性能与温度**。测量 CPU、内存和存储吞吐性能，确认 CPU 调频能达到标称最高频率，并记录负载下各温控区域的读数。

具体覆盖范围取决于各开发板测试台的接线。测试结果会自动发布。[数据中心开发板](/status/boards/)列出设备清单，[受测开发板](/status/board-tests/)列出每块板的结果，[Wi-Fi 性能](/status/wifi-performance/)列出无线吞吐量。

[**board-maintainers**](https://github.com/orgs/armbian/teams/board-maintainers) GitHub 团队成员可以通过 VPN 访问实验室。加入团队后才可按下文登录 VPN 并访问开发板。

## 申请访问权限 { #requesting-access }

`board-maintainers` 是可见团队，组织成员可自行申请加入。

- **如果你已经是 Armbian GitHub 组织成员**，打开 [board-maintainers 团队页面](https://github.com/orgs/armbian/teams/board-maintainers)，点击 **Request to join**。团队维护者会审核并批准申请。
- **如果你还不是组织成员**，请参阅[如何加入组织](index.md#organization-member)。加入后再按上述方式申请加入团队。

组织成员还可使用[成员存储空间](storage.md)，通过公共 SFTP 空间共享测试镜像和软件包。

## 通过 VPN（Netbird）连接 { #connect-via-vpn-netbird }

使用 [Netbird](https://netbird.io) 接入数据中心网络。这是一款基于 WireGuard 的网状 VPN，通过 **GitHub** 认证。使用 GitHub 账号登录后，系统会确认你属于 `board-maintainers` 团队，再允许接入。

### 1. 安装 Netbird 客户端 { #1-install-the-netbird-client }

在 Linux 上运行以下命令。

```bash
curl -fsSL https://pkgs.netbird.io/install.sh | sh
```

在 macOS 和 Windows 上，可从 [netbird.io/downloads](https://netbird.io/downloads) 安装客户端，也可使用 `brew`、`winget` 等工具。

### 2. 连接 Armbian 的 Netbird { #2-connect-to-armbians-netbird }

```bash
netbird up --management-url https://netbird.armbian.com
```

此操作会打开浏览器进行认证。

1. 在 Netbird 登录页面选择 **Continue with Authentik**。

    ![Netbird 登录页面的 Continue with Authentik 按钮](../images/authentic-2.png){ width=50% }

2. 在 *Armbian Auth* 页面，点击 *Log in* 下方的 **GitHub** 图标，并授权该请求。

    ![Armbian Auth 页面通过 GitHub 登录](../images/authentic-1.png){ width=50% }

GitHub 确认你是 `board-maintainers` 成员后，即可接入数据中心的网状网络。管理服务的 URL 会记住，下次只需运行 `netbird up`。

检查连接状态及分配的 VPN 地址。

```bash
netbird status
```

断开连接时，运行 `netbird down`。

## 访问开发板 { #access-boards }

接入数据中心网络后，可直接通过 IP 地址访问开发板。

在下方的[开发板](#boards)清单中查找所需型号和 IP 地址，然后以 **root** 用户通过 SSH 登录。

```bash
ssh root@<board-ip>        # e.g. ssh root@10.0.50.42
```

登录无需输入密码。每块开发板会将你的 GitHub 账号 SSH 公钥（`https://github.com/<your-username>.keys`）加入 root 的授权密钥列表。请确认发起连接的机器持有对应私钥。

无法访问开发板时，它可能已关机或正在测试。若访问权限缺失、开发板无响应等问题无法自行解决，请在 [Armbian Discord](https://discord.com/invite/armbian) 频道联系团队。

!!! warning "重新写入镜像功能仍在测试"
    自动重新写入镜像仍是实验功能。如果重写镜像后开发板无法启动或无响应，请在 [Armbian Discord](https://discord.com/invite/armbian) 报告，以便团队恢复设备。

## 开发板 { #boards }

[**数据中心开发板**](/status/boards/)状态页列出数据中心的开发板，以及其中运行正常和发生故障的设备。
