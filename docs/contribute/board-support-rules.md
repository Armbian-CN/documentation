---
seo_title: "Armbian 开发板支持级别和维护规则"
description: "了解 Armbian 单板计算机支持规则，包括白金级、标准和社区维护各级别的权益及对维护者的要求。"
comments: true
---
# 开发板支持规则 { #board-support-rules }

## 概览 { #overview }

本页说明以下支持级别的定义、判定标准和相互关系。

- [白金级支持](#platinum-support)
- [标准支持](#standard-support)
- [社区维护](#community-maintained)
- [准备阶段](#staging)

## 白金级支持 { #platinum-support }

白金级支持面向与 Armbian 项目建立商业合作的伙伴，具体条款超出本文范围。

### 联系我们 { #contact-us }

请[联系 Armbian](https://www.armbian.com/contact/) 管理团队获取详情。

## 标准支持 { #standard-support }

### 权益 { #benefits }

* Armbian 会通过[镜像站网络](/status/mirrors/)发布和分发稳定镜像，自动选择就近的镜像站。
* Armbian 会在 GitHub 和各开发板下载页面发布和分发滚动[镜像](https://github.com/armbian/os/releases/latest)。
* 团队会尽力帮助单板计算机维护者确保与 [Armbian 构建框架](https://github.com/armbian/build)兼容。
* 团队会尽力运用自身专长，协助维护者解决常见难题。
* 团队会尽力通过[自动化测试](https://github.com/armbian/os#latest-smoke-tests-results)检验硬件的基本功能。
* Armbian 社区基金将尽力向维护者提供补偿 [[1]](https://github.com/sponsors/armbian) [[2]](https://liberapay.com/armbian) [[3]](https://forum.armbian.com/crowdfunding/)。

### 要求 { #requirements }

单板计算机要获得支持，须满足以下条件。

* 该设备须对 Armbian 项目有益。
* Armbian 团队须确认并同意各开发板的支持状态。
* 必须指定一名有 GitHub ID 的个人担任维护者，并在[开发板配置文件](https://github.com/armbian/build/tree/main/config/boards)的 BOARD_MAINTAINER 中登记。
* 该维护者须承诺在 Armbian 论坛上尽力为该单板计算机提供支持。
* 维护者必须参与[发布流程](https://docs.armbian.com/releases/release-model/#cutting-a-release)。
* 发布期间，维护者须确认设备已经过测试、运行稳定且可以发布。
* 维护者必须能接触所支持的实体设备。
* 维护者可以使用化名，但须向 Armbian 管理团队[提供真实身份](https://www.armbian.com/update-data/)。
* 建议维护者参加每周三中欧时间（CET）19:00 举行的[开发者会议](https://forum.armbian.com/events/)。
* 全部支持工作由维护者和 Armbian 团队承担时，会标为「Pro bono」（公益支持）。

???+ Info "补充条件"

    * 如果维护者和 Armbian 团队承担的负担过重，是否提供支持取决于[众筹活动](https://forum.armbian.com/crowdfunding/)能否成功。
    * 支持资格按单块板型认定。开发板系列或一组相关设备须分别认定。
    * 一名维护者可以支持多台设备，但每种单板计算机都须满足上述全部要求。
    * 任何个人均可成为标准支持单板计算机的维护者。
    * 如果错过一次主要版本发布，开发板会立即失去 Armbian 标准支持资格，降为社区维护，Armbian 团队批准豁免的情况除外。

## 社区维护 { #community-maintained }

社区维护设备目前无人主动监督或开发，Armbian 团队无法确认其支持状态。此类别合并了过去的 CSC（社区支持配置）和 EOS（终止支持）。这些设备可能随时从 Armbian 代码库中移除。暂时保留代码是为了方便社区成员尝试恢复维护。

此类单板计算机的支持完全由社区提供。

### 权益 { #benefits_1 }

* Armbian 会通过[镜像站网络](https://github.com/armbian/mirror)发布和分发镜像。
* Armbian 会发布和分发每日滚动[镜像](https://github.com/armbian/os/releases/latest)。
* 定期构建软件包并发布到 Armbian 的 apt 仓库。
* 镜像未经测试。问题反馈和修复由社区负责。

### 要求 { #requirements_1 }

* 补丁或组件须保持 Armbian 构建框架可用。
* 补丁或组件须保证受支持开发板及其他 CSC 配置仍能构建。
* 拉取请求须经社区审核。社区支持单板计算机的相关代码由社区审核。
* 通常应能正常使用。
* 通常应能得到社区和上游的定期维护。

## 准备阶段 { #staging }

已有维护者承诺维护，但尚未具备发布稳定镜像条件的单板计算机，归入开发中（WIP）状态。

### 权益 { #benefits_2 }

准备阶段的单板计算机享有社区维护级别的全部权益。

* Armbian 发布定期或夜间构建的命令行镜像。
* 团队尽力帮助单板计算机维护者确保与 [Armbian 构建框架](https://github.com/armbian/build)兼容。
* 团队尽力运用自身专长，协助维护者解决常见难题。
* 有资格升级至标准支持。

### 要求 { #requirements_2 }

* 必须满足标准支持条件。
* 必须有持续的开发活动。
* 大多数情况下须能成功编译。
