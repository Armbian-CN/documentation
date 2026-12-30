---
title: "GH runners"
seo_title: "在 Armbian 上安装 GH runners"
description: "在 Armbian 上安装和运行 GH runners。批量安装、移除和检查 GitHub 自托管运行器。适用于 ARM64 和 x86 单板计算机。"
image: /images/GHR001.png
category: "Armbian"
comments: true
---
# GH runners


<!--- section image START from tools/include/images/GHR001.png --->
![GH runners](/images/GHR001.png){ .app-logo }
<!--- section image STOP from tools/include/images/GHR001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span> · :material-book-open-variant:{ title="文档" } [文档](https://forum.armbian.com/)


<!--- header START from tools/include/markdown/GHR001-header.md --->
此模块为 Armbian 项目自动安装、移除和检查 GitHub 自托管运行器的状态。它支持批量操作，交互运行时可以通过对话框输入参数。

<!--- header STOP from tools/include/markdown/GHR001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Armbian → GH runners**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://forum.armbian.com/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd GHR001
~~~


<!--- footer START from tools/include/markdown/GHR001-footer.md --->
=== "支持的命令"

    - **`install`**
      使用提供的配置或交互输入的值安装一个或多个 GitHub 运行器。

    - **`purge` / `remove`**
      根据提供的运行器名称序列和目标组织或仓库移除运行器。

    - **`status`**
      静默检查系统上是否正在运行 `actions.runner` 服务。

=== "可用参数"

    | 参数 | 说明 |
    |--------------------|-----------------------------------------------------------------------------|
    | `gh_token` | 具有管理自托管运行器所需管理员权限的 GitHub 令牌。 |
    | `runner_name` | 运行器名称前缀（默认 `armbian`）。 |
    | `start` | 运行器序列的起始编号，例如 `01`。 |
    | `stop` | 运行器序列的结束编号，例如 `05`。 |
    | `label_primary` | 第一个运行器的标签（默认 `alfa`）。 |
    | `label_secondary` | 其他运行器的标签（默认 `fast,images`）。 |
    | `organisation` | GitHub 组织名称（默认 `armbian`）。 |
    | `owner` | GitHub 用户或组织所有者（用于仓库级运行器）。 |
    | `repository` | GitHub 仓库名称（用于仓库级运行器）。 |

=== "运行行为"

    - **仅在交互模式下**，使用 `dialog` 提示用户输入缺少的参数。
    - 支持按连续编号（`start` 至 `stop`）批量安装运行器。
    - 调用内部的 `actions.runner.install` 和 `actions.runner.remove` 辅助程序。
    - 有运行器服务处于活动状态时返回 `0`，否则返回 `1`，便于脚本使用。
    - 检查状态时抑制错误和输出，便于在后台静默运行。

<!--- footer STOP from tools/include/markdown/GHR001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_armbian_runners install` |
| 移除用于 Armbian 自动化的 GitHub 运行器 | `armbian-config --api module_armbian_runners remove` |

---

_本应用归入 Armbian [Armbian 基础设施服务](/software/armbian/) 分类。_
