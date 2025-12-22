<h2>板卡维护者程序和指南</h2>
<p>
	本主题旨在为新板卡维护者提供简要概述，说明您应该做什么、必须做什么以及可以做什么。作为维护者，您可以从 Armbian 获得什么，以及我们对您的期望。
</p>

<p>
<h2><strong>要求：</strong></h2>
</p>

<p>
	即使您已经成为维护者，也请确保一切已设置妥当。
</p>


<ul>
	<li>
		您<strong>必须</strong>拥有您申请维护的硬件设备
	</li>
	<li>
		您<strong>必须</strong>拥有一个 Github ID，该 ID 应列在<a href="https://docs.armbian.com/Release_Board-Maintainers/" rel="external nofollow">文档</a>中
	</li>
	<li>
		您<strong>必须</strong>拥有一个论坛账户（显然您已经有了），该账户应列在<a href="https://docs.armbian.com/Release_Board-Maintainers/" rel="external nofollow">文档</a>中。如果没有，请告知我。
	</li>
    <li>您<strong>必须</strong>拥有一个 Jira 账户，并跟踪为您的板卡提交的问题</li>
        <li> 您<strong>必须</strong>确保 Armbian 管理团队已获知上述所有 ID，以便我们的文档记录</li>
    <li>
		您<strong>应该</strong>了解 Armbian 基础知识，例如如何在您的硬件上运行 Armbian 镜像并进行基本调试，最好通过串口控制台
	</li>
	<li>
		开发、编写代码等方面的知识是可选的（但当然欢迎 ;-)）
	</li>
</ul>

<i><b>如果您是新维护者，请确保您已使用我们的维护者注册表提交了您的 ID 和信息：<a href="https://www.armbian.com/maintainer-registry/">这里</a></b></i>

<p>
<h2><strong>维护工作：</strong></h2>
</p>

<p>
    <b>所有要求都已满足，您现在是一名维护者了。接下来该做什么？</b>
</p>

<p>
	维护者不一定需要具备开发经验。他们充当最终用户和开发团队之间的桥梁，以<em>尽力而为</em>的方式为开发团队服务。鼓励他们回答基本/简单的用户问题（如果可能，也是<em>尽力而为</em>），而不必打扰开发团队。他们可以记录错误，但不允许升级错误。团队负责人可以这样做。
</p>

<p>
	请注意，由于 Armbian 必须仔细规划如何使用其非常有限的资源，因此哪些问题会得到关注仍由开发团队决定。
</p>

<ul>
	<li>
		您<strong>必须</strong>参与发布流程：<br>
		理想情况下，您应参加通常在发布日期前一个月（2 月底、5 月、8 月、11 月）举行的发布会议，每年四次。届时，您有机会指出您板卡的关键问题。典型的议程如下：<a href="https://docs.armbian.com/Process_Release-Model/#agenda" ipsnoembed="true" rel="external nofollow"> https://docs.armbian.com/Process_Release-Model/#agenda</a><br>
		<br>
		但是，虽然参加会议是可选的，但您<strong>必须</strong>在发布流程中签署确认设备已测试、稳定并准备好发布。
		这基本上意味着您需要获取我们提供的<abbr title="Release candidate">RC</abbr>（候选发布）镜像，并尽可能测试其硬件功能：
        <ul>
            <li>板卡能否启动到 CLI 和桌面环境？</li>
            <li>桌面是否可用？</li>
            <li>USB 是否工作？（完全或部分）</li>
            <li>其他常见用例</li>
        </ul><br>
        如果某些功能不工作，这也是正常的。重要的是要记录下来，并通知我们这些问题。
        
在每次发布期间，您需要填写以下表单：<a href="https://www.armbian.com/rc-testing/" ipsnoembed="true" rel="external nofollow">发布测试表单</a>
    </li>
</ul>
<ul>
 <li>
		您<strong>应该</strong>关注 Github 上的<a href="https://github.com/armbian/build/commits/master" rel="external nofollow">提交历史</a>。这样您可以了解开发方面和幕后工作的一般情况，也可能注意到影响您正在处理的硬件/板卡的更改。
	</li>
	<li>
		虽然不是必需的，但您<strong>应该</strong>设置一个<a href="https://docs.armbian.com/Developer-Guide_Build-Preparation/" rel="external nofollow">构建环境</a>，以便您可以使用最新的镜像构建镜像并立即测试。您的反馈，无论是正面的还是负面的，都非常欢迎。您可以自由地在每次提交和拉取请求中添加评论。
        <br>
        <br>
		理想情况下，您应该准备多张 microSD 卡，以便测试当前版本和夜间版本的常规更新，而不必每次切换分支时都重新刷写同一张卡。<br><br>
		或者，您可以在可用时从构建流水线获取自动构建的镜像：<a href="https://github.com/armbian/build/releases" rel="external nofollow">https://github.com/armbian/build/releases</a><br><br>
		请注意，构建过程需要相当长的时间，因此使用您自己的构建环境可能会更快。
	</li>
</ul>   
</ul>


<ul>
	<li>
		您<strong>必须</strong>在论坛中提供<em>"尽力而为"</em>的支持：<br>
		不要让这个措辞吓到您。这不是一项复杂的任务。关于论坛，这可能包括：
		<ul>
			<li>
				回答明显的问题（例如通过指向我们的文档，最好直接指向解决方案页面），
			</li>
			<li>
				让提问者知道需要更多信息以进行进一步调试（例如请求 "armbianmonitor -u" 输出），或
			</li>
			<li>
				对于升级问题，询问他们是否可以使用来自以下地址的全新未修改镜像重现该问题：<a href="https://www.armbian.com/download/" ipsnoembed="true" rel="external nofollow">https://www.armbian.com/download/</a>
			</li>
            <li> 如果您在处理问题时需要额外指导，请在论坛或 Discord 上联系<em>Werner</em>。</li>
		</ul>
	</li>
</ul>
<ul>
	<li>
		您<strong>必须</strong>在 Jira 中提供<em>"尽力而为"</em>的支持：<br>
		<ul>
			<li>
				审查 Armbian 贡献者为您的板卡提交的问题
			</li>
			<li>
				对于升级问题，询问他们是否可以使用来自以下地址的全新未修改镜像重现该问题：<a href="https://www.armbian.com/download/" ipsnoembed="true" rel="external nofollow">https://www.armbian.com/download/</a>
			</li>
            <li> 如果您有疑问、担忧或不确定某些事情，可以在问题中标记<em>@Tenkawa</em>或<em>@TheLinuxBug</em>进行审查</li>
            		</ul>
	</li>
</ul>

<p>
<h2><strong>Jira 和论坛期望：</strong></h2>
</p>

<strong>低优先级</strong>问题通常由社区关注和修复。如果问题存在超过一个发布周期，您可以为其创建 Jira 工单。但是，预期该问题将是低优先级的，可能在一段时间内不会被处理。以下问题（但不限于）应被视为低优先级：
<ul>
    <li>Wifi（包括缺失模块、AP 模式等）<br></li>
    <li>蓝牙<br></li>
    <li>GPIO<br></li>
    <li>i2c</li>
    <li>硬件加速器，包括加密或 VPU（视频加速）</li>
    <li>DTB 覆盖层（i2c 设备、LCD 显示器等所需）</li>
</ul>



对于<strong>高优先级</strong>项目，您可以创建 Jira 工单，以便开发人员能够处理时进行处理。如果您要创建 Jira 工单，请确保首先收集尽可能多的问题信息。如果需要更多信息来处理问题，您应该回复用户要求提供这些额外信息，并确保将其包含在工单中。以下问题应被视为较高优先级：
<ul>
    <li>镜像无法启动<br></li>
    <li>镜像损坏<br></li>
    <li>镜像中的软件包损坏<br></li>
    <li>SD 卡或 eMMc 支持未按预期工作<br></li>
</ul>


<strong> 如果您在论坛上遇到问题，应该怎么做？</strong>
<ul>
    <li> 如果问题影响很多人，您可以为该问题创建 Jira 工单，以确保它被报告并被开发人员看到。</li>
    <li> 如果您报告了一个问题并认为它很重要，8 周后您可以在工单回复中标记 (@Tenkawa) 并要求他审查。</li>
    <li> 如果问题很重要，它将被转交给管理层。如果被认为不重要，您将收到回复，说明我们没有修复时间表，如果可能，将由志愿者处理。</li>
</ul>

<strong>如果有长期存在的 Jira 工单，您应该怎么做？</strong>
<ul>
     <li>如果您看到一个问题并认为它很重要，8 周后您可以在工单回复中标记 (@Tenkawa) 并要求他审查。</li>
    <li> 如果问题很重要，它将被转交给管理层；如果被认为不重要，您将收到回复，说明我们没有修复时间表，如果可能，将由志愿者处理。</li>
</ul>
<p>
<h2><strong>失去支持状态：</strong></h2>
</p>
<p>
	如板卡支持规则中所述，如果上述维护部分的"<strong>必须</strong>"要求未得到满足，板卡的支持状态将被撤销，<strong>至少</strong>包括当前<strong>和</strong>即将到来的发布周期。
</p>

<p>
    <b><i>举例：</i></b> 8 月 30 日是 22.08 版本的发布日期，签署截止日期是 21 日。如果维护者错过了<abbr title="Release candidate"><abbr title="Release candidate">RC</abbr></abbr>（候选发布）签署窗口，该板卡将被降级为<abbr title="Community supported Chip - no official support"><abbr title="Community supported Chip - no official support">CSC</abbr></abbr>（社区支持芯片 - 无官方支持），适用于 22.08 和 22.11 两个版本。
</p>

<p>
	开发团队可以根据其判断授予例外。
</p>

<p>
<h2><strong>Armbian 的协助：</strong></h2>
</p>

如果您对维护工作有疑问，或想了解更多关于构建框架的深入见解，Armbian 将以<em>尽力而为</em>的方式为您提供所有信息。如果时间允许，我们可以亲自向您解释和教授项目的各个方面。否则，如果您想了解更多关于构建框架的信息，请深入其中，尝试使用它并<a href="https://docs.armbian.com/Developer-Guide_Build-Preparation/" rel="external nofollow">阅读文档</a>。另外，如果您有其他担忧，请随时通过论坛、IRC 或 Discord 联系我们。Armbian 关心那些关心 Armbian 的人&nbsp; <span><img alt=":)" data-emoticon="true" height="20" loading="lazy" src="https://forum.armbian.com/uploads/emoticons/default_smile.png" srcset="https://forum.armbian.com/uploads/emoticons/smile@2x.png 2x" title=":)" width="20"></span>
