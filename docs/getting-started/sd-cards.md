---
title: 选择 SD 卡
seo_title: "为 Armbian 选择 SD 卡"
description: "了解如何为 Armbian 选择可靠的 SD 卡，包括 A1/A2 应用性能等级、选购建议、假卡辨别和 F3 或 H2testw 测试。"
---
# 选择 SD 卡 { #choosing-an-sd-card }

据上游文档估计，超过 95% 的 Armbian 无法启动或运行不稳定的报告与 **SD 卡**或**电源**有关。存储介质的可靠性会直接影响 Armbian 的稳定性，因此选卡和选板同样重要。

## 为什么 SD 卡很重要 { #why-the-card-matters }

单板计算机将 SD 卡作为**系统盘**使用，经常进行小块随机读写。相机则多进行大块连续传输。Class 10、U1/U3 和 V30 等常见速度等级衡量的是**顺序传输速度**。操作系统更关心**随机读写 IOPS**（每秒输入输出操作次数），SD 协会为此制定了 [**应用性能等级**](https://www.sdcard.org/developers/overview/application/index.html) A1 和 A2。

| 应用性能等级 | 标识 | 最低随机读取性能 | 最低随机写入性能 | 最低持续顺序写入速度 |
|---|---|---|---|---|
| 1 级（A1） | ![A1 标识](../images/a1-logo.png) | 1500 IOPS（4 KiB） | 500 IOPS（4 KiB） | 10 MB/s |
| 2 级（A2） | ![A2 标识](../images/a2-logo.png) | 4000 IOPS（4 KiB） | 2000 IOPS（4 KiB） | 10 MB/s |

## 选购建议 { #what-to-buy }

建议选用符合以下条件的卡：

- **A1 或 A2 等级。** 两种等级都可以选购。A2 标称的性能需要主机和 SD 卡都支持 A2 功能。在不支持 A2 的开发板或读卡器上，不要仅凭标识预期更高的性能。参见 [SD 协会的应用性能说明](https://www.sdcard.org/developers/sd-standard-overview/application-performance-class/)。
- **至少为 UHS-I，速度等级为 U3 / V30。** 更高的顺序写入速度有助于加快镜像写入和大文件写入。
- **容量不小于 32 GB。** 容量较小的卡更容易磨损，镜像和更新也需要足够空间。
- **来自信誉良好的品牌。** Samsung、SanDisk、Lexar、Kingston 等都提供合适的 A1/A2 卡。请选择口碑良好的型号，并从可信卖家购买。

如果设备需要**全天候运行、频繁写日志或大量写入**，建议选择**高耐久型** SD 卡，例如用于行车记录仪或监控摄像头的型号。这类卡通常比普通消费级卡更耐用。

建议避开以下产品：

- **SD Express 卡。** 这类卡保留了兼容的 SD/UHS-I 接口，可以在普通读卡器中使用。但多数单板计算机的读卡器无法使用它的 PCIe/NVMe 通道，性能优势也就无法发挥。只有在板卡文档明确说明支持 SD Express 时，才考虑购买。
- **无品牌、价格异常低或来历不明的卡。** 市面上有不少假卡，见下文。

!!! tip "延伸阅读"
    社区维护的 [SwitchRoot SD 卡指南](https://wiki.switchroot.org/wiki/sd-card-guide)汇总了不同品牌的测试结果，也列出了应避开的型号。其排名、性能和兼容性数据来自 Nintendo Switch（DDR200、hekate），可以作为选购参考。实际表现仍取决于你的 Armbian 开发板和读卡器。该指南关于识别假卡的建议也可用于其他设备。

## 使用前测试 SD 卡 { #check-the-card-before-you-trust-it }

假卡和故障卡是启动失败和数据损坏的常见原因。**每张新卡和疑似有问题的卡**都应使用以下工具测试：

- [F3](https://fight-flash-fraud.readthedocs.io/en/stable/)（Linux 或 macOS）
- [H2testw](https://www.heise.de/download/product/h2testw-50539)（Windows）

这两种工具通过写满存储空间并回读进行测试。**请先备份现有数据，在空卡上测试。** H2testw 的完整测试需要先格式化卡。测试能发现[虚报容量的假卡](https://www.happybison.com/reviews/how-to-check-and-spot-fake-micro-sd-card-8/)以及读写错误。建议购买后立即测试，发现问题可以及时退货。通过测试的正品卡以后仍可能发生故障。

## 重新使用旧卡 { #reusing-an-old-card }

用过的卡可能出现写入性能下降。写入 Armbian 前，可以用 SD 协会的 [SD Memory Card Formatter](https://www.sdcard.org/downloads/formatter/)重新格式化。它会按适合 SD 卡的文件系统和对齐方式重新写入，可能有助于恢复性能。格式化前请备份数据。参见[社区讨论](https://forum.armbian.com/topic/954-sd-card-performance/page/3/&tab=comments#comment-49811)。如果格式化后仍然缓慢或出现错误，请换卡。

选好并测试 SD 卡后，继续[写入镜像](writing-the-image.md)。
