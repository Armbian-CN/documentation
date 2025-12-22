---
comments: true
---

# Armbian 基础设施服务

## CDN 路由器


用于仓库镜像自动化的路由器


<!--- section image START from tools/include/images/ART001.png --->
[![CDN router](/images/ART001.png)](#)
<!--- section image STOP from tools/include/images/ART001.png --->


<!--- header START from tools/include/markdown/ART001-header.md --->
Armbian 路由器是一个智能重定向系统，通过自动将用户引导至最佳可用镜像来优化文件下载。它根据地理位置、服务器健康状况和文件可用性评估每个下载请求，确保更快的下载速度、平衡的负载分配和高可用性。此核心服务支撑着 Armbian 的可扩展镜像网络，无缝路由流量以提高全球最终用户的性能和可靠性。

<!--- header STOP from tools/include/markdown/ART001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/ART001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/ART001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__Maintainer:__ @armbian  
__Documentation:__ [Link](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd ART001
~~~


~~~ bash title="移除 CDN 路由器:"
armbian-config --cmd ART002
~~~



## GH runners


用于 Armbian 自动化的 GitHub 运行器


<!--- section image START from tools/include/images/GHR001.png --->
[![GH runners](/images/GHR001.png)](#)
<!--- section image STOP from tools/include/images/GHR001.png --->


<!--- header START from tools/include/markdown/GHR001-header.md --->
此模块自动化 Armbian 项目的 GitHub 自托管运行器的安装、移除和状态检查。它支持批量操作，并在交互式运行时通过对话框提示进行用户输入。

<!--- header STOP from tools/include/markdown/GHR001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/GHR001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/GHR001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__Maintainer:__ @armbian  
__Documentation:__ [Link](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd GHR001
~~~


<!--- footer START from tools/include/markdown/GHR001-footer.md --->
=== "支持的命令"

- **`install`**  
  使用提供的配置或交互式提示的值安装一个或多个 GitHub 运行器。

- **`purge` / `remove`**  
  根据提供的运行器名称系列和目标组织或仓库移除运行器。

- **`status`**  
  静默检查系统上是否有任何 `actions.runner` 服务正在运行。

=== "可用开关"

| 开关             | 描述                                                                 |
|--------------------|-----------------------------------------------------------------------------|
| `gh_token`         | 具有管理自托管运行器权限的 GitHub 令牌。               |
| `runner_name`      | 运行器系列的名称前缀（默认：`armbian`）。                     |
| `start`            | 运行器系列的起始索引（例如：`01`）。                              |
| `stop`             | 运行器系列的结束索引（例如：`05`）。                                |
| `label_primary`    | 第一个运行器的标签（默认：`alfa`）。                              |
| `label_secondary`  | 其他运行器的标签（默认：`fast,images`）。                     |
| `organisation`     | GitHub 组织名称（默认：`armbian`）。                              |
| `owner`            | GitHub 用户或组织所有者（用于仓库级运行器）。            |
| `repository`       | GitHub 仓库名称（用于仓库级运行器）。                       |

=== "行为"

- 仅在交互模式下通过 `dialog` 提示用户输入缺失的开关。
- 支持使用顺序编号（`start` 到 `stop`）批量安装运行器。
- 调用内部 `actions.runner.install` 和 `actions.runner.remove` 辅助函数。
- 如果有任何运行器服务处于活动状态，返回 `0`，否则返回 `1`（用于脚本）。
- 检查状态时抑制错误和输出，以在后台使用时保持静默。

<!--- footer STOP from tools/include/markdown/GHR001-footer.md --->


~~~ bash title="移除 Armbian 自动化的 GitHub runners:"
armbian-config --cmd GHR002
~~~



## Rsyncd server


<!--- section image START from tools/include/images/RSD001.png --->
[![Rsyncd server](/images/RSD001.png)](#)
<!--- section image STOP from tools/include/images/RSD001.png --->

__Edit:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/RSD001-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/RSD001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__Maintainer:__ @armbian  
__Documentation:__ [Link](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd RSD001
~~~


~~~ bash title="移除 Armbian rsyncd 服务器:"
armbian-config --cmd RSD002
~~~

