<div id="doc" class="markdown-body container-fluid"><h2 id="Development-Code-Review-Procedures-and-Guidelines">开发代码审查程序和指南</h2><p>
    本主题旨在为开发人员提供简要概述，说明您<em>应该</em>做什么、<em>必须</em>做什么，以及<em>可以</em>和<em>不能</em>做什么。作为开发人员，您可以从 Armbian 获得什么，以及我们对您的期望。
</p><p>
</p><h2 id="Requirements"><strong>要求：</strong></h2><p></p><p>
	即使您可能已经是开发人员，为了确保，这里是此过程的期望概述：
</p><table>
<thead>
<tr>
<th></th>
<th style="text-align:center">审查</th>
<th style="text-align:center">批准</th>
<th style="text-align:center">合并</th>
</tr>
</thead>
<tbody>
<tr>
<td>Github ID</td>
<td style="text-align:center"><img class="emoji" alt=":white_check_mark:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/white_check_mark.png"></td>
<td style="text-align:center"><img class="emoji" alt=":x:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/x.png"></td>
<td style="text-align:center"><img class="emoji" alt=":x:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/x.png"></td>
</tr>
<tr>
<td>Armbian Github 组织协作者</td>
<td style="text-align:center"><img class="emoji" alt=":white_check_mark:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/white_check_mark.png"></td>
<td style="text-align:center"><img class="emoji" alt=":white_check_mark:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/white_check_mark.png"></td>
<td style="text-align:center"><img class="emoji" alt=":x:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/x.png"></td>
</tr>
<tr>
<td>Armbian Github 组织成员</td>
<td style="text-align:center"><img class="emoji" alt=":white_check_mark:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/white_check_mark.png"></td>
<td style="text-align:center"><img class="emoji" alt=":white_check_mark:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/white_check_mark.png"></td>
<td style="text-align:center"><img class="emoji" alt=":white_check_mark:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/white_check_mark.png"></td>
</tr>
</tbody>
</table><p>Armbian 组织成员需要拥有：</p><ul>
<li>Armbian 社区论坛账户</li>
<li>Armbian Jira 账户</li>
        <ol>
        <li><a href=https://id.atlassian.com>注册 Atlassian 账户</a></li>
        <li><a href=https://armbian.atlassian.net/login.jsp>请求 Armbian Jira 的读写访问权限</a></li>
        </ol>
<li>为其 GitHub 账户启用 2FA</li>
</ul><p>您<strong>应该</strong>了解开发基础知识，例如如何在您的硬件上运行 Armbian 镜像、进行基本调试、构建内核以及如何使用 Armbian 构建系统。</p><p>
</p><h2 id="Code-Review"><strong>代码审查：</strong></h2><p></p><p>
    <b>拉取请求和代码审查的一些有用指南</b>
</p><p>
	人们常说编程部分是艺术，部分是科学——这是因为很多时候问题没有单一、简单的解决方案。或者如果有，我们可能不知道。还有一个著名的笑话，如果房间里有 n 个开发人员，那么关于如何做事的意见就有 n+1 个。话虽如此，这里有一些指南，应该可以防止在提交或审查代码时产生摩擦。
</p><h2 id="The-most-important-thing"><strong>最重要的事情</strong></h2><b>代码必须能够工作。</b><br><br><p>除非您将 PR（"拉取请求"）作为进行中的工作打开，否则代码应该在设备或模拟器上构建和测试。不要依赖 CI 测试自动化！</p><p>如果您接触了构建文件并更改了构建设置，从头测试整个构建（干净构建）以及所有类型和风格很有用。如果您更新了外部库，请测试相关功能。如果您更改了构建版本，请进行构建并测试版本是否正确。</p><p>让人们审查您的代码是一回事，但您不应该期望他们在没有明确要求的情况下也为您测试代码。</p><p></p><h2 id="Context">上下文</h2><p>许多指南忘记提及的一个重要事情是拉取请求的上下文：有时它是大的重构，有时是新功能，有时是错误修复。其中一些可能比其他更紧急，有时您可能面临尽快发布的压力，因此代码可能不完美，或者不会有任何测试，或者代码可能不可扩展。<b>这没关系。</b></p><h2 id="Everyone">每个人</h2><li>没有完美的代码：足够好通常就足够了。话虽如此，尽量将每分钟的 WTF 数量保持在最低水平。</li><li>接受许多编程决策是意见。讨论权衡，您更喜欢什么，并快速达成解决方案。</li><li>要求澄清。（"我不明白。您能澄清一下吗？"）</li><li>提供澄清，解释您为解决问题所做的决策。
    避免使用可能被视为指代个人特征的术语。（"愚蠢"、"愚蠢"）。假设每个人都是聪明和善意的。</li><li>保持谦逊。（"我不确定 - 让我们查一下。"）</li><li>不要使用夸张（"总是"、"从不"、"无休止"、"没有"）。避免讽刺。</li><li>记住你们都在同一边 - 目标是使代码更好。理解有时您的想法会被否决。即使您最终是对的，也不要报复或说"我告诉过您"。</li><li>如果有太多"我不明白"或"替代解决方案："评论，请同步交谈（例如聊天、屏幕共享、面对面）。拉取请求不应该是长时间讨论的地方，无论是架构性的还是其他方面的。</li><li>在 PR 描述或评论中记录缺少的内容或可以改进的内容。您还可以创建一个 Jira 工单，包含讨论点和可能的问题或要做的事情，并离线讨论。</li><h2 id="As-a-Code-Submitter">作为代码提交者</h2><li>PR 应该只涉及一件事。如果您在一个 PR 中做多件事，很难审查。如果您在过程中修复内容，您可能希望进行原子提交，然后将这些提交挑选到单独的分支中，使 PR 保持干净。</li><li>尽量保持 PR 较小。</li><li>拥有 PR 描述很有用。此外，您还可以链接到 Jira 工单。</li><li>理想情况下，PR 在提交时应该完成。如果 PR 是进行中的工作，请在标题中添加 (WIP) 或 [WIP]。</li><li>您应该有至少涵盖逻辑的测试，理想情况下还涵盖输入/输出参数和方法。（取决于上下文）</li><li>需要时确保添加文档 PR https://github.com/armbian/documentation</li><h2 id="As-a-Reviewer">作为审查者</h2><li>审查代码是正常工作的一部分。您应该尽可能经常检查开放/更新的 PR / Jira 工单。</li><li>询问，不要告诉。（"您认为尝试...怎么样？"而不是"不要做..."）</li><li>提供简化或改进代码的方法。</li><li>代码美化和重构应该是下一个 sprint 的任务，除了明显且易于修复的事情。</li><li>传达您强烈支持的想法和您不支持的想法。解释您认为代码应该更改的原因。（不符合样式指南？个人偏好？）</li><li>如果您强烈不同意，请考虑在回复前给它几分钟；在反应之前先思考。</li><li>提供替代实现，但假设作者已经考虑过它们。（"您认为在这里使用自定义验证器怎么样？"）</li><li>如果讨论变得过于理论化或涉及大的架构问题，请将讨论移到线下。同时，让作者对替代实现做出最终决定。</li><li>不要将代码扣为人质。记住上下文和最重要的事情 - 它能工作吗？</li><h2 id="Merging-a-merge-request"><strong>合并合并请求</strong></h2><h4 id="Before-making-the-decision-to-merge">在决定合并之前：</h4><li>设置里程碑。</li><li>考虑来自 Github CI 机器人、代码质量机器人和其他报告的警告和错误。除非可以为违规行为提出强有力的理由，否则这些应该在合并之前解决。如果 PR 在有任何失败作业的情况下合并，必须发布评论。</li><li>如果 PR 包含质量和非质量相关的更改，PR 应该由相关维护者或高级软件工程师在质量相关更改被多个软件工程师批准后合并。</li><br><p>如果拉取请求基本上已准备好，但只需要琐碎的修复（例如拼写错误），请考虑通过直接进行这些更改而不返回作者来展示对行动的偏好。您可以通过使用建议更改功能将您自己的建议应用到拉取请求来做到这一点。</p><p><b>请注意：</b></p><li>合并仅限于 Armbian Github 组织成员，如果您尚未被邀请，您可以<a href="https://www.armbian.com/contact/" target="_blank" rel="noopener">在此处申请</a>成为一员。</li><li>如果更改不直接，请优先允许作者进行更改。</li><li>在应用建议之前，编辑拉取请求以确保启用了 squash 和 merge</li><br><p><em><strong>作者无权合并自己的拉取请求，需要寻求其他维护者/开发人员的批准才能合并。</strong></em></p><h2 id="Armbians-Assistance"><strong>Armbian 的协助</strong></h2><p></p><p>如果您对成为开发人员有疑问，或想了解更多关于构建框架的深入见解，Armbian 将尝试以<em>尽力而为</em>的方式引导您到适当的文档或信息。如果时间允许，在我们自行决定的情况下，我们将尽力亲自向您解释和教授我们流程的各个方面。如果尽力而为的指导不够，请联系我们寻求<a href="https://www.armbian.com/contact/" target="_blank" rel="noopener">专业协助</a>。</p><p>如果您有任何担忧，请随时通过论坛、IRC 或 Discord 联系我们。<em><strong>Armbian 关心那些关心 Armbian 的人</strong></em>&nbsp; <span><img alt=":)" data-emoticon="true" height="20" src="https://forum.armbian.com/uploads/emoticons/default_smile.png" title=":)" width="20"></span></p><h3 id="References--Sources"><i>参考资料 / 来源：</i></h3><ul>
<li><a href="https://github.com/thoughtbot/guides/tree/master/code-review" target="_blank" rel="noopener">https://github.com/thoughtbot/guides/tree/master/code-review</a></li>
<li><a href="https://github.com/blog/1943-how-to-write-the-perfect-pull-request/" target="_blank" rel="noopener">https://github.com/blog/1943-how-to-write-the-perfect-pull-request</a></li>
<li><a href="https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/" target="_blank" rel="noopener">https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/</a></li>
<li><a href="https://hackernoon.com/tagged/code-review" target="_blank" rel="noopener">https://hackernoon.com/tagged/code-review</a></li>
<li><a href="https://hackernoon.com/the-art-of-pull-requests-6f0f099850f9" target="_blank" rel="noopener">https://hackernoon.com/the-art-of-pull-requests-6f0f099850f9</a></li>
<li><a href="https://gist.github.com/mrsasha/8d511770ad9b282f3a5d0f5c8acdd10e" target="_blank" rel="noopener">https://gist.github.com/mrsasha/8d511770ad9b282f3a5d0f5c8acdd10e</a></li>
<li><a href="https://docs.gitlab.com/ee/development/code_review.html#everyone" target="_blank" rel="noopener">https://docs.gitlab.com/ee/development/code_review.html#everyone</a></li>
</ul></div>
