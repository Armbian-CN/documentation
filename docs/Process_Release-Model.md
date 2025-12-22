## 滚动发布

Armbian 为所有支持的目标提供自动化的每日滚动发布，包含[少量精选镜像](https://github.com/armbian/os/blob/main/userpatches/targets-release-nightly.yaml)。镜像可在相应的板卡下载页面获取：<https://www.armbian.com/download>。Armbian 还填充自己的软件包仓库，因此更新可作为现有安装的升级提供。

## 点发布

Armbian 运行基于"列车"的点发布。任何准备好上车的都可以上车。任何未准备好的都必须等待下一班列车。这使我们能够拥有可预测的发布周期，便于规划。这也将责任放在开发人员身上，确保他们按时准备好功能。

Armbian 在 **2 月、5 月、8 月、11 月**的月底每季度发布一次。偏移是因为我们都知道 12 月的一半时间什么都不会发生。在发布周期开始时，我们有一个规划会议，**在发布结束前两周，我们冻结新功能的集成**。

## 发布周期

发布持续三个月。每次发布都以规划会议开始。规划后，开发人员和开发团队使用他们想要的任何方法（scrum、kanban、waterfall 等）构建他们的可交付成果，但应频繁提交代码，**直到最后 2 周**。项目不接受在最后"转储"代码。在 master 上**尽早并经常提交**。在发布日期前两周，我们停止功能集成，只允许错误修复。在这两周的某个时候，我们开始发布候选流程。此过程从从 master 拉取一个将成为发布分支的分支开始。这释放了 master 用于下一个发布的开发。在发布候选分支上，我们处理错误修复，并选择"发布候选"，RC，标签。该标签的软件是发布的候选，并提交给真实硬件上的自动和手动测试。如果自动测试通过，我们可以正式将其标记为发布。如果没有，我们进入另一个错误修复周期并创建新的发布候选。我们迭代直到有一个可以成为正式发布的候选。通常，这需要 2-3 个周期和 1-3 周的时间。

每个发布的开发史诗、故事和错误通过 [Jira](https://armbian.atlassian.net/) 跟踪。

## 发布分支、版本控制和标签

Armbian 中的分支遵循此约定：

 - **主分支 (main)**：主要开发将在 `main` 分支上进行。这是最新最好的分支，但始终"稳定"且"可部署"。所有测试始终在此分支上通过。
 - **发布分支（例如 v24.08）**：这是每个发布的分支，具有冻结的外部源。
 
每个 Armbian 发布将具有以下版本格式：

**格式：** `<major>.<minor>.<revision>`

`<major>` 和 `<minor>` 版本在发布周期结束时递增，而 `<revision>` 在修复时递增。

## 发布命名

 
|版本| 代号 | 发布月份 | 工作 |
|:--|:--|:--|:--|
| 19.11 | Vaquita | November| [done](https://armbian.atlassian.net/projects/AR/versions/10000/tab/release-report-all-issues)
| 20.02 | Chiru | February| [done](https://armbian.atlassian.net/projects/AR/versions/10001/tab/release-report-all-issues)
| 20.05 | Kagu | May | [done](https://armbian.atlassian.net/projects/AR/versions/10002/tab/release-report-all-issues)
| 20.08 | Caple | August| [done](https://armbian.atlassian.net/projects/AR/versions/10003/tab/release-report-all-issues)
| 20.11 | Tamandua | November | [done](https://armbian.atlassian.net/projects/AR/versions/10004/tab/release-report-all-issues)
| 21.02 | Urubu | February | [done](https://armbian.atlassian.net/projects/AR/versions/10005/tab/release-report-all-issues)
| 21.05 | Jerboa | May | [done](https://armbian.atlassian.net/projects/AR/versions/10006/tab/release-report-all-issues)
| 21.08 | Caracal | August | [done](https://armbian.atlassian.net/projects/AR/versions/10007/tab/release-report-all-issues)
| 21.11 | Sambar | November | [cancelled](http://meeting.armbian.de/armbian.2021-10-16-14.01.txt)
| 22.02 | Pig | February | [done](https://armbian.atlassian.net/projects/AR/versions/10009/tab/release-report-all-issues)
| 22.05 | Jade | May | [done](https://armbian.atlassian.net/projects/AR/versions/10010/tab/release-report-all-issues)
| 22.08 | Yapok | August | [done](https://armbian.atlassian.net/projects/AR/versions/10011/tab/release-report-all-issues)
| 22.11 | Goral | November | [done](https://armbian.atlassian.net/projects/AR/versions/10012/tab/release-report-all-issues)
| 23.02 | Quoll | February | [done](https://armbian.atlassian.net/projects/AR/versions/10013/tab/release-report-all-issues)
| 23.05 | Suni | May | [done](https://armbian.atlassian.net/projects/AR/versions/10014/tab/release-report-all-issues)
| 23.08 | Colobus | August | [done](https://armbian.atlassian.net/projects/AR/versions/10015/tab/release-report-all-issues)
| 23.11 | Topi | November | [done](https://armbian.atlassian.net/projects/AR/versions/10016/tab/release-report-all-issues)
| 24.02 | Kereru | February | [done](https://armbian.atlassian.net/projects/AR/versions/10017/tab/release-report-all-issues)
| 24.05 | Havier | May |  [done](https://armbian.atlassian.net/projects/AR/versions/10018/tab/release-report-all-issues)
| 24.08 | Yelt | August | [done](https://armbian.atlassian.net/projects/AR/versions/10019/tab/release-report-all-issues)
| 24.11 | Stirk | November | planned
| 25.02 | Iiwi | February | planned
| 25.05 | Caiman | May | planned
| 25.08 | Dunnart | August | planned
| 25.11 | Brach | November | planned
| 26.02 | Goa | February | planned



 by [https://www.codenamegenerator.com](https://www.codenamegenerator.com) from unusual animals

<!---
## Release Planning

A release planning starts with an public IRC meeting where developers and interested users come together in **first Saturday, one month before the release month**. 

Dates for **2020**: 

 * [April 4th](https://freenode.irclog.whitequark.org/armbian/2020-04-04)
 * [July 4th](https://freenode.irclog.whitequark.org/armbian/2020-07-04)
 * [October 3rd](https://freenode.irclog.whitequark.org/armbian/2020-10-03)
 
 Dates for **2021**: 
 
 * January [2nd](https://freenode.irclog.whitequark.org/armbian/2021-01-02)
 * April [3rd](http://meeting.armbian.de/)
 * July [3rd](https://libera.irclog.whitequark.org/armbian/2021-07-10)
 * October [16th]

Dates for **2022**: 

 *  January [29th](http://meeting.armbian.de/armbian.2022-01-29-13.02.html)
 *  April [23th](http://meeting.armbian.de/armbian.2022-04-23-14.00.html)
 *  August [13th](http://meeting.armbian.de/armbian.2022-08-13-14.00.html)
 *  October (canceled)

Dates for **2023**:

 *  January [7th](http://meeting.armbian.de/armbian.2023-01-07-15.04.html)
 *  April [1st](http://meeting.armbian.de/armbian.2023-04-01-14.57.html)
 *  August (canceled)
 *  October 7th - no summary :(

Dates for **2024**:

 *  February [10th](http://meeting.armbian.de/armbian.2024-02-10-15.01.html)
 

### Agenda:

- 00:00 - 00:02 `#startmeeting Tamandua`: Meeting coordinator (MC) calls meeting to order. 
- 00:02 - 00:05 `#topic check-in`: MC gives control to participant to check-in and wait for latecomers. If your handle is not self explanatory, add your forum/github handle and just say hi.
- 00:05 - 00:07 `#topic late topics`: MC [points out to agenda](https://docs.armbian.com/Process_Release-Model/#release-planning) and asks if there is any late topic to add.
- 00:07 - 00:09 `#topic FYI`: Stuff to know beforehand - MC presents meeting relevant news and rules of engagement:
  - note #1: **IRC translator**: If your English is poor, simply write in your native language. Start your sentence with `--` at the beginning.
  - rule #1: When you get a voice, please *be quick and concise* (1-2 min) and make it clear when you stop. ("No more, I'm done")  
  - rule #2: If meeting is going out of desired agenda, MC will use *"STOP STOP STOP"*, wait to get attention and then proceed with the meeting agenda. **Please stop chatting and listen.**
  - rule #3: Please **highlight** important information appropriately by putting a keyword in front of your message: `#info` `#action` `#idea` `#help` check tips below.

- 00:09 - 00:30 **Board maintainers/development**: MC is calling out on by team sections as defined at GitHub
  - *Note:* tasks should be [tracked by Jira](https://armbian.atlassian.net/secure/RapidBoard.jspa?rapidView=2).
    If they are not there, please add them during or right after the meeting
  - *Note:* board maintainers present tasks, bugs or projects they are working on (open discussion for each section if possible, otherwise MC calls people out).
  - `#topic development Allwinner`
  - `#topic development Amlogic`
  - `#topic development Marvell`
  - `#topic development Rockchip`
  - `#topic development others`
- 00:30 - 00:40 **build system**
  - `#topic buildsystem enhancements`: [build script enhancements](https://armbian.atlassian.net/browse/AR-339?filter=10004)
  - `#topic buildsystem desktop`: [desktop and multimedia](https://armbian.atlassian.net/browse/AR-284?filter=10005)
- 00:40 - 00:45 **Infrastructure**
  - `#topic Infrastructure - Servers / CI`
  - `#topic Infrastructure - planned/unplanned changes on forums`
  - `#topic Infrastructure - IRC: new channel and pushes to commits`
- 00:45 - 00:50 `#topic Jira Backlog`: [**Cycle Jira backlog**](https://armbian.atlassian.net/browse/AR):
   - discuss task / bug (one at a time)
   - assign to person / release / tag
   - re-prioritise

- 00:50 - 00:55 `#topic open issues`
  - Check and cycle [open issues](https://github.com/armbian/build/issues) and [pull requests](https://github.com/armbian/build/pulls) on a build engine
- 00:55 - 00:56 `#topic board support status updates`
  - Discuss (last 10-15) board status update on download pages and build engine (wip, supported, eol) https://www.armbian.com/download/
- 00:56 - 00:57 `#topic release officer and meeting organizer and goverance`
  - Choose upcoming release officer and next meeting organizer (1 or 2 roles). We need someone that is not well acquiented with the process to see if our documentation is good enough. He will get full support / backup, so no need to worry about anything.
  - Check if [https://docs.armbian.com/Community_Governance/](https://docs.armbian.com/Community_Governance/) is up to date
- 00:57 - 1:00 `#topic questions about Jira usage`
  - Answer questions relating to [**how to use Jira**](https://docs.armbian.com/Process_Managing_Workflow/) (if any)
- 01:00 - `#topic misc / open discussion`

### Tips:

- channel is recorded so a summary and adjustments to Jira can made afterwards, ideally along with the meeting
- A *meetbot* will create a meeting summary at the end of the meeting. This however **heavily relys on user input**. So if you have important information to share please put a appropriate keyword in front of your message:
```
#info - Add an info item to the minutes. People should liberally use this for important things they say, so that they can be logged in the minutes.
#action - Document an action item in the minutes. Include any nicknames in the line, and the item will be assigned to them. (nicknames are case-sensitive)
#idea - Add an idea to the minutes.
#help - Add a "Call for Help" to the minutes. Use this command when you need to recruit someone to do a task.
```

Meeting location is IRC channel [#armbian](https://web.libera.chat/) on [Libera](https://libera.chat/). Meeting start times are announced in [Forum Events](https://forum.armbian.com/events/).
-->

## 发布协调

### 摘要
发布从在冻结时间从 `main` 切出的 RC 分支开始。一旦切出 RC 分支，`main` 可以解冻，开发可以继续。RC 分支是接受错误修复的滚动发布。错误修复应该被 cherry-pick 回 `main` 分支。一旦 RC 稳定，最终发布作为以其版本命名的分支。发布*永远不会*合并到 `main`。一旦发布完成，它只应该为严重错误和安全漏洞更新。发布只维护到下一个发布。


### 1. 论坛沟通

- 在 [Armbian 项目管理论坛](https://forum.armbian.com/forum/39-armbian-project-administration/) 中创建新主题
  - 例如主题名称：`Armbian 24.02 (Kereru) Release Thread`
- 用发布、发布版本和代号标记帖子
- 使用以下模板开始发布主题的正文：

```
Release Candidate Code Freeze Date: YYYY-MM-DD
Release Date: YYYY-MM-DD
Release Candidate Branch Link: URL
Release Changelog: URL
Release Coordinator: @yourname
Testing Tracking Sheet: https://example.com/link  (google sheets)

The goal of this thread is to discuss testing, bugfixes, and the overall quality of the release.  Once the release is complete, this thread should be locked and unpinned. 
```
- 代码冻结前 -- 在主题中记录为发布标记的不完整 Jira 问题 [示例](https://forum.armbian.com/topic/12763-armbian-2002-chiru-release-thread/?tab=comments#comment-93245)
- 测试镜像生成后，在社区中寻求测试协助...论坛、Twitter 等。[分享此工具](https://github.com/armbian/autotests)

### 2. 发布候选分支管理

- 对于代码冻结 -- 创建 RC 分支为 `version-rc` 例如：`v20.02.0-rc`
- 如果可能，为 github 中未在 Jira 中跟踪的重大更改创建 Jira 票证
- 开始测试过程。参见 [Release Testing](#release-testing)
- 不要直接修改分支。只接受 PR
- 只接受错误修复的 PR。不接受功能
- 将 `main` 分支版本更新为下一个发布版本，带 `-trunk` 例如。如果 RC 是 v20.02.0-rc，`main` 变为 v20.05.0-trunk
- CI 测试应在 PR 上通过
- 测试镜像应通过 Igor 的脚本自动构建
- 重复构建、测试和错误修复过程，直到发布稳定
- 将错误修复 cherry-pick 回 master
- 从 RC 创建最终发布分支

### 3. 发布

- 在 Github 中从最终发布分支创建发布
启用此分支的[源冻结](https://github.com/armbian/build/pull/6318)
```
./compile.sh targets
cp output/info/git_sources.json config/sources/
```
然后将此代码提交到构建框架。
- 将 Jira 发布生成的发布说明复制到 Github 表单
- 将其他适当信息添加到发布 Github 发布说明中
- 将 Armbian 构建系统指向新发布
- 更新 Armbian 文档以反映当前发布
- 庆祝
