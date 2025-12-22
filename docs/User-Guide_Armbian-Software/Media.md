---
comments: true
---

# 媒体服务器、组织器和编辑器

## Emby


Emby 组织视频、音乐、直播电视和照片


<!--- section image START from tools/include/images/EMB001.png --->
[![Emby](/images/EMB001.png)](#)
<!--- section image STOP from tools/include/images/EMB001.png --->


<!--- header START from tools/include/markdown/EMB001-header.md --->
Emby 组织视频、音乐、直播电视和照片 from personal media libraries and streams them to smart TVs, streaming boxes and mobile devices. This container is packaged as a standalone emby Media Server.

<!--- header STOP from tools/include/markdown/EMB001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/EMB001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/EMB001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @schwar3kat  
__Documentation:__ [Link](https://emby.media)  

~~~ custombash
armbian-config --cmd EMB001
~~~


<!--- footer START from tools/include/markdown/EMB001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8091**:

    - URL: `https://<your.IP>:8091`

=== "目录"

    - 安装目录： `/armbian/emby`
    - 站点配置目录： `/armbian/emby/config`
    - 数据目录： `/armbian/emby/tvshows` `/armbian/emby/movies`

=== "查看日志"

    ```sh
    docker logs -f emby
    ```

<!--- footer STOP from tools/include/markdown/EMB001-footer.md --->


~~~ bash title="移除 Emby server:"
armbian-config --cmd EMB002
~~~


~~~ bash title="清除 Emby server 及数据文件夹:"
armbian-config --cmd EMB003
~~~




## Filebrowser


Filebrowser 提供可通过浏览器访问的基于 Web 的文件管理器


<!--- section image START from tools/include/images/FIL001.png --->
[![Filebrowser](/images/FIL001.png)](#)
<!--- section image STOP from tools/include/images/FIL001.png --->


<!--- header START from tools/include/markdown/FIL001-header.md --->
**Filebrowser** is a lightweight, web-based file manager that gives you direct access to your files from any browser. It allows users to upload, delete, preview, rename, and organize files and folders — all through a clean, responsive interface.

**Key Features**

- Modern and intuitive web interface
- User management with role-based access
- File uploads, downloads, sharing, and previews
- Custom branding support
- Configurable directory access
- Runs as a single binary or Docker container

Official site: [https://filebrowser.org](https://filebrowser.org)

<!--- header STOP from tools/include/markdown/FIL001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/FIL001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/FIL001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://filebrowser.org/)  

~~~ custombash
armbian-config --cmd FIL001
~~~


<!--- footer START from tools/include/markdown/FIL001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8095**:

    - URL: `http://<your.IP>:8095`
    - 用户名/密码： admin / admin

=== "目录"

    - 安装目录： `/armbian/filebrowser`
    - 根目录： `/armbian/filebrowser/srv`
    - 数据库目录： `/armbian/filebrowser/database`
    - 配置文件： `/armbian/filebrowser/filebrowser.json`
    - 品牌目录： `/armbian/filebrowser/branding`

=== "查看日志"

    ```sh
    docker logs -f filebrowser
    ```

<!--- footer STOP from tools/include/markdown/FIL001-footer.md --->


~~~ bash title="移除 Filebrowser container:"
armbian-config --cmd FIL002
~~~


~~~ bash title="清除 Filebrowser container 及数据文件夹:"
armbian-config --cmd FIL003
~~~




## Hastebin


Hastebin 粘贴服务器


<!--- section image START from tools/include/images/HPS001.png --->
[![Hastebin](/images/HPS001.png)](#)
<!--- section image STOP from tools/include/images/HPS001.png --->


<!--- header START from tools/include/markdown/HPS001-header.md --->
Hastebin is a fast and simple self-hosted pastebin server. It allows users to quickly share text snippets like logs, code, or notes via a web interface or API. Hastebin is lightweight, easy to deploy with Docker, and ideal for teams needing private, temporary paste storage.

<!--- header STOP from tools/include/markdown/HPS001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/HPS001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/HPS001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @efectn  
__Documentation:__ [Link](https://github.com/rpardini/ansi-hastebin)  

~~~ custombash
armbian-config --cmd HPS001
~~~


~~~ bash title="移除 Hastebin:"
armbian-config --cmd HPS002
~~~


~~~ bash title="清除 Hastebin 及数据文件夹:"
armbian-config --cmd HPS003
~~~




## Immich


Immich - 高性能自托管照片和视频备份解决方案


<!--- section image START from tools/include/images/IMM001.png --->
[![Immich](/images/IMM001.png)](#)
<!--- section image STOP from tools/include/images/IMM001.png --->


<!--- header START from tools/include/markdown/IMM001-header.md --->
[**Immich**](https://immich.app/) is a self-hosted photo and video backup solution, designed for individuals and families who want:

- An alternative to cloud-based services like Google Photos or iCloud  
- A private, secure place to store, browse, and share memories  
- Powerful features like automatic mobile uploads, facial recognition, and search  
- A modern, responsive web and mobile interface for easy access

Thanks to Immich being built with modern technologies like NestJS, TypeScript, and machine learning integrations, users enjoy a smooth, intelligent media experience. Whether you’re a casual user backing up phone photos or a tech-savvy person managing media across multiple devices, Immich provides the flexibility and control of a cloud solution—on your own server.

**Summary**

- **Immich** is ideal if you want full privacy, open-source flexibility, and control over your data.
- **Google Photos** is convenient and polished but comes with trade-offs in privacy and cost at scale.
- **Synology Photos** fits well in homes or small offices already using Synology NAS systems, offering good performance with integrated features.

<!--- header STOP from tools/include/markdown/IMM001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/IMM001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/IMM001-header.md)  
__Status:__ Preview  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://immich.app/docs)  

~~~ custombash
armbian-config --cmd IMM001
~~~


<!--- footer START from tools/include/markdown/IMM001-footer.md --->
=== "访问服务"

    Immich is accessible via HTTP on port **8077**:

    - URL: `http://<your.IP>:8077`

=== "Default credentials"

    - 邮箱：*（在初始设置时设置）*
    - 密码：*（在初始设置时设置）*

=== "目录"

    - 上传： `/armbian/immich/photos/upload/`
    - 缩略图： `/armbian/immich/photos/thumbs/`
    - 个人资料图片： `/armbian/immich/photos/profile/`
    - 库： `/armbian/immich/photos/library/`
    - 编码视频： `/armbian/immich/photos/encoded-video/`
    - 备份： `/armbian/immich/photos/backups/`

=== "查看日志"

    ```sh
    docker logs -f immich
    ```

=== "Immich vs Google Photos vs Synology Photos"

    | Feature / Aspect               | **Immich**                                | **Google Photos**                           | **Synology Photos**                         |
    |-------------------------------|-------------------------------------------|---------------------------------------------|---------------------------------------------|
    | **Hosting**                   | Self-hosted                               | Cloud (Google infrastructure)               | Self-hosted (on Synology NAS)               |
    | **Privacy & Control**         | Full control, private data storage        | Data stored and analyzed by Google          | Full control within your NAS environment    |
    | **Automatic Uploads**         | Yes (via mobile app)                      | Yes (via mobile app)                        | Yes (via mobile app or Synology Drive)      |
    | **Facial Recognition**        | Yes (on-device)                           | Yes (cloud-based)                           | Yes (on-device)                             |
    | **Object & Scene Detection**  | Yes (limited but improving)               | Yes (advanced AI)                           | Yes (basic)                                 |
    | **Web Interface**             | Yes (modern and responsive)               | Yes                                         | Yes                                         |
    | **Mobile Apps**               | Yes (iOS & Android)                       | Yes (iOS & Android)                         | Yes (iOS & Android)                         |
    | **Albums & Sharing**          | Yes (with public and private sharing)     | Yes (advanced sharing options)              | Yes                                         |
    | **Multi-user Support**        | Yes                                       | Limited (mostly single user)                | Yes (multi-user, tied to NAS users)         |
    | **Backup Original Quality**   | Yes (no compression)                      | Only with paid storage                      | Yes (NAS dependent)                         |
    | **Offline Access**            | Limited (depends on app setup)            | Yes (with sync)                             | Yes                                         |
    | **Open Source**               | Yes                                       | No                                          | No                                          |
    | **Hardware Requirement**      | Any Docker-capable server or NAS          | N/A (runs on Google’s cloud)                | Synology NAS required                       |
    | **Price**                     | Free (self-hosted, you pay for hardware)  | Free (with limitations) / Paid for storage  | Included with NAS, hardware cost required   |

<!--- footer STOP from tools/include/markdown/IMM001-footer.md --->


~~~ bash title="移除 Immich:"
armbian-config --cmd IMM002
~~~


~~~ bash title="清除 Immich 及数据文件夹:"
armbian-config --cmd IMM003
~~~




## Jellyfin


Jellyfin 媒体系统


<!--- section image START from tools/include/images/JMS001.png --->
[![Jellyfin](/images/JMS001.png)](#)
<!--- section image STOP from tools/include/images/JMS001.png --->


<!--- header START from tools/include/markdown/JMS001-header.md --->
Jellyfin is a Free Software Media System that puts you in control of managing and streaming your media. It is an alternative to the proprietary Emby and Plex, to provide media from a dedicated server to end-user devices via multiple apps. Jellyfin is descended from Emby's 3.5.2 release and ported to the .NET Core framework to enable full cross-platform support. There are no strings attached, no premium licenses or features, and no hidden agendas: just a team who want to build something better and work together to achieve it.

<!--- header STOP from tools/include/markdown/JMS001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/JMS001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/JMS001-header.md)  
__Status:__ Preview  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://jellyfin.org/docs/general/quick-start/)  

~~~ custombash
armbian-config --cmd JMS001
~~~


<!--- footer START from tools/include/markdown/JMS001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8096**:

    - URL: `http://<your.IP>:8096`
    用户名和密码在首次登录时设置

=== "目录"

    - 安装目录： `/armbian/jellyfin`
    - 站点配置目录： `/armbian/jellyfin/config`
    - 电视节目目录： `/armbian/jellyfin/tvseries`
    - 电影目录： `/armbian/jellyfin/movies`

=== "查看日志"

    ```sh
    docker logs -f jellyfin
    ```

<!--- footer STOP from tools/include/markdown/JMS001-footer.md --->


~~~ bash title="移除 Jellyfin:"
armbian-config --cmd JMS002
~~~


~~~ bash title="清除 Jellyfin 及数据文件夹:"
armbian-config --cmd JMS003
~~~




## Navidrome


Navidrome 音乐服务器和流媒体，兼容 Subsonic/Airsonic


<!--- section image START from tools/include/images/NAV001.png --->
[![Navidrome](/images/NAV001.png)](#)
<!--- section image STOP from tools/include/images/NAV001.png --->


<!--- header START from tools/include/markdown/NAV001-header.md --->
Navidrome is a modern, lightweight, and self-hosted music server and streamer. It's designed to be compatible with the Subsonic and Airsonic APIs, making it a drop-in replacement for users of those systems. With Navidrome, you can stream your personal music collection from anywhere using any compatible Subsonic client (mobile or desktop). It supports multi-user access, real-time updates, album artwork, and is built with performance and simplicity in mind—perfect for organizing and accessing large music libraries.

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




## Nextcloud


Nextcloud 内容协作平台


<!--- section image START from tools/include/images/NCT001.png --->
[![Nextcloud](/images/NCT001.png)](#)
<!--- section image STOP from tools/include/images/NCT001.png --->


<!--- header START from tools/include/markdown/NCT001-header.md --->
Nextcloud gives you access to all your files wherever you are. Where are your photos and documents? With Nextcloud you pick a server of your choice, at home, in a data center or at a provider. And that is where your files will be. Nextcloud runs on that server, protecting your data and giving you access from your desktop or mobile devices. Through Nextcloud you also access, sync and share your existing data on that FTP drive at the office, a Dropbox or a NAS you have at home.

<!--- header STOP from tools/include/markdown/NCT001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/NCT001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/NCT001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://nextcloud.com/support/)  

~~~ custombash
armbian-config --cmd NCT001
~~~


<!--- footer START from tools/include/markdown/NCT001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **1443**:

    - URL: `https://<your.IP>:1443`
    - 用户名/密码： admin / generate at first web interface login

=== "目录"

    - 安装目录： `/armbian/nextcloud`
    - 站点配置目录： `/armbian/nextcloud/config`
    - 数据目录： `/armbian/nextcloud/data`

=== "查看日志"

    ```sh
    docker logs -f nextcloud
    ```

<!--- footer STOP from tools/include/markdown/NCT001-footer.md --->


~~~ bash title="移除 Nextcloud:"
armbian-config --cmd NCT002
~~~


~~~ bash title="清除 Nextcloud 及数据文件夹:"
armbian-config --cmd NCT003
~~~




## OMV


使用 OpenMediaVault 部署 NAS


<!--- section image START from tools/include/images/OMV001.png --->
[![OMV](/images/OMV001.png)](#)
<!--- section image STOP from tools/include/images/OMV001.png --->


<!--- header START from tools/include/markdown/OMV001-header.md --->
OpenMediaVault (OMV) is a powerful, open-source network-attached storage (NAS) operating system built on the Debian Linux distribution. It is designed to provide a simple and intuitive web-based interface for managing storage devices and network services, making it ideal for home users, small offices, and even advanced users looking for a customizable and efficient NAS solution.

OMV supports a wide range of features, including various file systems (EXT4, XFS, BTRFS, etc.), software RAID configurations, scheduled backups, and user and group management. It offers support for common network protocols such as SMB/CIFS (Windows file sharing), NFS, FTP, and SSH, enabling seamless file access across different platforms.

Through its modular design, OpenMediaVault can be easily extended with plugins, allowing users to add functionality like Docker support, media servers, cloud synchronization tools, BitTorrent clients, and more. The system is designed for stability and ease of use, with regular updates and a strong community supporting development and troubleshooting.

Whether used on a dedicated server, a Raspberry Pi, or virtualized hardware, OMV provides a flexible and reliable way to build your own custom NAS.  

**Warning**: installation works only on Debian (bookworm) based Armbian image.
<!--- header STOP from tools/include/markdown/OMV001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/OMV001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/OMV001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">amd64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://docs.openmediavault.org/en/stable/)  

~~~ custombash
armbian-config --cmd OMV001
~~~


<!--- footer START from tools/include/markdown/OMV001-footer.md --->
=== "访问 Web 界面"

    The OpenMediaVault web interface is accessible via the default HTTP port:

    - URL: `http://<your.IP>:80`
    - 用户名/密码： admin / openmediavault (change after first login)

=== "目录"

    - Default config directory: `/etc/openmediavault/`
    - Shared folders base path: `/srv/dev-disk-by-.../`
    - Plugin data directories may vary by service (e.g., Docker, SMB, etc.)

=== "Usage"

    - Use the web interface to configure storage, users, services, and plugins
    - Create shared folders and enable SMB/NFS to access files over the network
    - Monitor system status, performance, and logs from the dashboard

=== "Plugins and Add-ons"

    OpenMediaVault supports a wide range of community plugins:

    - Docker support via `openmediavault-compose` or `omv-extras`
    - Media servers (e.g., Plex, Jellyfin)
    - Backup tools (e.g., rsync, USB backup)
    - Cloud sync (e.g., Rclone)

    Install plugins through the web interface after enabling OMV-Extras.

=== "查看日志"

    ```sh
    journalctl -u openmediavault-engined
    tail -f /var/log/syslog
    ```

<!--- footer STOP from tools/include/markdown/OMV001-footer.md --->


~~~ bash title="移除 OpenMediaVault:"
armbian-config --cmd OMV002
~~~



## Owncloud


Owncloud 共享文件和文件夹，简单安全


<!--- section image START from tools/include/images/OWC001.png --->
[![Owncloud](/images/OWC001.png)](#)
<!--- section image STOP from tools/include/images/OWC001.png --->


<!--- header START from tools/include/markdown/OWC001-header.md --->
ownCloud is a free and open-source software project for content collaboration and sharing and syncing of files in distributed and federated enterprise scenarios.

<!--- header STOP from tools/include/markdown/OWC001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/OWC001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/OWC001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://doc.owncloud.com/)  

~~~ custombash
armbian-config --cmd OWC001
~~~


<!--- footer START from tools/include/markdown/OWC001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **7787**:

    - URL: `http://<your.IP>:7787`
    - 用户名/密码： admin / admin

=== "目录"

    - 安装目录： `/armbian/owncloud`
    - 站点配置目录： `/armbian/owncloud/config`
    - 数据目录： `/armbian/owncloud/data`

=== "查看日志"

    ```sh
    docker logs -f owncloud
    ```

<!--- footer STOP from tools/include/markdown/OWC001-footer.md --->


~~~ bash title="移除 Owncloud:"
armbian-config --cmd OWC002
~~~


~~~ bash title="清除 Owncloud 及数据文件夹:"
armbian-config --cmd OWC003
~~~




## Syncthing


Syncthing 连续文件同步


<!--- section image START from tools/include/images/STC001.png --->
[![Syncthing](/images/STC001.png)](#)
<!--- section image STOP from tools/include/images/STC001.png --->


<!--- header START from tools/include/markdown/STC001-header.md --->
Syncthing replaces proprietary sync and cloud services with something open, trustworthy and decentralized. Your data is your data alone and you deserve to choose where it is stored, if it is shared with some third party and how it's transmitted over the Internet.

<!--- header STOP from tools/include/markdown/STC001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/STC001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/STC001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://docs.syncthing.net/)  

~~~ custombash
armbian-config --cmd STC001
~~~


<!--- footer START from tools/include/markdown/STC001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8884**:

    - URL: `https://<your.IP>:8884`
    - 用户名/密码： There is none, but it is highly suggested setting a password for this container. To do this go to Actions -> Settings -> set user/password for the webUI.

=== "目录"

    - 安装目录： `/armbian/syncthing`
    - 站点配置目录： `/armbian/syncthing/config`
    - 数据目录： `/armbian/syncthing/data1` `/armbian/syncthing/data2`

=== "查看日志"

    ```sh
    docker logs -f syncthing
    ```

<!--- footer STOP from tools/include/markdown/STC001-footer.md --->


~~~ bash title="移除 Syncthing:"
armbian-config --cmd STC002
~~~


~~~ bash title="清除 Syncthing 及数据文件夹:"
armbian-config --cmd STC003
~~~




## Stirling


Stirling PDF 用于查看和编辑 PDF 文件的工具


<!--- section image START from tools/include/images/STR001.png --->
[![Stirling](/images/STR001.png)](#)
<!--- section image STOP from tools/include/images/STR001.png --->


<!--- header START from tools/include/markdown/STR001-header.md --->
Stirling-PDF is a robust, locally hosted web-based PDF manipulation tool using Docker. It enables you to carry out various operations on PDF files, including splitting, merging, converting, reorganizing, adding images, rotating, compressing, and more. This locally hosted web application has evolved to encompass a comprehensive set of features, addressing all your PDF requirements.

<!--- header STOP from tools/include/markdown/STR001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/STR001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/STR001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://docs.stirlingpdf.com)  

~~~ custombash
armbian-config --cmd STR001
~~~


<!--- footer START from tools/include/markdown/STR001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8075**:

    - URL: `https://<your.IP>:8075`

=== "目录"

    - 安装目录： `/armbian/stirling`

=== "查看日志"

    ```sh
    docker logs -f stirling-pdf
    ```

<!--- footer STOP from tools/include/markdown/STR001-footer.md --->


~~~ bash title="移除 Stirling PDF:"
armbian-config --cmd STR002
~~~


~~~ bash title="清除 Stirling PDF 及数据文件夹:"
armbian-config --cmd STR003
~~~



