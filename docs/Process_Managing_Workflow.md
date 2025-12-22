# Jira

Jira 是输入和优先安排开发工作的地方。https://armbian.atlassian.net/

## 问题类型

创建问题时，尝试分配最合适的问题类型。问题类型*可以*稍后更改，所以不要太担心。如果可能，分配给"修复版本"即发布版本。

* **Epic** - 作为大型需求的占位符很有用。共同目标、总体目标，包含多个故事。
* **Story** - 可以在一两周内实现的最小功能单元。非技术语言。
* **Task** - 由将要完成工作的人员明确定义的工作。具体、技术语言。


![Theme vs Epic vs User Story vs Task](images/product-backlog-structure.png)

## 特殊问题类型

* **Bug** - 系统的故障、错误、缺陷或默认值，导致不正确的结果。

## 工作队列

跟踪工作队列的最简单方法是[即将发布的看板板](https://armbian.atlassian.net/secure/RapidBoard.jspa?rapidView=2&projectKey=AR&atlOrigin=eyJpIjoiM2JlNTliN2ZkNTJiNDYzNGI4YzEzOGE4YjhmOWU3MDQiLCJwIjoiaiJ9)。此看板仅列出为即将发布的版本选择的工作。

![kanban screenshot](images/kanban.png)

使用顶部的过滤器按钮快速查看未分配的工作、分配给您的工作、错误和最近更新的工作。

工作列在 3 列中，并按优先级排序。

列：
* **Todo**
    * 优先完成的工作
    * 从此列中选择任何任务
* **In Progress**
    * 进行中的工作
* **Done**
    * 显示**最近**完成的工作。有时间限制以保持看板清洁

## 管理工作

为即将发布的版本分配的所有问题都分配了"修复版本"以指示发布编号。

### 待办事项

使用看板板，即将发布的待办事项有两种状态。

* **Todo** - 这些任务在看板板的 **Todo** 列中可见。为了保持简单，Todo 中不应有超过 5-10 个问题
* **Backlog** -- 为发布选择的其他任务，但不在看板板上可见。这样做的目的是保持 **Todo** 列清洁且易于使用。随着 **Todo** 列清空，通过将待办事项中的下一个任务移动到 todo 来优先处理它们。

为即将发布的版本分配的所有问题都分配了"修复版本"以指示发布编号。

## 移动访问

您可以下载 [Android](https://play.google.com/store/apps/details?id=com.atlassian.jira.server) 或 [iOS](https://apps.apple.com/us/app/id1405353949) 的应用程序。
![Jira mobile](images/jira-dark-revised.png)
