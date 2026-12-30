---
title: "Code-server"
seo_title: "在 Armbian 上安装 Code-server"
description: "在 Armbian 上安装和运行 Code-server。在浏览器中使用远程服务器上的 VS Code。适用于 ARM64 和 x86 单板计算机。"
image: /images/COD001.png
category: "DevTools"
comments: true
---
# Code-server


<!--- section image START from tools/include/images/COD001.png --->
![Code-server](/images/COD001.png){ .app-logo }
<!--- section image STOP from tools/include/images/COD001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://github.com/linuxserver/docker-code-server) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8443`


<!--- header START from tools/include/markdown/COD001-header.md --->
Code-server 将 VS Code 运行在远程服务器上，可通过浏览器访问。任何带浏览器的设备都能使用 Visual Studio Code，无需在本地安装，各设备可共用同一个开发环境。

code-server 基于开源的 [VS Code](https://code.visualstudio.com/)，提供熟悉的 VS Code 界面和远程开发功能。这里使用由 [LinuxServer.io](https://www.linuxserver.io/) 维护、针对容器部署优化的版本，适合 ARM 设备、云服务器或家庭实验室。

*主要功能*

- **完整的 VS Code 体验**。使用 VS Code 的扩展市场、主题和设置。
- **通过浏览器访问**。可以用 Chrome、Firefox、Safari 或 Edge 打开开发环境。
- **提高资源利用率**。将编译和开发任务交给性能更强的服务器。
- **持久化工作区**。设置、扩展和文件可跨会话保留。
- **多用户支持**。每个容器都提供隔离的开发环境。
- **SSH 集成**。通过内置终端访问服务器并执行命令。
- **扩展市场**。为不同编程语言或框架安装扩展。
- **跨平台**。可使用 Windows、Mac、Linux、iOS 或 Android 设备开发。

---

适用于在 **ARM 单板计算机**、**云实例**或**家庭实验室服务器**上工作，并希望随时访问同一个开发环境的开发者。

<!--- header STOP from tools/include/markdown/COD001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Dev Tools → Code-server**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://github.com/linuxserver/docker-code-server)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd COD001
~~~


<!--- footer START from tools/include/markdown/COD001-footer.md --->
=== "访问网页界面"

    - 默认登录按上游说明无需密码，可通过下文的可选变量设置。

    **提示**。上游说明 Code-server 默认使用自签名证书提供 HTTPS，浏览器可能因此显示安全警告。

=== "目录"

    - 安装目录 `/armbian/code-server`
    - 配置目录 `/armbian/code-server/config`

=== "可选环境变量"

    可用以下环境变量自定义 code-server。

    - **PASSWORD** 为网页界面设置普通密码，生产环境不建议使用。
    - **HASHED_PASSWORD** 设置哈希密码，推荐用它提高安全性。
    - **SUDO_PASSWORD** 设置 code-server 终端内使用 sudo 所需的密码。
    - **PROXY_DOMAIN** 配置用于反向代理的域名。
    - **DEFAULT_WORKSPACE** 设置默认工作区目录。
    - **PWA_APPNAME** 自定义渐进式 Web 应用（PWA）名称。

    请编辑容器以添加这些变量，然后重启。

    ```sh
    docker stop code-server
    docker rm code-server
    # Then reinstall with modified environment variables
    ```

=== "查看日志"

    ```sh
    docker logs -f code-server
    ```

=== "生成密码哈希"

    为 HASHED_PASSWORD 变量生成哈希密码。

    ```sh
    docker run -it --rm lscr.io/linuxserver/code-server:latest hash_password
    ```

=== "故障排除"

    - **浏览器显示证书警告**。上游说明使用自签名证书，确认是在访问自己的服务后，可按浏览器提示继续。
    - **无法访问网页界面**。检查防火墙是否开放 8443 端口。
    - **无法安装扩展**。检查容器能否连通互联网。
    - **运行缓慢**。可考虑提高 Docker 的资源限制。

<!--- footer STOP from tools/include/markdown/COD001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_code-server install` |
| 移除 Code-server | `armbian-config --api module_code-server remove` |
| 彻底清除 Code-server 及数据目录 | `armbian-config --api module_code-server purge` |
| 查看状态 | `armbian-config --api module_code-server status` |
| 查看帮助 | `armbian-config --api module_code-server help` |

---

_本应用归入 Armbian [开发应用与工具](/software/dev-tools/) 分类。_
