---
comments: true
---
# 开发板支持规则

## 概述

支持定义、标准和关系：

- [白金支持](#platinum-support)
- [标准支持](#standard-support)
- [社区维护](#community-maintained)
- [暂存](#)

## 白金支持

白金支持保留给与 Armbian 项目的业务关系，不在本文档范围内。

### 联系我们

请[联系 Armbian](https://www.armbian.com/contact/) 管理层以获取更多信息。

## 标准支持

### 优势

* Armbian 将通过其[镜像网络](https://docs.armbian.com/Mirrors/)发布和分发"稳定"镜像（通过自动最近镜像选择）
* Armbian 将发布和分发"滚动"[镜像](https://github.com/armbian/os/releases/latest)（在 GitHub 和单独下载页面上）
* 为 SBC 维护者提供最佳努力支持，以确保在 [Armbian 构建框架](https://github.com/armbian/build) 内的兼容性
* 团队独特的专业知识为维护者提供一般挑战的最佳努力协助
* 为基本硬件功能提供最佳努力的[自动化测试](https://github.com/armbian/os#latest-smoke-tests-results)
* 将从"Armbian 社区基金"向维护者提供最佳努力补偿 [[1]](https://github.com/sponsors/armbian) [[2]](https://liberapay.com/armbian) [[3]](https://forum.armbian.com/crowdfunding/)

### 要求

对于被视为受支持的 SBC：

* 必须对 Armbian 项目有益
* Armbian 团队必须确认并同意所有受支持开发板的状态
* 必须在 [开发板配置文件](https://github.com/armbian/build/tree/main/config/boards) 中的 BOARD_MAINTAINER 内预设一个名为"*维护者*"的具有 GitHub ID 的个人
* 指定的个人必须承诺在 Armbian 论坛上为其 SBC 提供"*最佳努力*"支持
* 维护者必须参与[发布过程](https://docs.armbian.com/Process_Release-Model/#release-coordinating)
* 维护者必须在发布过程中签署确认设备已测试、稳定并准备好发布
* 维护者必须能够物理访问他们支持的 SBC
* 维护者可以使用化名操作，但必须向 Armbian 管理层[透露其身份](https://www.armbian.com/update-data/)
* 维护者应参加每周三晚上 7:00 CET 举行的[开发者会议](https://forum.armbian.com/events/)
* 当整个支持负担由维护者和 Armbian 团队承担时，将被标记为"Pro bono"

???+ Info "附加注意事项"

    * 如果维护者和 Armbian 团队的负担过高，[众筹活动](https://forum.armbian.com/crowdfunding/)的成功将决定支持
    * 支持**不**适用于"开发板系列"或相关 SBC 组。它是按开发板进行的
    * 维护者可以支持多个设备，但必须满足上述每个 SBC 的所有要求
    * 任何个人都可以成为标准支持 SBC 的维护者
    * 错过主要发布将导致立即丧失"Armbian 标准支持"状态并降级为"社区维护"状态，除非 Armbian 团队授予豁免

## 社区维护

社区维护的设备不受积极监督或开发。支持状态对 Armbian 团队来说是未知的。它代表合并的前 CSC（社区支持配置）和 EOS（支持结束）。可以随时从 Armbian 代码库中删除。作为礼貌保留，以防社区成员想要尝试恢复维护。

社区维护的 SBC 完全由社区支持。

### 优势

* Armbian 将通过其[镜像网络](https://github.com/armbian/mirror)发布和分发镜像
* Armbian 将发布和分发每日滚动[镜像](https://github.com/armbian/os/releases/latest)
* 定期包被构建并发布到 Armbian 的 apt 仓库
* 镜像未经测试，Armbian 团队不会对问题做出回应或应用任何修复。

### 要求

* 补丁或组件不会破坏 Armbian 构建框架
* 补丁或组件不会破坏受支持开发板或其他 CSC 的构建
* 拉取请求需要社区审查。Armbian 团队不会审查与社区支持的 SBC 相关的任何代码
* 通常被认为"大多数时候都能工作"
* 通常被认为会从社区和上游获得定期维护

## 暂存

进行中（WIP）状态适用于维护者已承诺支持 SBC，但尚未准备好发布稳定镜像的情况。

### 优势

社区支持的 SBC 的所有优势也适用于暂存。

* Armbian 发布定期/夜间 CLI 镜像
* 为 SBC 维护者提供最佳努力支持，以确保在 [Armbian 构建框架](https://github.com/armbian/build) 内的兼容性
* 团队独特的专业知识为维护者提供一般挑战的最佳努力协助
* 有资格晋升为标准支持

### 要求

* 必须满足标准支持标准
* 必须显示积极开发
* 大多数时候必须成功编译
