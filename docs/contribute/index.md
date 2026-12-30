---
seo_title: "参与 Armbian 贡献：分叉仓库与提交拉取请求"
description: "在 GitHub 上为 Armbian 做贡献。分叉 build、configng 或 documentation 仓库，向这个 ARM Linux 项目提交议题和拉取请求。"
---

# 参与贡献 { #get-involved }

## 贡献方式 { #ways-to-contribute }

- **修复或改进代码与文档**。参见下方的[提交更改](#submitting-changes)。
- [**向 armbian-config 添加软件**](armbian-config.md)。编写安装模块及其菜单项。
- [**添加开发板或开发板系列**](../build-framework/adding-a-board.md)。在构建框架中加入相应的支持。
- [**成为开发板维护者**](board-maintainer.md)。维护开发板支持、测试候选版本，并帮助使用者。[开发板支持规则](board-support-rules.md)定义了各支持级别的要求。
- [**运行镜像站**](run-a-mirror.md)。为下载网络托管镜像和软件包。

## 提交更改 { #submitting-changes }

1. [分叉](https://docs.github.com/en/free-pro-team@latest/github/getting-started-with-github/fork-a-repo)项目仓库。
1. 向仓库添加一个或多个清晰、说明充分的提交。
1. 在 GitHub 网页界面创建[拉取请求](https://docs.github.com/en/free-pro-team@latest/github/collaborating-with-issues-and-pull-requests/creating-a-pull-request)。

如果要提议新功能，先[创建议题](https://docs.github.com/en/issues/tracking-your-work-with-issues/about-issues)讨论，再开始编写代码。也可以[向他人的拉取请求添加代码](https://tighten.co/blog/adding-commits-to-a-pull-request/)。[Git 使用技巧](https://github.com/git-tips/tips)汇集了常用操作。

遇到困难时，可参阅使用[网页](https://www.exchangecore.com/blog/contributing-concrete5-github)或[命令行](https://www.digitalocean.com/community/tutorials/how-to-create-a-pull-request-on-github)参与贡献的分步指南。

## 源码 { #source-code }

- Armbian 构建框架 <https://github.com/armbian/build>
- Armbian 配置工具 <https://github.com/armbian/configng>
- Armbian 文档 <https://github.com/armbian/documentation>

其他项目仓库见 [GitHub](../community/github.md) 页面。

## 角色与相应权限 { #roles-and-what-they-unlock }

有 GitHub 账号即可参与贡献。部分项目资源需要特定角色。

| 角色 | 可使用的资源或功能 |
| :--- | :-------------- |
| [组织成员](#organization-member) | [成员存储空间](storage.md)，可通过公共 SFTP 空间共享镜像和软件包 |
| [开发板维护者](#board-maintainer) | [数据中心访问权限](datacenter.md)，可远程访问硬件实验室的实体开发板 |
| [发布管理员](#release-manager) | 可运行[发布工作流](automation.md)，准备待发布的镜像 |

### 组织成员 { #organization-member }

每位贡献者都会自动收到加入 GitHub 上 [Armbian 组织](https://github.com/armbian)的邀请。完成一次贡献（例如拉取请求获合并）后，接受随后发出的邀请。

### 开发板维护者 { #board-maintainer }

开发板维护者属于 GitHub 上的 [board-maintainers](https://github.com/orgs/armbian/teams/board-maintainers) 团队。有关申请方式、要求和职责，请参阅[成为开发板维护者](board-maintainer.md)。

### 发布管理员 { #release-manager }

此角色拥有准备待发布镜像的额外权限。

发布管理员名单
<https://github.com/orgs/armbian/teams/release-manager>
