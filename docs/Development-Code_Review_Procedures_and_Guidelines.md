---
seo_title: "Armbian 代码审查流程与指南"
description: "了解 Armbian 对贡献者的要求，以及谁可以审查、批准和合并拉取请求。"
---

<div id="doc" class="markdown-body container-fluid"><h2 id="Development-Code-Review-Procedures-and-Guidelines">开发代码审查流程与指南</h2><p>
    本文简要说明开发者 <em>应当</em> 做什么、 <em>必须</em> 做什么，以及 <em>可以</em> 和 <em>不可以</em> 做什么，也说明 Armbian 能为开发者提供什么，以及项目对开发者有哪些期望。
</p><p>
</p><h2 id="Requirements"><strong>基本要求</strong></h2><p></p><p>
	无论你是否已经是开发者，都可以对照以下要求核查。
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
<td>GitHub ID</td>
<td style="text-align:center"><img class="emoji" alt=":white_check_mark:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/white_check_mark.png"></td>
<td style="text-align:center"><img class="emoji" alt=":x:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/x.png"></td>
<td style="text-align:center"><img class="emoji" alt=":x:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/x.png"></td>
</tr>
<tr>
<td>Armbian GitHub 组织协作者</td>
<td style="text-align:center"><img class="emoji" alt=":white_check_mark:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/white_check_mark.png"></td>
<td style="text-align:center"><img class="emoji" alt=":white_check_mark:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/white_check_mark.png"></td>
<td style="text-align:center"><img class="emoji" alt=":x:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/x.png"></td>
</tr>
<tr>
<td>Armbian GitHub 组织成员</td>
<td style="text-align:center"><img class="emoji" alt=":white_check_mark:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/white_check_mark.png"></td>
<td style="text-align:center"><img class="emoji" alt=":white_check_mark:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/white_check_mark.png"></td>
<td style="text-align:center"><img class="emoji" alt=":white_check_mark:" src="https://docs.lane-fu.com/build/emojify.js/dist/images/basic/white_check_mark.png"></td>
</tr>
</tbody>
</table><p>Armbian 组织成员需要满足以下要求。</p><ul>
<li>拥有 Armbian 社区论坛账号</li>
<li>拥有 Armbian Jira 账号</li>
        <ol>
        <li><a href=https://id.atlassian.com>注册 Atlassian 账号</a></li>
        <li><a href=https://armbian.atlassian.net/login.jsp>申请 Armbian Jira 读写权限</a></li>
        </ol>
<li>为 GitHub 账号启用双因素认证（2FA）</li>
</ul><p>你 <strong>应当 </strong>掌握开发基础，例如如何在硬件上运行 Armbian 镜像、进行基本调试、构建内核，以及使用 Armbian 构建系统。</p><p>
</p><h2 id="Code-Review"><strong>代码审查</strong></h2><p></p><p>
    <b>拉取请求与代码审查指南</b>
</p><p>
	编程兼具艺术和科学的特点。很多问题没有唯一、简单的解决方案，即使有，我们也未必知道。有人开玩笑说，屋里有 n 个开发者，就会有 n+1 种做法。以下指南旨在减少提交或审查代码时产生的分歧。
</p><h2 id="The-most-important-thing"><strong>最重要的要求</strong></h2><b>代码必须能正常运行。</b><br><br><p>除非你创建的是进行中的拉取请求（PR），否则应构建代码，并在设备或模拟器上测试。请亲自验证，切勿只依靠 CI 自动测试。</p><p>如果修改了构建文件和配置，最好从头进行一次干净构建，覆盖各种构建类型和变体。如果更新了外部库，请测试相关功能。如果变更了构建版本，请构建并验证版本是否正确。</p><p>可以请他人审查代码。也需要他们测试时，请明确提出。</p><p></p><h2 id="Context">背景</h2><p>很多指南容易忽略拉取请求的背景。改动可能是大规模重构、新功能或缺陷修复，紧急程度也可能不同。有时必须尽快发布，代码可能还不完善、缺少测试或暂时难以扩展。 <b>这些情况可以接受。</b></p><h2 id="Everyone">适用于所有人</h2><li>代码很难做到完美，通常达到实际需求就足够了。尽量减少让读者难以理解的地方。</li><li>许多编程决定涉及个人判断。讨论取舍及各自的偏好，尽快达成一致。</li><li>有疑问就请对方澄清，例如「我没理解，你能解释一下吗？」</li><li>主动澄清，说明为何做出这些决定。避免使用可能被理解为评价个人的词语，例如「笨」或「愚蠢」。默认对方有能力且出于善意。</li><li>保持谦逊，例如「我不确定，我们查一下。」</li><li>避免夸张用语，例如「总是」「从不」「没完没了」或「什么都没有」。避免讽刺。</li><li>记住双方的共同目标是改进代码。自己的想法有时会被否决，即使最后证明原判断正确，也不要报复或说「我早就告诉过你」。</li><li>如果出现太多「我没理解」或「另一个方案是」之类的评论，可以改用即时聊天、屏幕共享或当面交流。架构等话题的长篇讨论应安排在拉取请求之外。 </li><li>在拉取请求说明或评论中记录遗漏和可改进之处。也可创建 Jira 工单，记录讨论要点、可能的问题和待办事项，再另行讨论。</li><h2 id="As-a-Code-Submitter">代码提交者</h2><li>每个拉取请求应聚焦一件事。一个请求包含多项变更会增加审查难度。如果顺手修复了其他问题，可以拆成独立提交，并将相关提交挑选到单独的分支，使当前请求保持清晰。</li><li>尽量缩小拉取请求的范围。 </li><li>建议填写拉取请求说明，也可以附上 Jira 工单链接。 </li><li>最好在提交前完成改动。如果仍在开发中，请在标题中加上 (WIP) 或 [WIP]。</li><li>应编写至少覆盖逻辑的测试。条件允许时，也要覆盖输入输出参数和方法，具体取决于实际情况。</li><li>如需修改文档，记得向 https://github.com/armbian/documentation 提交对应的拉取请求。</li><h2 id="As-a-Reviewer">审查者</h2><li>代码审查属于日常工作。请经常查看待处理或刚更新的拉取请求及 Jira 工单。</li><li>通过问题提出建议，例如「你觉得试试这个办法怎么样？」</li><li>提出简化或改进代码的办法。</li><li>代码美化和重构通常可安排到下一次迭代，明显且容易修改的问题可以直接处理。</li><li>说明哪些建议对你很重要，哪些只是一般偏好。解释更改原因，例如是否违反风格指南，或只是个人偏好。</li><li>如果强烈反对，先花几分钟想清楚再回复。</li><li>可以提出替代实现，同时假定作者已经考虑过它。例如「你觉得这里用自定义验证器怎么样？」</li><li>如果讨论过于理论化，或涉及重大架构问题，请另行讨论。在此期间，由作者决定是否采用替代实现。</li><li>避免让改动久拖不决。结合背景，并回到最重要的问题：代码能正常运行吗？</li><h2 id="Merging-a-merge-request"><strong>合并请求</strong></h2><h4 id="Before-making-the-decision-to-merge">决定合并前</h4><li>设置里程碑。</li><li>检查 GitHub CI 机器人、代码质量机器人及其他报告中的警告和错误。通常应在合并前解决，除非有充分理由接受例外。如果仍有失败任务而决定合并，必须发表评论说明。</li><li>如果拉取请求同时包含代码质量相关和其他改动，应由多名软件工程师批准质量相关改动，再由相关维护者或资深软件工程师合并。</li><br><p>如果请求基本就绪，只需修正拼写等小问题，可以直接处理，省去让作者返工。可通过 GitHub 的建议更改功能将修改应用到拉取请求。</p><p><b>注意事项</b></p><li>只有 Armbian GitHub 组织成员能合并。如果你尚未收到邀请，可  <a href="https://www.armbian.com/contact/" target="_blank" rel="noopener">在此申请</a> 加入组织。</li><li>较复杂的改动最好交由作者修改。</li><li>应用建议前，编辑拉取请求并确保已启用压缩提交后合并。</li><br><p><em><strong>作者不能合并自己的拉取请求，必须请另一位维护者或开发者批准后合并。</strong></em></p><h2 id="Armbians-Assistance"><strong>Armbian 提供的帮助</strong></h2><p></p><p>如果对开发工作有疑问，或希望进一步了解构建框架，Armbian 将 <em>尽力</em> 引导你找到合适的文档和信息。时间允许时，项目也会酌情讲解不同的工作流程。如果这些指导仍不足以解决问题，可联系我们获取 <a href="https://www.armbian.com/contact/" target="_blank" rel="noopener">专业协助</a>。</p><p>如有疑虑，欢迎通过论坛、IRC 或 Discord 联系我们。 <em><strong>Armbian 珍视关心项目的每一位参与者。</strong></em>&nbsp; <span><img alt=":)" data-emoticon="true" height="20" src="https://forum.armbian.com/uploads/emoticons/default_smile.png" title=":)" width="20"></span></p><h3 id="References--Sources"><i>参考资料</i></h3><ul>
<li><a href="https://github.com/thoughtbot/guides/tree/master/code-review" target="_blank" rel="noopener">https://github.com/thoughtbot/guides/tree/master/code-review</a></li>
<li><a href="https://github.com/blog/1943-how-to-write-the-perfect-pull-request/" target="_blank" rel="noopener">https://github.com/blog/1943-how-to-write-the-perfect-pull-request</a></li>
<li><a href="https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/" target="_blank" rel="noopener">https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/</a></li>
<li><a href="https://hackernoon.com/tagged/code-review" target="_blank" rel="noopener">https://hackernoon.com/tagged/code-review</a></li>
<li><a href="https://hackernoon.com/the-art-of-pull-requests-6f0f099850f9" target="_blank" rel="noopener">https://hackernoon.com/the-art-of-pull-requests-6f0f099850f9</a></li>
<li><a href="https://gist.github.com/mrsasha/8d511770ad9b282f3a5d0f5c8acdd10e" target="_blank" rel="noopener">https://gist.github.com/mrsasha/8d511770ad9b282f3a5d0f5c8acdd10e</a></li>
<li><a href="https://docs.gitlab.com/ee/development/code_review.html#everyone" target="_blank" rel="noopener">https://docs.gitlab.com/ee/development/code_review.html#everyone</a></li>
</ul></div>
