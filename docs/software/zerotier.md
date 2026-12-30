---
title: "ZeroTier"
seo_title: "在 Armbian 上安装 ZeroTier"
description: "在 Armbian 上安装和运行 ZeroTier。通过私有网络连接各地的设备。适用于 ARM64 和 x86 单板计算机。"
image: /images/ZTR001.png
category: "VPN"
comments: true
---
# ZeroTier


借助 ZeroTier，可通过自己的私有网络连接各地的设备。


<!--- section image START from tools/include/images/ZTR001.png --->
![ZeroTier](/images/ZTR001.png){ .app-logo }
<!--- section image STOP from tools/include/images/ZTR001.png --->


安装入口为 **[armbian-config](/config/) → Software → VPN → ZeroTier**

The app has no separate image. [Install an Armbian OS image first](/software/#how-to-install-an-app), then the app.

~~~ custombash title="通过命令行安装"
armbian-config --cmd ZTR001
~~~


---

_本应用归入 Armbian [虚拟专用网络工具](/software/vpn/) 分类。_
