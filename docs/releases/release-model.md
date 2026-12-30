---
seo_title: "Armbian 发布模式与时间安排"
description: "了解 Armbian 的每日和每周滚动构建、季度版本发布（2 月、5 月、8 月、11 月）、发布分支和源码冻结流程，以及版本编号规则。"
---

# 发布模式 { #release-model }

## 滚动发布 { #rolling-releases }

Armbian **每天**自动为[选定的镜像](https://github.armbian.com/release-targets/targets-release-nightly.yaml)提供滚动发布，覆盖白金级开发板和部分手动选定的目标。此外，所有[社区维护的开发板](https://github.armbian.com/release-targets/targets-release-community-maintained.yaml)都有**每周**生成的**社区构建**。

可从各开发板的下载页面获取镜像，入口为 <https://www.armbian.com/download>。Armbian 也会更新自己的软件包仓库，已安装的系统可从仓库升级。

## 定期版本发布 { #point-releases }

Armbian 采用「发布列车」模式。准备就绪的改动随本次版本发布，其余改动延至下一次。这使发布周期可以预期和规划，开发者负责按时准备好自己的功能。

Armbian 每季度发布一次，时间为 **2 月、5 月、8 月和 11 月**底。这样安排是因为 12 月有半个月的开发活动较少。

## 发布周期 { #release-cycle }

开发持续在 `main` 上进行，始终保持分支稳定、可部署。项目要求开发者**尽早且经常提交**，以免临近发布时集中提交大量代码。

**发布当月**主要用于**稳定软件栈**。新功能的集成逐渐收尾，工作重点转向修复缺陷，以及在受支持开发板的实际硬件上测试。软件栈稳定后，将源码冻结到**发布分支**，随后构建并发布镜像。

规划与协调根据工作进展**按需**进行。可以在 [GitHub](https://github.com/armbian/build/issues) 上通过议题、拉取请求、发布里程碑进行沟通，也可以在[论坛](https://forum.armbian.com/)或 [Discord](https://discord.com/invite/armbian) 社区会议上讨论。

## 发布分支、版本编号与标签 { #release-branching-versioning-and-tags }

分支遵循以下约定。

- **主分支（`main`）**。用于主要开发工作，始终保持稳定、可部署，所有测试都应通过。
- **发布分支（例如 `v26.8`）**。每个发布版本对应一个分支，外部源码均固定在指定版本。

每次发布的版本格式如下。

**`<major>.<minor>.<revision>`**

`<major>.<minor>` 表示发布的**年份和月份**，例如 `26.8` 表示 2026 年 8 月。`<revision>` 在发布修复时递增。各版本以此编号标识，沿用至 `26.2` 的动物代号已停用。完整的发布历史见[发布说明](/releases/)。

## 执行发布 { #cutting-a-release }

软件栈稳定后，从 `main` 开始执行发布流程。

1. 创建**发布分支**，冻结该分支引用的外部源码。

    ```bash
    ./compile.sh targets
    cp output/info/git_sources.json config/sources/
    ```

    然后将已固定版本的源码引用提交到构建框架。
2. 从发布分支打标签并创建 **GitHub Release**。发布说明根据已合并的拉取请求生成，参见[发布说明](/releases/)，如有其他重点可一并补充。
3. 构建并发布镜像，将 Armbian 构建系统指向新版本，并更新文档。

发布分支永远不会合并回 `main`。每次发布后，该分支只维护严重缺陷和安全漏洞，直至下一版本发布。
