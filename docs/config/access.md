---
seo_title: "Armbian SSH 服务与双因素认证"
description: "通过 armbian-config 管理 SSH 服务、加固远程访问，并在 Armbian 单板计算机上启用双因素认证（2FA）。"
comments: true
---

# SSH 服务 { #ssh-daemon }


管理 SSH 服务选项与双因素认证

## 原生服务 { #native }


禁用 root 登录


<!--- section image START from tools/include/images/ACC001.png --->
![原生 SSH 服务](/images/ACC001.png)
<!--- section image STOP from tools/include/images/ACC001.png --->


<!--- header START from tools/include/markdown/ACC001-header.md --->
可以管理原生 SSH 服务的登录安全、认证方式和连接限制，也可以启用基于时间的一次性密码（TOTP），为 SSH 访问增加一层双因素认证（2FA）。

<!--- header STOP from tools/include/markdown/ACC001-header.md --->


~~~ bash title="原生 SSH 服务"
armbian-config --cmd ACC001
~~~


~~~ bash title="允许 root 登录"
armbian-config --cmd ACC002
~~~


~~~ bash title="禁用密码登录"
armbian-config --cmd ACC003
~~~


~~~ bash title="启用密码登录"
armbian-config --cmd ACC004
~~~


~~~ bash title="禁用公钥登录"
armbian-config --cmd ACC005
~~~


~~~ bash title="启用公钥登录"
armbian-config --cmd ACC006
~~~


~~~ bash title="禁用 OTP 认证"
armbian-config --cmd ACC007
~~~


~~~ bash title="启用 OTP 认证"
armbian-config --cmd ACC008
~~~


~~~ bash title="生成新的 OTP 认证二维码"
armbian-config --cmd ACC009
~~~


~~~ bash title="显示 OTP 认证二维码"
armbian-config --cmd ACC010
~~~


~~~ bash title="禁用上次登录提示"
armbian-config --cmd ACC011
~~~


~~~ bash title="启用上次登录提示"
armbian-config --cmd ACC012
~~~













## 容器化服务 { #containerised }


在沙箱容器中运行 SSH 服务


<!--- section image START from tools/include/images/SSH001.png --->
![容器化 SSH 服务](/images/SSH001.png)
<!--- section image STOP from tools/include/images/SSH001.png --->


<!--- header START from tools/include/markdown/SSH001-header.md --->
容器化 SSH 服务在隔离环境内提供远程访问。用户通过 SSH 登录后，只能访问映射进容器的目录和在容器内运行的进程，不会因此取得宿主机的直接 SSH 访问权限。
<!--- header STOP from tools/include/markdown/SSH001-header.md --->


~~~ bash title="容器化 SSH 服务"
armbian-config --cmd SSH001
~~~


<!--- footer START from tools/include/markdown/SSH001-footer.md --->
=== "连接 SSH 服务"

    - `ssh username@<your.IP> -p 2222`

=== "目录"

    - 安装目录：`/armbian/openssh-server`
    - 配置目录：`/armbian/openssh-server/config`
    - 共享存储目录：`USER_DEFINED`

=== "查看日志"

    ```sh
    docker logs -f openssh-server
    ```

<!--- footer STOP from tools/include/markdown/SSH001-footer.md --->


~~~ bash title="移除容器化 SSH 服务"
armbian-config --cmd SSH002
~~~


~~~ bash title="彻底移除容器化 SSH 服务及数据目录"
armbian-config --cmd SSH003
~~~



