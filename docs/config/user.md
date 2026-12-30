---
seo_title: "Armbian 登录 Shell 与 MOTD 设置"
description: "通过 armbian-config 更改默认登录 Shell，并定制登录提示（MOTD）。"
comments: true
---

# Shell 和登录提示 { #shell-and-motd }


更改 Shell，调整登录提示

## 更改 Shell { #change-shell }


将系统范围内的默认 Shell 改为 Zsh


<!--- section image START from tools/include/images/SHELL1.png --->
![更改 Shell](/images/SHELL1.png)
<!--- section image STOP from tools/include/images/SHELL1.png --->


<!--- header START from tools/include/markdown/SHELL1-header.md --->
Zsh 是可定制的 Shell，可作为 Bash 的替代。`armbian-zsh` 集成了 Oh My Zsh，提供插件、主题以及自动建议、语法高亮和快捷导航等功能。

<!--- header STOP from tools/include/markdown/SHELL1-header.md --->


~~~ bash title="更改 Shell"
armbian-config --cmd SHELL1
~~~


~~~ bash title="将系统范围内的默认 Shell 改为 Bash"
armbian-config --cmd SHELL2
~~~



## 调整登录提示（MOTD） { #adjust-motd }


自定义登录欢迎信息（MOTD）


<!--- section image START from tools/include/images/MOTD01.png --->
![调整登录提示](/images/MOTD01.png)
<!--- section image STOP from tools/include/images/MOTD01.png --->


~~~ bash title="调整登录提示"
armbian-config --cmd MOTD01
~~~

