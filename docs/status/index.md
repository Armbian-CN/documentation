---
title: 项目状态
seo_title: "Armbian 项目状态：开发板、下载与基础设施"
description: "查看 Armbian 项目的最新状态，包括受测开发板、Wi-Fi 性能、下载镜像、软件包仓库和镜像站网络。数据自动更新。"
---
# 项目状态 { #project-status }

本栏目汇集了项目的**最新自动生成报告**，涵盖受测硬件、发布的镜像和软件包，以及分发这些内容的基础设施。报告反映项目当前的状态，由定时任务刷新。

!!! info "自动生成"

    下列各页均根据原始数据源（如自动化测试设备集群、NetBox、`armbian-images.json` 和 apt 索引）重新生成。数据会随时间变化，应将其视为生成时的快照。

## 硬件 { #hardware }

<div class="grid cards" markdown>

- :material-check-decagram: **[Wi-Fi 性能](wifi-performance.md)**

    自动化测试设备集群测得的各开发板和无线芯片的吞吐量。

- :material-developer-board: **[受测开发板](board-tests.md)**

    自动化测试设备集群中各开发板的升级、重启、性能、DVFS 和网络测试结果。

- :material-database: **[数据中心开发板](boards.md)**

    查看测试数据中心内哪些开发板正常运行、哪些发生故障。

</div>

## 下载与软件包仓库 { #downloads-repository }

<div class="grid cards" markdown>

- :material-server-network: **[镜像站网络](mirrors.md)**

    查看下载重定向服务、各活跃镜像站及其提供的内容。

- :material-download: **[下载镜像](download-images.md)**

    查看每种开发板已发布的镜像，以及镜像过旧、缺失或开发板支持级别非标准等异常。

- :material-package-variant: **[软件包仓库](package-repository.md)**

    查看 `apt.armbian.com` 中的软件包和内核版本、落后的内核系列及内核头文件包缺失情况。

- :material-server: **[构建基础设施](build-machinery.md)**

    查看构建服务器的 CPU 线程数、内存容量、位置和运行器数量。

</div>
