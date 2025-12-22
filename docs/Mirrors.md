---
comments: true
---
# Armbian 镜像系统工作原理  

## 简介  
[Armbian 镜像系统](https://github.com/armbian/armbian-router)旨在高效分发文件，确保用户根据地理位置和服务器可用性获得最佳可用服务器。本文档概述了镜像系统的操作流程、镜像的技术规范以及如何贡献新服务器。

![armbian-mirror-explication](images/armbian-mirror-explication.png)

## 操作流程  

1. **用户请求**  
   - 用户使用标准 URL（例如 `https://dl.armbian.com`）从 Armbian 发起文件下载（系统镜像、软件包等）。  

2. **重定向服务器处理**  
   - 重定向服务器处理请求，并根据以下因素确定最佳可用镜像：  
     - 用户的地理位置  
     - 镜像服务器状态和负载  
     - 请求文件的可用性  

3. **镜像分配**  
   - 重定向服务器提供最适合镜像的直接 URL。  
   - 用户自动重定向到指定的服务器。  

4. **从分配的镜像下载**  
   - 用户直接从分配的镜像下载文件，优化速度并减少主基础设施的负载。  

## 镜像系统的优势  
- **负载均衡**：请求分布在多个服务器上，防止拥塞。  
- **更快的下载速度**：用户由最近的可用镜像提供服务。  
- **冗余和可靠性**：如果镜像不可用，重定向器自动分配替代方案。  

## 如何贡献镜像  
如果您想通过提供镜像为 Armbian 项目做出贡献，请按照以下步骤操作：  

### 1. 选择目标并设置 HTTP/HTTPS 主机名  
   - 镜像必须可通过 HTTP 访问，首选 HTTPS。  

### 2. 通过 `rsync` 设置同步  
   - 使用以下命令从官方仓库之一同步文件：  

   | 内容 | 命令 | 所需空间 |  
   |---------|---------|---------------:|  
   | 当前镜像 | `rsync -av rsync://rsync.armbian.com/dl` | 556G |  
   | 软件包 | `rsync -av rsync://rsync.armbian.com/apt` | 84G |  
   | 归档镜像 | `rsync -av rsync://rsync.armbian.com/archive` | 1.9T |  
   | 非常旧的镜像 | `rsync -av rsync://rsync.armbian.com/oldarchive` | 5.4T |  

   - 设置 cron 任务，每 **2-4 小时**同步一次。  

### 3. 告知我们您的镜像  
   - 配置服务器后，请通过[联系表单](https://www.armbian.com/contact/)联系我们，以便将其集成到官方重定向系统中。  

贡献镜像有助于改善 Armbian 的文件分发，确保全球社区获得更快、更可靠的下载。  



## 当前镜像

| Site | Time Zone | Flag | Speed  | Packages | Images | Archive | Rsync |
|:-----|:----------|------|-------:|:--------:|:------:|:-------:|:-----:|
| [Atomo&nbsp;Networks](https://armbian.atomonetworks.com) | Europe/Rome | [![null](https://flagsapi.com/IT/shiny/32.png)](https://www.openstreetmap.org/search?lat=38.157745&lon=13.195175) | 2500&nbsp;Mbps | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| [Auroradev&nbsp;Chicago](https://armbian.chi.auroradev.org) | America/Chicago | [![East coast](https://flagsapi.com/US/shiny/32.png)](https://www.openstreetmap.org/search?lat=41.881832&lon=-87.623177) | 1000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [Auroradev&nbsp;Las&nbsp;Vegas](https://armbian.lv.auroradev.org) | America/Los_Angeles | [![West coast](https://flagsapi.com/US/shiny/32.png)](https://www.openstreetmap.org/search?lat=36.18811&lon=-115.176468) | 10000&nbsp;Mbps | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| [Nardol](https://armbian.nardol.ovh) | Europe/Paris | [![France](https://flagsapi.com/FR/shiny/32.png)](https://www.openstreetmap.org/search?lat=48.8582&lon=2.3387) | 1000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [Systemonachip](https://armbian.systemonachip.net) | Europe/Vienna | [![Austria](https://flagsapi.com/AT/shiny/32.png)](https://www.openstreetmap.org/search?lat=48.3003&lon=16.3441) | 1000&nbsp;Mbps | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
| [Distrohub](https://distrohub.kyiv.ua) | Europe/Kiev | [![Ukraine](https://flagsapi.com/UA/shiny/32.png)](https://www.openstreetmap.org/search?lat=50.458&lon=30.5303) | 1000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  | :white_check_mark: |
| [SBC&nbsp;mirror&nbsp;Spain](https://es.sbcmirror.org) | Europe/Madrid | [![Spain](https://flagsapi.com/ES/shiny/32.png)](https://www.openstreetmap.org/search?lat=40.4163&lon=-3.6934) | 1000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [Hetzner&nbsp;Germany](https://fi.mirror.armbian.de) | Europe/Berlin | [![Germany](https://flagsapi.com/FI/shiny/32.png)](https://www.openstreetmap.org/search?lat=51.2993&lon=9.491) | 1000&nbsp;Mbps | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| [Imola](https://imola.armbian.com) | Europe/Ljubljana | [![Slovenia](https://flagsapi.com/SI/shiny/32.png)](https://www.openstreetmap.org/search?lat=46.081638&lon=14.526054) | 1000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [Kspace&nbsp;Estonia](https://k-space.ee.armbian.com) | Europe/Tallinn | [![Estonia](https://flagsapi.com/EE/shiny/32.png)](https://www.openstreetmap.org/search?lat=59.397987&lon=24.661898) | 10000&nbsp;Mbps | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
| [AARNet](https://mirror.aarnet.edu.au) | Australia/Sydney | [![Australia](https://flagsapi.com/AU/shiny/32.png)](https://www.openstreetmap.org/search?lat=null&lon=null) | 100000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [Albony](https://mirror.albony.in) | Asia/Kolkata | [![Dynamic](https://flagsapi.com/IN/shiny/32.png)](https://www.openstreetmap.org/search?lat=null&lon=null) | 1000&nbsp;Mbps | :white_check_mark: |  |  |  |
| [Macarne&nbsp;LLC](https://mirror.ams.macarne.com/armbian) | Europe/Amsterdam | [![Netherlands](https://flagsapi.com/US/shiny/32.png)](https://www.openstreetmap.org/search?lat=52.3785&lon=4.9) | 50000&nbsp;Mbps | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
| [Hostiko](https://mirror.hostiko.network) | Europe/Kiev | [![Ukraine](https://flagsapi.com/UA/shiny/32.png)](https://www.openstreetmap.org/search?lat=50.4547&lon=30.5238) | 20000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [ISCAS](https://mirror.iscas.ac.cn) | Asia/Shanghai | [![China](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=39.9075&lon=116.3971) | 10000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [OSS&nbsp;Planet](https://mirror.ossplanet.net) | Asia/Taipei | [![Taiwan](https://flagsapi.com/TW/shiny/32.png)](https://www.openstreetmap.org/search?lat=24.0&lon=121.0) | 1000&nbsp;Mbps | :white_check_mark: |  |  |  |
| [Digital&nbsp;Streaming&nbsp;Co.](https://mirror.twds.com.tw) | Asia/Taipei | [![Taiwan](https://flagsapi.com/TW/shiny/32.png)](https://www.openstreetmap.org/search?lat=25.0382&lon=121.5636) | 50000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [VineHost.NET](https://mirror.vinehost.net/armbian) | Europe/London | [![United Kingdom](https://flagsapi.com/US/shiny/32.png)](https://www.openstreetmap.org/search?lat=54.1448&lon=-0.1555) | 1000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [Yandex](https://mirror.yandex.ru/mirrors/armbian) | Europe/Moscow | [![Russia](https://flagsapi.com/US/shiny/32.png)](https://www.openstreetmap.org/search?lat=55.7483&lon=37.6171) | 10000&nbsp;Mbps |  | :white_check_mark: | :white_check_mark: |  |
| [Alibaba&nbsp;Mirrors](https://mirrors.aliyun.com) | Asia/Shanghai | [![China](https://flagsapi.com/US/shiny/32.png)](https://www.openstreetmap.org/search?lat=34.7732&lon=113.722) | 10000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [BFSU](https://mirrors.bfsu.edu.cn) | Asia/Shanghai | [![China](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=39.911&lon=116.395) | 10000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [c0urier.net](https://mirrors.c0urier.net) | Europe/Copenhagen | [![Denmark](https://flagsapi.com/DK/shiny/32.png)](https://www.openstreetmap.org/search?lat=56.0656&lon=12.2851) | 1000&nbsp;Mbps | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
| [CSTCloud](https://mirrors.cstcloud.cn) | Asia/Shanghai | [![China](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=39.9075&lon=116.3971) | 10000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [dotsrc.org](https://mirrors.dotsrc.org) | Europe/Copenhagen | [![Denmark](https://flagsapi.com/DK/shiny/32.png)](https://www.openstreetmap.org/search?lat=55.6802&lon=12.5892) | 20000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [Jevin&nbsp;Canders&nbsp;LLC](https://mirrors.jevincanders.net) | America/New_York | [![East coast](https://flagsapi.com/US/shiny/32.png)](https://www.openstreetmap.org/search?lat=42.8868&lon=-78.8787) | 10000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [Lahansons](https://mirrors.lahansons.com) | America/Los_Angeles | [![North America](https://flagsapi.com/US/shiny/32.png)](https://www.openstreetmap.org/search?lat=37.7757&lon=-122.3952) | 10000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [Nanjing&nbsp;University](https://mirrors.nju.edu.cn) | Asia/Shanghai | [![China](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=34.7732&lon=113.722) | 10000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [Shandong&nbsp;University](https://mirrors.sdu.edu.cn) | Asia/Shanghai | [![China](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=32.0617&lon=118.778) | 10000&nbsp;Mbps | :white_check_mark: |  |  |  |
| [Shanghai&nbsp;Tech&nbsp;University](https://mirrors.shanghaitech.edu.cn) | Asia/Shanghai | [![China](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=34.7732&lon=113.722) | 10000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [SUSTech](https://mirrors.sustech.edu.cn) | Asia/Shanghai | [![China](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=22.2767&lon=113.5788) | 10000&nbsp;Mbps | :white_check_mark: |  |  |  |
| [Tsinghua&nbsp;University](https://mirrors.tuna.tsinghua.edu.cn) | Asia/Shanghai | [![China](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=34.7732&lon=113.722) | 10000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [USTC](https://mirrors.ustc.edu.cn) | Asia/Shanghai | [![China](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=34.7732&lon=113.722) | 10000&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [Zhejiang&nbsp;University](https://mirrors.zju.edu.cn) | Asia/Shanghai | [![China](https://flagsapi.com/CN/shiny/32.png)](https://www.openstreetmap.org/search?lat=39.9075&lon=116.3971) | 500&nbsp;Mbps | :white_check_mark: |  |  |  |
| [Netcup&nbsp;Germany](https://netcup-01.armbian.com) | Europe/Berlin | [![Germany](https://flagsapi.com/DE/shiny/32.png)](https://www.openstreetmap.org/search?lat=49.4478&lon=11.0683) | 2500&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [Netcup&nbsp;Germany](https://netcup-02.armbian.com) | Europe/Berlin | [![Germany](https://flagsapi.com/DE/shiny/32.png)](https://www.openstreetmap.org/search?lat=49.4478&lon=11.0683) | 2500&nbsp;Mbps | :white_check_mark: |  |  |  |
| [Netcup&nbsp;Germany](https://netcup-03.armbian.com) | Europe/Berlin | [![Germany](https://flagsapi.com/DE/shiny/32.png)](https://www.openstreetmap.org/search?lat=49.4478&lon=11.0683) | 2500&nbsp;Mbps | :white_check_mark: | :white_check_mark: |  |  |
| [JetHome](https://stpete-mirror.armbian.com) | Europe/Moscow | [![Russia](https://flagsapi.com/RU/shiny/32.png)](https://www.openstreetmap.org/search?lat=59.9417&lon=30.3096) | 2000&nbsp;Mbps | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
| [Xogium](https://xogium.performanceservers.nl) | Europe/Paris | [![France](https://flagsapi.com/NL/shiny/32.png)](https://www.openstreetmap.org/search?lat=48.5144&lon=-2.768) | 500&nbsp;Mbps | :white_check_mark: | :white_check_mark: | :white_check_mark: |  |
