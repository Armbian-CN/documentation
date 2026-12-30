---
title: 构建基础设施
seo_title: "Armbian 构建基础设施与服务器集群"
description: "查看编译 Armbian 的构建服务器。CPU 线程数、内存和位置来自 NetBox，同时列出每台服务器运行的 GitHub 运行器进程。"
---
# 构建基础设施 { #build-machinery }

本页列出用于编译 Armbian 的构建服务器。每台服务器的 CPU 线程数、内存容量和位置来自 [NetBox](https://netbox.armbian.com/)，运行器进程数量来自 [GitHub 组织](https://github.com/armbian)。

!!! note "按需开机"

    部分服务器平时处于**待机状态，有构建需求时才启动**，队列清空后再次停机，以减少空闲能耗和运行成本。如果服务器只有少数运行器在线，或全部离线，它可能只是处于休眠状态。

<!-- build-machinery:start -->
## 构建服务器 { #build-servers }

**20** 台服务器 · **802** 个线程 · **2497** GB 内存 · **359** 个运行器（其中 **304** 个在线）。

| 服务器 | 位置 | 线程 | 内存 | 运行器 | 状态 |
|:-------|:---------|--------:|----:|--------:|:------:|
| `insa-trixie` | Hetzner Nuremberg | 176 | 384 GB | 39 | 启用 |
| `ampere-1` | Armbian Datacenter | 128 | 512 GB | 64 | 启用 |
| `kspace` | Armbian Estonia | 128 | 256 GB | 32 | 启用 |
| `stpete` | Armbian St. Petersburg | 80 | 377 GB | 39 | 启用 |
| `github` | GitHub | 40 | 137 GB | 20 | 启用 |
| `rack-ryzen` | Armbian Datacenter | 32 | 125 GB | 15 | 启用 |
| `xogium` | Armbian France | 32 | 125 GB | 12 | 启用 |
| `geekom` | Armbian Datacenter | 20 | 62 GB | 8 | 启用 |
| `vps8000-1` | Netcup Germany | 18 | 62 GB | 16 | 启用 |
| `vps8000-2` | Netcup Germany | 18 | 62 GB | 16 | 启用 |
| `cats` | Auroradev Las Vegas | 16 | 32 GB | 6 | 启用 |
| `cats-wyoming` | Auroradev Kansas City | 16 | 64 GB | 8 | 启用 |
| `oregon-1` | University of Oregon | 16 | 32 GB | 7 | 启用 |
| `oregon-2` | University of Oregon | 16 | 32 GB | 7 | 启用 |
| `stmir` | Armbian St. Petersburg | 16 | 94 GB | 12 | 启用 |
| `minisforum-big` | Imola | 12 | 62 GB | 16 | 启用 |
| `vps3000-1` | Netcup Germany | 12 | 24 GB | 8 | 启用 |
| `repoassembly` | Netcup Germany | 10 | 16 GB | 26 | 启用 |
| `werner-trixie` | Hetzner Nuremberg | 8 | 31 GB | 4 | 启用 |
| `xogium-ryzen` | Armbian France | 8 | 8 GB | 4 | 启用 |

<!-- build-machinery:end -->
