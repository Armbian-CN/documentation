---
title: 下载镜像
seo_title: "Armbian 下载镜像覆盖范围与异常"
description: "了解 dl.armbian.com 为各开发板发布的 Armbian 镜像，并查看镜像过旧、非标准支持开发板和受支持开发板缺少镜像等异常。"
---
# 下载镜像 { #download-images }

本页以 [`armbian-images.json`](https://github.armbian.com/armbian-images.json) 为准，列出各渠道发布的镜像数量和需要处理的异常，包括最新可下载镜像落后于当前发布版本、按开发板提供的下载中包含非标准支持开发板、受支持开发板没有可下载镜像，以及为不支持视频输出的开发板提供了桌面镜像。

<!-- download-images:start -->

## 下载镜像报告 { #download-images-report }

_来源：`https://github.armbian.com/armbian-images.json`。共 2495 个镜像资源，覆盖 452 种开发板，生成时间为 2026-12-28 17:49 UTC。_

## 概览 { #overview }

| 渠道 | 镜像数 | 开发板数 | 版本 |
| --- | --- | --- | --- |
| 下载（dl.armbian.com，按开发板发布） | 981 | 184 | 5 个版本（…26.11.10） |
| 社区夜间构建 | 965 | 267 | 26.11.0-trunk.181 |
| CI 夜间构建 | 407 | 182 | 27.2.0-trunk.2 |
| 专用镜像（kali/omv/homeassistant） | 141 | 116 | 26.11.10 |
| 孤立镜像（无对应仓库） | 1 | 1 | 26.11.11 |

当前下载版本：**26.11.10/26.11.7/26.11.3**。

## 非标准支持的开发板 { #non-standard-boards }

_有 **1** 种 `csc`、`wip` 或 `tvb` 开发板的镜像出现在按开发板提供下载的主站点 `dl.armbian.com` 上。_

| 开发板 | 支持级别 | 最新版本 | 名称 |
| --- | --- | --- | --- |
| ztl-a568 | `csc` | 26.11.3 | A568 |

## 缺少可下载镜像 { #missing-download-images }

_有 **1** 种 `conf`（标准支持）开发板在 `dl.armbian.com` 上没有镜像。此类开发板可能只有夜间构建或专用镜像，也可能完全没有镜像。_

| 开发板 | 名称 | 所在渠道 |
| --- | --- | --- |
| bananapim1plus | Banana Pi M1+ | CI |

<!-- download-images:end -->
