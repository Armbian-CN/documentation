# Armbian 任务管理 #

## 概述 ##
TLDR；将任务讨论保留在论坛中。GitHub Issues 仅用于任务元数据。

与代码相关的任务将在 GitHub 中创建 issue，但**所有关于任务的对话都将保留在论坛**中，在包含该任务的 GitHub Issue ID 的主题中。

### 什么是任务？ ###

任务是可执行的，会产生某种有形输出。例如：代码、文档、QA 发现。

任务来源示例包括：功能请求、错误、QA、开发路线图的常规跟进。

并非所有支持问题都是任务，但支持问题可以生成任务。


## 任务创建流程 ##

1. 在 [Armbian GitHub 仓库](https://github.com/igorpecovnik/lib/issues) 的相应里程碑下创建 issue
    - ![step1](images/taskProcess1.png)
1. 复制创建的 issue 的数字 ID
1. 在 [Armbian 论坛](https://forum.armbian.com/forum/15-tasks/) 的 Tasks 子论坛下创建新主题
    - 使用命名约定 `[ISSUE_ID] - Issue Name`
    - ![step2](images/taskProcess3.png)
1. 复制刚创建的任务子论坛主题的 URL
1. 在 GitHub Issue 上创建评论，内容如下： 
        
        请将所有关于此 issue 的讨论保留在下面可用的论坛主题中：

        [URL](URL)

    - ![step4](images/taskProcess4.png)

1. 锁定 GitHub Issue 的评论

## 使用 GitHub Issues 进行任务跟踪 ##

GitHub Issues 通过使用标签和里程碑提供了一种简单的方法来跟踪和过滤任务。Issues 还使将提交和合并请求与任务关联变得容易。实际上，我们只是使用 GitHub issues 来获取报告的元数据。

### 标签 ###

使用标签标识任务的用途。


* `bug` 用于标记解决 Armbian 级别错误的任务
* `not-our-bug` 用于标识上游代码中的错误。它们不是 Armbian 错误，但可能影响 Armbian。
* `enhancement` 用于标识 Armbian 新功能的任务。

### 里程碑 ###

使用里程碑将任务分为已认领和未认领的工作。

* `claimed tasks` 里程碑包含已分配的任务。
* `unclaimed tasks` 里程碑包含需要所有者的任务。


## 论坛任务 ##

### 将主题转换为任务 ###

有时支持讨论可能会变成任务。论坛管理员可以帮助将主题移动到 Tasks 论坛组。需要创建相应的 issue。

## 未来流程改进 ##

此流程所需的增强功能（这应该是一个任务！）

### Issue Hook ###

理想情况下，我们可以在创建 issue 时创建论坛主题。这将节省一些时间。
