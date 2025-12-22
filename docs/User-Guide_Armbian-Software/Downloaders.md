---
comments: true
---

# 用于电影、电视节目、音乐和字幕的下载应用程序

## Bazarr


Bazarr 用于 Sonarr 和 Radarr 的自动字幕下载器


<!--- section image START from tools/include/images/BAZ001.png --->
[![Bazarr](/images/BAZ001.png)](#)
<!--- section image STOP from tools/include/images/BAZ001.png --->


<!--- header START from tools/include/markdown/BAZ001-header.md --->
Bazarr 是 Sonarr 和 Radarr 的配套应用程序。它可以根据您的需求管理和下载字幕。您可以为电视节目或电影定义您的偏好，Bazarr 会为您处理一切。

<!--- header STOP from tools/include/markdown/BAZ001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/BAZ001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/BAZ001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://wiki.bazarr.media/)  

~~~ custombash
armbian-config --cmd BAZ001
~~~


<!--- footer START from tools/include/markdown/BAZ001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **6767** 访问：

    - URL: `https://<your.IP>:6767`
    - 用户名/密码：admin / 首次 Web 界面登录时生成

=== "目录"

    - 安装目录：`/armbian/bazarr`
    - 站点配置目录：`/armbian/bazarr/config`
    - 下载目录：`/armbian/bazarr/movies` `/armbian/bazarr/tv`

=== "查看日志"

    ```sh
    docker logs -f bazarr
    ```

<!--- footer STOP from tools/include/markdown/BAZ001-footer.md --->


~~~ bash title="移除 Bazarr:"
armbian-config --cmd BAZ002
~~~


~~~ bash title="清除 Bazarr 及数据文件夹:"
armbian-config --cmd BAZ003
~~~




## Deluge


Deluge BitTorrent 客户端


<!--- section image START from tools/include/images/DEL001.png --->
[![Deluge](/images/DEL001.png)](#)
<!--- section image STOP from tools/include/images/DEL001.png --->


<!--- header START from tools/include/markdown/DEL001-header.md --->
Deluge⁠ 是一个轻量级、免费软件、跨平台的 BitTorrent 客户端。

<!--- header STOP from tools/include/markdown/DEL001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/DEL001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/DEL001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://deluge-torrent.org/userguide/)  

~~~ custombash
armbian-config --cmd DEL001
~~~


<!--- footer START from tools/include/markdown/DEL001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8112** 访问：

    - URL: `https://<your.IP>:8112`
    - 用户名/密码：默认用户/密码为 admin/deluge

=== "目录"

    - 安装目录：`/armbian/deluge`
    - 站点配置目录：`/armbian/deluge/config`
    - 下载目录：`/armbian/deluge/downloads`

=== "查看日志"

    ```sh
    docker logs -f deluge
    ```

<!--- footer STOP from tools/include/markdown/DEL001-footer.md --->


~~~ bash title="移除 Deluge:"
armbian-config --cmd DEL002
~~~


~~~ bash title="清除 Deluge 及数据文件夹:"
armbian-config --cmd DEL003
~~~




## qBittorrent


qBittorrent BitTorrent 客户端 


<!--- section image START from tools/include/images/DOW001.png --->
[![qBittorrent](/images/DOW001.png)](#)
<!--- section image STOP from tools/include/images/DOW001.png --->


<!--- header START from tools/include/markdown/DOW001-header.md --->
Qbittorrent⁠ 项目旨在提供 µTorrent 的开源软件替代品。qBittorrent 基于 Qt 工具包和 libtorrent-rasterbar 库。

<!--- header STOP from tools/include/markdown/DOW001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/DOW001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/DOW001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://github.com/qbittorrent/qBittorrent/wiki/)  

~~~ custombash
armbian-config --cmd DOW001
~~~


<!--- footer START from tools/include/markdown/DOW001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8090** 访问：

    - URL: `https://<your.IP>:8090`
    - 用户名/密码：admin / 首次 Web 界面登录时生成

=== "目录"

    - 安装目录：`/armbian/qbittorrent`
    - 站点配置目录：`/armbian/qbittorrent/config`
    - 下载目录：`/armbian/qbittorrent/downloads`

=== "查看日志"

    ```sh
    docker logs -f qbittorrent
    ```

<!--- footer STOP from tools/include/markdown/DOW001-footer.md --->


~~~ bash title="移除 qBittorrent:"
armbian-config --cmd DOW002
~~~


~~~ bash title="清除 qBittorrent 及数据文件夹:"
armbian-config --cmd DOW003
~~~


~~~ bash title="Prowlarr:"
armbian-config --cmd DOW025
~~~


<!--- footer START from tools/include/markdown/DOW025-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **9696** 访问：

    - URL: `https://<your.IP>:9696`
    - 用户名/密码：admin / 首次 Web 界面登录时生成

=== "目录"

    - 安装目录：`/armbian/prowlarr`
    - 站点配置目录：`/armbian/prowlarr/config`

=== "查看日志"

    ```sh
    docker logs -f prowlarr
    ```

<!--- footer STOP from tools/include/markdown/DOW025-footer.md --->


~~~ bash title="移除 Prowlarr:"
armbian-config --cmd DOW026
~~~


~~~ bash title="清除 Prowlarr 及数据文件夹:"
armbian-config --cmd DOW027
~~~







## Jellyseerr


Jellyseerr Jellyfin/Emby/Plex 集成安装


<!--- section image START from tools/include/images/JEL001.png --->
[![Jellyseerr](/images/JEL001.png)](#)
<!--- section image STOP from tools/include/images/JEL001.png --->


<!--- header START from tools/include/markdown/JEL001-header.md --->
Jellyseerr 是一个免费的开源软件应用程序，用于管理您的媒体库请求。它是 Overseerr 的一个分支，旨在为 Jellyfin 和 Emby 媒体服务器提供支持！

<!--- header STOP from tools/include/markdown/JEL001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/JEL001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/JEL001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://docs.jellyseerr.dev/)  

~~~ custombash
armbian-config --cmd JEL001
~~~


~~~ bash title="移除 Jellyseerr:"
armbian-config --cmd JEL002
~~~


~~~ bash title="清除 Jellyseerr 及数据文件夹:"
armbian-config --cmd JEL003
~~~




## Lidarr


Lidarr 自动音乐下载器


<!--- section image START from tools/include/images/LID001.png --->
[![Lidarr](/images/LID001.png)](#)
<!--- section image STOP from tools/include/images/LID001.png --->


<!--- header START from tools/include/markdown/LID001-header.md --->
Lidarr 是面向 Usenet 和 BitTorrent 用户的音乐收藏管理器。它可以监控多个 RSS 源以获取您喜爱的艺术家的新曲目，并会抓取、排序和重命名它们。它还可以配置为在更好的质量格式可用时自动升级已下载文件的质量。

<!--- header STOP from tools/include/markdown/LID001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/LID001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/LID001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://wiki.servarr.com/lidarr)  

~~~ custombash
armbian-config --cmd LID001
~~~


<!--- footer START from tools/include/markdown/LID001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8686** 访问：

    - URL: `https://<your.IP>:8686`
    - 用户名/密码：admin / 首次 Web 界面登录时生成

=== "目录"

    - 安装目录：`/armbian/lidarr`
    - 站点配置目录：`/armbian/lidarr/config`
    - 下载目录：`/armbian/lidarr/downloads` `/armbian/lidarr/music`

=== "查看日志"

    ```sh
    docker logs -f lidarr
    ```

<!--- footer STOP from tools/include/markdown/LID001-footer.md --->


~~~ bash title="移除 Lidarr:"
armbian-config --cmd LID002
~~~


~~~ bash title="清除 Lidarr 及数据文件夹:"
armbian-config --cmd LID003
~~~




## Medusa


Medusa 电视节目自动下载器


<!--- header START from tools/include/markdown/MDS001-header.md --->
Medusa 是一个用于电视节目的自动视频库管理器。它监视您喜爱的节目的新剧集，当它们发布时，它会发挥其魔力。

<!--- header STOP from tools/include/markdown/MDS001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/MDS001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/MDS001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://github.com/pymedusa/Medusa/wiki)  

~~~ custombash
armbian-config --cmd MDS001
~~~


<!--- footer START from tools/include/markdown/MDS001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8081** 访问：

    - URL: `https://<your.IP>:8081`

=== "目录"

    - 安装目录：`/armbian/medusa`
    - 站点配置目录：`/armbian/medusa/config`
    - 下载目录：`/armbian/medusa/downloads`
    - 电视节目下载目录：`/armbian/medusa/downloads/tv`

=== "查看日志"

    ```sh
    docker logs -f medusa
    ```

<!--- footer STOP from tools/include/markdown/MDS001-footer.md --->


~~~ bash title="移除 Medusa 电视节目下载器:"
armbian-config --cmd MDS002
~~~


~~~ bash title="清除 Medusa 电视节目下载器:"
armbian-config --cmd MDS003
~~~




## Radarr


Radarr 电影自动下载器


<!--- section image START from tools/include/images/RAD001.png --->
[![Radarr](/images/RAD001.png)](#)
<!--- section image STOP from tools/include/images/RAD001.png --->


<!--- header START from tools/include/markdown/RAD001-header.md --->
Radarr - Sonarr 的一个分支，用于处理电影，类似于 Couchpotato。

<!--- header STOP from tools/include/markdown/RAD001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/RAD001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/RAD001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://wiki.servarr.com/radarr)  

~~~ custombash
armbian-config --cmd RAD001
~~~


<!--- footer START from tools/include/markdown/RAD001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **7878** 访问：

    - URL: `https://<your.IP>:7878`
    - 用户名/密码：admin / 首次 Web 界面登录时生成

=== "目录"

    - 安装目录：`/armbian/radarr`
    - 站点配置目录：`/armbian/radarr/config`
    - 下载目录：`/armbian/radarr/movies`
    - 客户端下载目录：`/armbian/radarr/client`

=== "查看日志"

    ```sh
    docker logs -f radarr
    ```

<!--- footer STOP from tools/include/markdown/RAD001-footer.md --->


~~~ bash title="移除 Radarr:"
armbian-config --cmd RAD002
~~~


~~~ bash title="清除 Radarr 及数据文件夹:"
armbian-config --cmd RAD003
~~~




## Readarr


Readarr 电子书自动下载器


<!--- section image START from tools/include/images/RDR001.png --->
[![Readarr](/images/RDR001.png)](#)
<!--- section image STOP from tools/include/images/RDR001.png --->


<!--- header START from tools/include/markdown/RDR001-header.md --->
Readarr - 图书管理器和自动化（电子书的 Sonarr）

<!--- header STOP from tools/include/markdown/RDR001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/RDR001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/RDR001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://wiki.servarr.com/readarr)  

~~~ custombash
armbian-config --cmd RDR001
~~~


<!--- footer START from tools/include/markdown/RDR001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8787** 访问：

    - URL: `https://<your.IP>:8787`
    - 用户名/密码：admin / 首次 Web 界面登录时生成

=== "目录"

    - 安装目录：`/armbian/readarr`
    - 站点配置目录：`/armbian/readarr/config`
    - 下载目录：`/armbian/readarr/books` `/armbian/readarr/client`

=== "查看日志"

    ```sh
    docker logs -f readarr
    ```

<!--- footer STOP from tools/include/markdown/RDR001-footer.md --->


~~~ bash title="移除 Readarr:"
armbian-config --cmd RDR002
~~~


~~~ bash title="清除 Readarr 及数据文件夹:"
armbian-config --cmd RDR003
~~~




## SABnzbd


SABnzbd 新闻组下载器


<!--- section image START from tools/include/images/SABN01.png --->
[![SABnzbd](/images/SABN01.png)](#)
<!--- section image STOP from tools/include/images/SABN01.png --->


<!--- header START from tools/include/markdown/SABN01-header.md --->
Sabnzbd⁠ 通过自动化一切可能的功能，使 Usenet 尽可能简单和高效。您只需要添加一个 .nzb 文件。SABnzbd 会从那里接管，自动下载、验证、修复、解压和归档，无需人工干预。

<!--- header STOP from tools/include/markdown/SABN01-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/SABN01-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/SABN01-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://sabnzbd.org/wiki/faq)  

~~~ custombash
armbian-config --cmd SABN01
~~~


<!--- footer START from tools/include/markdown/SABN01-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8380** 访问：

    - URL: `https://<your.IP>:8380`
    - 用户名/密码：admin / 首次 Web 界面登录时生成

=== "目录"

    - 安装目录：`/armbian/sabnzbd`
    - 站点配置目录：`/armbian/sabnzbd/config`
    - 下载目录：`/armbian/sabnzbd/downloads`
    - 未完成的下载：`/armbian/sabnzbd/incomplete`

=== "查看日志"

    ```sh
    docker logs -f sabnzbd
    ```

<!--- footer STOP from tools/include/markdown/SABN01-footer.md --->


~~~ bash title="移除 SABnzbd:"
armbian-config --cmd SABN02
~~~


~~~ bash title="清除 SABnzbd 及数据文件夹:"
armbian-config --cmd SABN03
~~~




## Sonarr


Sonarr 电视节目自动下载器


<!--- section image START from tools/include/images/SON001.png --->
[![Sonarr](/images/SON001.png)](#)
<!--- section image STOP from tools/include/images/SON001.png --->


<!--- header START from tools/include/markdown/SON001-header.md --->
Sonarr（以前称为 NZBdrone）是面向 usenet 和 bittorrent 用户的 PVR。它可以监控多个 RSS 源以获取您喜爱的节目的新剧集，并会抓取、排序和重命名它们。它还可以配置为在更好的质量格式可用时自动升级已下载文件的质量。

<!--- header STOP from tools/include/markdown/SON001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/SON001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/SON001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://transmissionbt.com/)  

~~~ custombash
armbian-config --cmd SON001
~~~


<!--- footer START from tools/include/markdown/SON001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8989** 访问：

    - URL: `https://<your.IP>:8989`

=== "目录"

    - 安装目录：`/armbian/sonarr`
    - 站点配置目录：`/armbian/sonarr/config`
    - 下载目录：`/armbian/sonarr/tvseries`
    - 客户端下载目录：`/armbian/sonarr/client`

=== "查看日志"

    ```sh
    docker logs -f sonarr
    ```

<!--- footer STOP from tools/include/markdown/SON001-footer.md --->


~~~ bash title="移除 Sonarr:"
armbian-config --cmd SON002
~~~


~~~ bash title="清除 Sonarr 及数据文件夹:"
armbian-config --cmd SON003
~~~




## Transmission


Transmission BitTorrent 客户端


<!--- section image START from tools/include/images/TRA001.png --->
[![Transmission](/images/TRA001.png)](#)
<!--- section image STOP from tools/include/images/TRA001.png --->


<!--- header START from tools/include/markdown/TRA001-header.md --->
Transmission⁠ 设计用于简单而强大的使用。Transmission 具有您期望的 BitTorrent 客户端功能：加密、Web 界面、对等交换、磁力链接、DHT、µTP、UPnP 和 NAT-PMP 端口转发、webseed 支持、监视目录、跟踪器编辑、全局和每个种子的速度限制等。

<!--- header STOP from tools/include/markdown/TRA001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/TRA001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/TRA001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://transmissionbt.com/)  

~~~ custombash
armbian-config --cmd TRA001
~~~


<!--- footer START from tools/include/markdown/TRA001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **9091** 访问：

    - URL: `https://<your.IP>:9091`
    - 用户名/密码：admin / 首次 Web 界面登录时生成

=== "目录"

    - 安装目录：`/armbian/transmission`
    - 站点配置目录：`/armbian/transmission/config`
    - 下载目录：`/armbian/transmission/downloads`
    - 监视目录：`/armbian/transmission/watch`

=== "查看日志"

    ```sh
    docker logs -f transmission
    ```

<!--- footer STOP from tools/include/markdown/TRA001-footer.md --->


~~~ bash title="移除 Transmission:"
armbian-config --cmd TRA002
~~~


~~~ bash title="清除 Transmission 及数据文件夹:"
armbian-config --cmd TRA003
~~~



