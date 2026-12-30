---
title: 镜像站网络
seo_title: "Armbian 镜像站网络与下载重定向服务"
description: "Armbian 下载重定向服务会为每次下载选择附近速度最快的镜像站。查看活跃镜像站及服务工作原理。"
---
# 镜像站网络 { #mirrors }

[Armbian 镜像站系统](https://github.com/armbian/armbian-router)根据地理距离和运行状态，为每位用户选择最合适的服务器，以提高文件分发效率。你可以从下方列表中选取附近的镜像站，或继续阅读了解其工作原理。要提供镜像服务，请参阅[**运行镜像站**](/contribute/run-a-mirror/)。

<!-- mirrors:start -->
## 当前镜像站 { #current-mirrors }

| 站点 | 旗帜 | 软件包 | 镜像 | 归档 | Rsync |
|:-----|------|:--------:|:------:|:-------:|:-----:|
| [Atomo Networks](https://armbian.atomonetworks.com) | [![意大利](https://flagsapi.com/IT/shiny/32.png)](https://www.openstreetmap.org/search?lat=38.157745&lon=13.195175) | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| [Auroradev Chicago](https://armbian.chi.auroradev.org) | [![美国](https://flagsapi.com/US/shiny/32.png)](https://www.openstreetmap.org/search?lat=41.881832&lon=-87.623177) | :white_check_mark: | :white_check_mark: |  |  |
| [Auroradev Las Vegas](https://armbian.lv.auroradev.org) | [![美国](https://flagsapi.com/US/shiny/32.png)](https://www.openstreetmap.org/search?lat=36.18811&lon=-115.176468) | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| [Nardol](https://armbian.nardol.ovh) | [![法国](https://flagsapi.com/FR/shiny/32.png)](https://www.openstreetmap.org/search?lat=48.8582&lon=2.3387) | :white_check_mark: | :white_check_mark: |  |  |
| [neetle.net](https://armbian.neetle.net) | [![斯洛伐克](https://flagsapi.com/SK/shiny/32.png)](https://www.openstreetmap.org/search?lat=47.7636&lon=18.1226) | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
| [Systemonachip](https://armbian.systemonachip.net) | [![奥地利](https://flagsapi.com/AT/shiny/32.png)](https://www.openstreetmap.org/search?lat=48.3003&lon=16.3441) | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
| [SBC mirror Australia](https://au.sbcmirror.org) | [![澳大利亚](https://flagsapi.com/AU/shiny/32.png)](https://www.openstreetmap.org/search?lat=-33.8715&lon=151.2006) | :white_check_mark: | :white_check_mark: |  |  |
| [Distrohub](https://distrohub.kyiv.ua) | [![乌克兰](https://flagsapi.com/UA/shiny/32.png)](https://www.openstreetmap.org/search?lat=50.458&lon=30.5303) | :white_check_mark: | :white_check_mark: |  | :white_check_mark: |
| [SBC mirror Spain](https://es.sbcmirror.org) | [![西班牙](https://flagsapi.com/ES/shiny/32.png)](https://www.openstreetmap.org/search?lat=40.4163&lon=-3.6934) | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
| [Hetzner Nuremberg](https://fi.mirror.armbian.de) | [![德国](https://flagsapi.com/DE/shiny/32.png)](https://www.openstreetmap.org/search?lat=51.2993&lon=9.491) | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| [Imola](https://imola.armbian.com) | [![斯洛文尼亚](https://flagsapi.com/SI/shiny/32.png)](https://www.openstreetmap.org/search?lat=46.081638&lon=14.526054) | :white_check_mark: | :white_check_mark: |  |  |
| [Armbian Estonia](https://k-space.ee.armbian.com) | [![爱沙尼亚](https://flagsapi.com/EE/shiny/32.png)](https://www.openstreetmap.org/search?lat=59.397987&lon=24.661898) | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
| [Albony](https://mirror.albony.in) | ![Cloudflare 任播](https://flagcdn.com/32x24/un.png) | :white_check_mark: |  |  |  |
| [OSS Planet Finland](https://mirror.eu.ossplanet.net) | [![台湾](https://flagsapi.com/TW/shiny/32.png)](https://www.openstreetmap.org/search?lat=60.1699&lon=24.9384) | :white_check_mark: |  |  |  |
| [Hostiko](https://mirror.hostiko.network) | [![乌克兰](https://flagsapi.com/UA/shiny/32.png)](https://www.openstreetmap.org/search?lat=50.4547&lon=30.5238) | :white_check_mark: | :white_check_mark: |  |  |
| [OSS Planet Taipei](https://mirror.ossplanet.net) | [![台湾](https://flagsapi.com/TW/shiny/32.png)](https://www.openstreetmap.org/search?lat=24.0&lon=121.0) | :white_check_mark: |  |  |  |
| [SJTU](https://mirror.sjtu.edu.cn) | [![中国](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=34.7732&lon=113.722) | :white_check_mark: |  |  |  |
| [Digital Streaming Co.](https://mirror.twds.com.tw) | [![台湾](https://flagsapi.com/TW/shiny/32.png)](https://www.openstreetmap.org/search?lat=25.0382&lon=121.5636) | :white_check_mark: | :white_check_mark: |  |  |
| [VineHost.NET](https://mirror.vinehost.net/armbian) | [![英国](https://flagsapi.com/GB/shiny/32.png)](https://www.openstreetmap.org/search?lat=54.1448&lon=-0.1555) | :white_check_mark: | :white_check_mark: |  |  |
| [wt0816k](https://mirror.wt0816k.com) | [![日本](https://flagsapi.com/JP/shiny/32.png)](https://www.openstreetmap.org/search?lat=43.2203&lon=142.8635) | :white_check_mark: |  |  |  |
| [Yandex](https://mirror.yandex.ru/mirrors/armbian) | [![俄罗斯](https://flagsapi.com/RU/shiny/32.png)](https://www.openstreetmap.org/search?lat=55.7483&lon=37.6171) |  | :white_check_mark: | :white_check_mark: |  |
| [Alibaba Mirrors](https://mirrors.aliyun.com) | [![中国](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=34.7732&lon=113.722) | :white_check_mark: | :white_check_mark: |  |  |
| [BFSU](https://mirrors.bfsu.edu.cn) | [![中国](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=39.911&lon=116.395) | :white_check_mark: | :white_check_mark: |  |  |
| [c0urier.net](https://mirrors.c0urier.net) | [![丹麦](https://flagsapi.com/DK/shiny/32.png)](https://www.openstreetmap.org/search?lat=56.0656&lon=12.2851) | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
| [CSTCloud](https://mirrors.cstcloud.cn) | [![中国](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=39.9075&lon=116.3971) | :white_check_mark: | :white_check_mark: |  |  |
| [dotsrc.org](https://mirrors.dotsrc.org) | [![丹麦](https://flagsapi.com/DK/shiny/32.png)](https://www.openstreetmap.org/search?lat=55.6802&lon=12.5892) | :white_check_mark: | :white_check_mark: |  |  |
| [Lahansons](https://mirrors.lahansons.com) | [![美国](https://flagsapi.com/US/shiny/32.png)](https://www.openstreetmap.org/search?lat=37.7757&lon=-122.3952) | :white_check_mark: | :white_check_mark: |  |  |
| [Nanjing University](https://mirrors.nju.edu.cn) | [![中国](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=34.7732&lon=113.722) | :white_check_mark: | :white_check_mark: |  |  |
| [Qilu University of Technology](https://mirrors.qlu.edu.cn) | [![中国](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=39.9075&lon=116.3971) | :white_check_mark: |  |  |  |
| [Shandong University](https://mirrors.sdu.edu.cn) | [![中国](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=32.0617&lon=118.778) | :white_check_mark: |  |  |  |
| [Shanghai Tech University](https://mirrors.shanghaitech.edu.cn) | [![中国](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=34.7732&lon=113.722) | :white_check_mark: | :white_check_mark: |  |  |
| [SUSTech](https://mirrors.sustech.edu.cn) | [![中国](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=22.2767&lon=113.5788) | :white_check_mark: |  |  |  |
| [Tsinghua University](https://mirrors.tuna.tsinghua.edu.cn) | [![中国](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=34.7732&lon=113.722) | :white_check_mark: | :white_check_mark: |  |  |
| [USTC](https://mirrors.ustc.edu.cn) | [![中国](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=34.7732&lon=113.722) | :white_check_mark: | :white_check_mark: |  |  |
| [Zhejiang University](https://mirrors.zju.edu.cn) | [![中国](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=39.9075&lon=116.3971) | :white_check_mark: |  |  |  |
| [Netcup Germany](https://netcup-01.armbian.com) | [![德国](https://flagsapi.com/DE/shiny/32.png)](https://www.openstreetmap.org/search?lat=49.4478&lon=11.0683) | :white_check_mark: | :white_check_mark: |  |  |
| [Netcup Germany](https://netcup-02.armbian.com) | [![德国](https://flagsapi.com/DE/shiny/32.png)](https://www.openstreetmap.org/search?lat=49.4478&lon=11.0683) | :white_check_mark: |  |  |  |
| [Netcup Germany](https://netcup-03.armbian.com) | [![德国](https://flagsapi.com/DE/shiny/32.png)](https://www.openstreetmap.org/search?lat=49.4478&lon=11.0683) | :white_check_mark: | :white_check_mark: |  |  |
| [SBC mirror Poland](https://pl.sbcmirror.org) | [![波兰](https://flagsapi.com/PL/shiny/32.png)](https://www.openstreetmap.org/search?lat=52.2297&lon=21.0122) | :white_check_mark: | :white_check_mark: |  |  |
| [SBC mirror Sweden](https://se.sbcmirror.org) | [![瑞典](https://flagsapi.com/SE/shiny/32.png)](https://www.openstreetmap.org/search?lat=59.3293&lon=18.0686) | :white_check_mark: | :white_check_mark: |  |  |
| [SBC mirror Singapore](https://sg.sbcmirror.org) | [![新加坡](https://flagsapi.com/SG/shiny/32.png)](https://www.openstreetmap.org/search?lat=1.3673&lon=103.8014) | :white_check_mark: | :white_check_mark: |  |  |
| [Armbian St. Petersburg](https://stpete-mirror.armbian.com) | [![俄罗斯](https://flagsapi.com/RU/shiny/32.png)](https://www.openstreetmap.org/search?lat=59.9417&lon=30.3096) | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
| [Armbian France](https://xogium.performanceservers.nl) | [![法国](https://flagsapi.com/FR/shiny/32.png)](https://www.openstreetmap.org/search?lat=48.5144&lon=-2.768) | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
<!-- mirrors:end -->

## 工作原理 { #how-it-works }

![Armbian 镜像站系统](../images/armbian-mirror-system.png)

1. **发起请求**。用户通过标准 URL（例如 `https://dl.armbian.com`）下载镜像或软件包。
2. **选择镜像站**。重定向服务根据用户位置、镜像站的状态和负载，以及该站是否有请求的文件来选择最合适的镜像站。
3. **重定向**。用户被直接转到选中的镜像站。
4. **下载文件**。由该镜像站直接提供文件，提高下载速度并减轻核心基础设施的负载。

这一流程实现了多台服务器间的**负载均衡**，可利用附近的镜像站**加快下载**，并提供**冗余**。镜像站不可用时，重定向服务会自动绕过它。

## 提供镜像服务 { #host-a-mirror }

想帮助 Armbian 分发下载文件？请参阅[**运行镜像站**](/contribute/run-a-mirror/)，了解要求、`rsync` 同步命令和服务器注册流程。
