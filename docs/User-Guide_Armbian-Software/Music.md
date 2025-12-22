---
comments: true
---

# 音乐服务器和流媒体

## Navidrome


Navidrome 音乐服务器和流媒体，兼容 Subsonic/Airsonic


<!--- section image START from tools/include/images/NAV001.png --->
[![Navidrome](/images/NAV001.png)](#)
<!--- section image STOP from tools/include/images/NAV001.png --->


<!--- header START from tools/include/markdown/NAV001-header.md --->
Navidrome 是一个现代、轻量级且自托管的音乐服务器和流媒体。它设计为与 Subsonic 和 Airsonic API 兼容，使其成为这些系统的即插即用替代品。使用 Navidrome，您可以使用任何兼容的 Subsonic 客户端（移动或桌面）从任何地方流式传输您的个人音乐收藏。它支持多用户访问、实时更新、专辑封面，并且以性能和简洁性为核心构建——非常适合组织和访问大型音乐库。

<!--- header STOP from tools/include/markdown/NAV001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/NAV001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/NAV001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://github.com/pynavidrome/navidrome/wiki)  

~~~ custombash
armbian-config --cmd NAV001
~~~


~~~ bash title="移除 Navidrome:"
armbian-config --cmd NAV002
~~~


~~~ bash title="清除 Navidrome 及数据文件夹:"
armbian-config --cmd NAV003
~~~


