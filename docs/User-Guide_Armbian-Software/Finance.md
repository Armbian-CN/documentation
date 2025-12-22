---
comments: true
---

# 管理您的财务

## Actual Budget


使用 Actual Budget 管理您的财务


<!--- section image START from tools/include/images/ABU001.png --->
[![Actual Budget](/images/ABU001.png)](#)
<!--- section image STOP from tools/include/images/ABU001.png --->


<!--- header START from tools/include/markdown/ABU001-header.md --->
[Actual Budget](https://actualbudget.org/) 是一个**免费、开源的个人财务应用程序**，围绕**信封预算法**构建。

- **注重隐私**：用户可以自托管其数据或使用加密的云同步。
- **主要功能**：
  - 多账户跟踪
  - 交易导入
  - 可自定义的财务报告
  - 通过 PikaPods 等服务进行可选同步
- **适合**：希望使用**透明**、**自托管**的替代方案来替代专有预算工具的用户。

<!--- header STOP from tools/include/markdown/ABU001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/ABU001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/ABU001-header.md)  
__Status:__ Stable  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://actualbudget.org/docs)  

~~~ custombash
armbian-config --cmd ABU001
~~~


<!--- footer START from tools/include/markdown/ABU001-footer.md --->
!!! danger "警告：需要 HTTPS 证书"

    在最初安装 Actual 服务器后，您可能会在以下步骤中卡住：  
    **"正在初始化与本地数据库的连接..."**

    问题是由于服务器没有 **HTTPS 证书**。  
    为 Actual 服务器激活 HTTPS 证书后，一切应该正常工作。

    即使在设置 HTTPS 后仍然遇到问题，我们强烈建议联系 [Actual Budget Discord 服务器](https://discord.gg/actualbudget) — 那里的开发人员和社区非常友好和乐于助人。


<!--- footer STOP from tools/include/markdown/ABU001-footer.md --->


~~~ bash title="移除 Actual Budget:"
armbian-config --cmd ABU002
~~~


~~~ bash title="清除 Actual Budget 及数据文件夹:"
armbian-config --cmd ABU003
~~~


