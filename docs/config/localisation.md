---
seo_title: "Armbian 时区、区域设置与键盘"
description: "使用 armbian-config 设置系统时区、区域和语言、键盘布局及主机名。"
comments: true
---

# 区域与语言 { #localisation }

## 更改系统时区 { #change-global-timezone }


<!--- section image START from tools/include/images/GTZ001.png --->
![更改系统时区](/images/GTZ001.png)
<!--- section image STOP from tools/include/images/GTZ001.png --->


~~~ bash title="更改系统时区"
armbian-config --cmd GTZ001
~~~


## 更改区域设置、语言和字符集 { #change-locales-reconfigure-the-language-and-character-set }


~~~ bash title="更改区域设置、语言和字符集"
armbian-config --cmd LOC001
~~~


## 更改键盘布局 { #change-keyboard-layout }


~~~ bash title="更改键盘布局"
armbian-config --cmd KEY001
~~~


## 更改系统主机名 { #change-system-hostname }


~~~ bash title="更改系统主机名"
armbian-config --cmd HOS001
~~~

