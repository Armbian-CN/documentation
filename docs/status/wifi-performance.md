---
title: Wi-Fi 性能
seo_title: "Armbian Wi-Fi 网卡性能基准测试"
description: "查看 Armbian 自动化测试实验室实测的单板计算机 USB、SDIO 和 PCI 无线网卡吞吐量。"
---
# Wi-Fi 性能 { #wi-fi-performance }

所有无线网卡都在相同条件下测试，与同一个无线接入点（AP）相距 1–2 米并连接至该接入点。测试覆盖 USB、SDIO、PCI 等接口类型，以评估不同硬件配置的性能。

<!-- DUT-START -->

## 测试结果 { #results }

_测量时间：2026-07-01 11:47 UTC_

**48** 条无线链路 · ✅ **48** 条通过 · 📶 峰值 ↑ **681** / ↓ **868** Mbps

#### Wi-Fi 7 · 802.11be

| 芯片 | 接口 | 信道 | ↑ 上传（Mbps） | ↓ 下载（Mbps） |
|:--|:--|:--|--:|--:|
| <abbr title="搭载开发板：Rock 5B Plus">MediaTek MT7925</abbr> | PCIe | 6215 MHz @ 160 | 681 | 868 |
| <abbr title="搭载开发板：Orange Pi 5 Plus">Qualcomm WCN7851</abbr> | PCIe | 5240 MHz @ 160 | 232 | 784 |

#### Wi-Fi 6 · 802.11ax

| 芯片 | 接口 | 信道 | ↑ 上传（Mbps） | ↓ 下载（Mbps） |
|:--|:--|:--|--:|--:|
| <abbr title="搭载开发板：Orange Pi 5 Plus">MediaTek MT7921</abbr> | USB | 5240 MHz @ 80 | 646 | 350 |
| <abbr title="搭载开发板：Rock 5B">Realtek RTL8852BE</abbr> | PCIe | 5240 MHz @ 80 | 199 | 609 |
| <abbr title="搭载开发板：Rock 5T">Realtek RTL8852BE</abbr> | PCIe | 5240 MHz @ 80 | 348 | 450 |
| <abbr title="搭载开发板：Tinker Board 2">Realtek RTL8852AE</abbr> | PCIe | 5240 MHz @ 80 | 332 | 416 |
| <abbr title="搭载开发板：BananaPi BPI-F3">Realtek RTL8852BS</abbr> | SDIO | 5240 MHz @ 80 | 352 | 394 |

#### Wi-Fi 5 · 802.11ac

| 芯片 | 接口 | 信道 | ↑ 上传（Mbps） | ↓ 下载（Mbps） |
|:--|:--|:--|--:|--:|
| <abbr title="搭载开发板：Pine H64">Realtek RTL8812AU</abbr> | USB | 5240 MHz @ 80 | 200 | 271 |
| <abbr title="搭载开发板：BananaPi BPI-F3">Realtek RTL8822BU</abbr> | USB | 5240 MHz @ 80 | 265 | 132 |
| <abbr title="搭载开发板：Helios4">Realtek RTL8821CU</abbr> | USB | 5240 MHz @ 80 | 259 | 241 |
| <abbr title="搭载开发板：Raspberry Pi">Broadcom (brcmfmac)</abbr> | SDIO | 5240 MHz @ 80 | 247 | 182 |
| <abbr title="搭载开发板：NanoPi M4V2">MediaTek MT7610</abbr> | USB | 5240 MHz @ 80 | 131 | 245 |
| <abbr title="搭载开发板：NanoPi M4V2">Broadcom BCM4356</abbr> | SDIO | 5240 MHz @ 40 | 122 | 209 |
| <abbr title="搭载开发板：Orange Pi Zero2">Unisoc UWE5622</abbr> | — | — | 132 | 93 |
| <abbr title="搭载开发板：Tanix TX6">Realtek RTL8822CS</abbr> | SDIO | 5240 MHz @ 80 | 119 | 103 |
| <abbr title="搭载开发板：Orange Pi 3">Broadcom (brcmfmac)</abbr> | SDIO | 5240 MHz @ 80 | 19 | 108 |
| <abbr title="搭载开发板：Khadas VIM2">Broadcom (brcmfmac)</abbr> | SDIO | 5240 MHz @ 40 | 105 | 97 |
| <abbr title="搭载开发板：NanoPi M5">Realtek RTL8822CS</abbr> | SDIO | 5240 MHz @ 80 | 44 | 88 |
| <abbr title="搭载开发板：Banana Pi CM4IO">Realtek RTL8821CU</abbr> | USB | 2437 MHz @ 20 | 45 | 36 |
| <abbr title="搭载开发板：OrangePi 3 LTS">Unisoc (unisoc_wifi)</abbr> | — | — | 44 | 22 |
| <abbr title="搭载开发板：Banana Pi M2Pro">Realtek RTL8821CU</abbr> | USB | 2437 MHz @ 20 | 28 | 43 |
| <abbr title="搭载开发板：Khadas VIM3">Broadcom (brcmfmac)</abbr> | SDIO | 5240 MHz @ 80 | 39 | 42 |
| <abbr title="搭载开发板：Orange Pi Lite 2">Broadcom (brcmfmac)</abbr> | SDIO | 2437 MHz @ 20 | 29 | 37 |
| <abbr title="搭载开发板：Banana Pi CM4IO">Realtek RTL8822CS</abbr> | SDIO | 2437 MHz @ 20 | 15 | 28 |
| <abbr title="搭载开发板：UEFI x86">Broadcom (brcmfmac)</abbr> | SDIO | 5240 MHz @ 40 | 25 | 22 |
| <abbr title="搭载开发板：Khadas VIM1">Broadcom (brcmfmac)</abbr> | SDIO | 5240 MHz @ 40 | 6 | 22 |

#### Wi-Fi 4 · 802.11n

| 芯片 | 接口 | 信道 | ↑ 上传（Mbps） | ↓ 下载（Mbps） |
|:--|:--|:--|--:|--:|
| <abbr title="搭载开发板：Odroid C4">Ralink RT5572</abbr> | USB | 5240 MHz @ 40 | 56 | 93 |
| <abbr title="搭载开发板：Rock 5T">Ralink RT5572</abbr> | USB | 5240 MHz @ 40 | 53 | 73 |
| <abbr title="搭载开发板：Banana Pi M2 Ultra">Broadcom (brcmfmac)</abbr> | SDIO | 2437 MHz @ 20 | 33 | 44 |
| <abbr title="搭载开发板：NanoPi R4S">Ralink RT5370</abbr> | USB | 2437 MHz @ 20 | 40 | 25 |
| <abbr title="搭载开发板：Banana Pi M5">Realtek RTL8192CU</abbr> | USB | 2437 MHz @ 20 | 37 | 27 |
| <abbr title="搭载开发板：Orange Pi Zero Plus">Realtek RTL8189FS</abbr> | SDIO | — | 35 | 26 |
| <abbr title="搭载开发板：Udoo">Ralink RT5370</abbr> | USB | 2437 MHz @ 20 | 34 | 18 |
| <abbr title="搭载开发板：Orange Pi Zero Plus">Realtek RTL8189FS</abbr> | SDIO | — | 33 | 27 |
| <abbr title="搭载开发板：Orange Pi R1">Realtek RTL8189ES</abbr> | SDIO | — | 29 | 29 |
| <abbr title="搭载开发板：Tanix TX6">Ralink RT2870/RT3070</abbr> | USB | 2437 MHz @ 20 | 28 | 10 |
| <abbr title="搭载开发板：Orange Pi R1">Realtek RTL8189ES</abbr> | SDIO | — | 26 | 25 |
| <abbr title="搭载开发板：Raspberry Pi">Broadcom (brcmfmac)</abbr> | SDIO | 2437 MHz @ 20 | 17 | 24 |
| <abbr title="搭载开发板：Inovato Quadra">XRadio XR819</abbr> | SDIO | 2437 MHz @ 20 | 12 | 23 |
| <abbr title="搭载开发板：Cubox i2eX/i4">Broadcom (brcmfmac)</abbr> | SDIO | 2437 MHz @ 20 | 21 | 22 |
| <abbr title="搭载开发板：NanoPi K2">Broadcom (brcmfmac)</abbr> | SDIO | 2437 MHz @ 20 | 15 | 22 |
| <abbr title="搭载开发板：Cubietruck">Broadcom (brcmfmac)</abbr> | SDIO | 2437 MHz @ 20 | 14 | 21 |
| <abbr title="搭载开发板：Banana Pi Pro">Broadcom (brcmfmac)</abbr> | SDIO | 2437 MHz @ 20 | 16 | 19 |
| <abbr title="搭载开发板：Orange Pi Zero">XRadio XR819</abbr> | SDIO | 2437 MHz @ 20 | 5 | 17 |
| <abbr title="搭载开发板：Rock 5B Plus">Realtek RTL8723BU 802.11b/g/n</abbr> | USB | 2437 MHz @ 20 | 13 | 17 |
| <abbr title="搭载开发板：NanoPi R1">Broadcom (brcmfmac)</abbr> | SDIO | 2437 MHz @ 20 | 13 | 15 |
| <abbr title="搭载开发板：NanoPi Duo">XRadio XR819</abbr> | SDIO | 2437 MHz @ 20 | 1 | 14 |
| <abbr title="搭载开发板：Orange Pi Zero">MediaTek MT7601</abbr> | USB | 2437 MHz @ 20 | 12 | 13 |

<!-- DUT-STOP -->

## 测试设备 { #test-equipment }

所有网卡均连接至同一个**接入点** [Zyxel NWA130BE（Wi-Fi 7）](https://amzn.to/428dvnH)，使各开发板的吞吐量可以相互比较。受测开发板及其无线硬件见上方的[测试结果](#results)。

## 软件与基础设施 { #software-and-infrastructure }

实验室以 [NetBox](https://docs.armbian.com/software/netbox/) 为准，记录各开发板、硬件能力和接线情况。Armbian 自动化测试框架读取资产清单，通过自托管的 GitHub Actions 操作各开发板，并通过 `armbian/infra` 控制电源。

## 测试方法 { #methodology }

无线吞吐量测试是 Armbian 开发板自动化测试流程中的一步。对每块开发板执行以下操作。

1. **开机并写入镜像**。为开发板通电，在硬件允许时写入全新的 Armbian 镜像。无法重新写入镜像的开发板在现有系统中测试。
2. **配置并连接网络**。完成首次登录，配置固定的实验室 IP，并连接到同一接入点的 Wi-Fi 网络（SSID），随后确认连接正常。
3. **使用 iperf3 测量**。开发板作为客户端运行 `iperf3`，分别绑定各接口的源地址，与实验室中央服务器进行双向测试，即上传（开发板 → 服务器）和下载（`-R`，服务器 → 开发板）。有效吞吐量以 Mbit/s 记录。
4. **补充 NetBox 信息**。为每条结果标注接口类型、Wi-Fi 芯片、信道频率和带宽，注明测量时使用的硬件。
5. **恢复配置并关机**。恢复原有的有线网络配置，上传测试结果，然后关闭开发板。

测试结果按时间序列发布，因此某块开发板的吞吐量一旦下降，就能看到性能退化。

## 参与贡献 { #contribute }

- 协助开发和维护测试系统。你可以帮助改进测试基础设施，提高测试结果的准确性和可靠性。

- 捐赠硬件。无线网卡和其他设备都能扩展测试能力。我们尤其需要尚未纳入测试系统的[新款无线网卡](https://www.amazon.de/hz/wishlist/ls/1GA17IGQ2MF0V?ref_=wl_share)。捐赠可以帮助我们扩大测试范围并开展更深入的测试。

- 加入团队。我们欢迎[认同项目方向、愿意参与开发新测试方案的贡献者](https://forum.armbian.com/staffapplications/)。无论你有相关经验还是刚开始学习，都可以参与。

## 其他资源 { #other-resources }

- [Linux USB 无线网卡资料](https://github.com/morrownr/USB-WiFi)
- [Linux Wireless 官方文档](https://wireless.docs.kernel.org/en/latest/index.html)
- [Armbian 论坛开发板块（高级用户）](https://forum.armbian.com/forum/4-advanced-users-development/)
