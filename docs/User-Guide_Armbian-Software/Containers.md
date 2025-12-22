---
comments: true
---

# Docker 容器化和 KVM 虚拟机

## Docker


Docker 最小安装


<!--- section image START from tools/include/images/CON001.png --->
[![Docker](/images/CON001.png)](#)
<!--- section image STOP from tools/include/images/CON001.png --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/CON001-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/CON001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://docs.docker.com)  

~~~ custombash
armbian-config --cmd CON001
~~~


<!--- footer START from tools/include/markdown/CON001-footer.md --->
什么是 Docker？Docker 帮助开发人员在任何地方构建、共享、运行和验证应用程序——无需繁琐的环境配置或管理。

<!--- footer STOP from tools/include/markdown/CON001-footer.md --->


~~~ bash title="Docker 引擎:"
armbian-config --cmd CON002
~~~


~~~ bash title="移除 Docker:"
armbian-config --cmd CON003
~~~


~~~ bash title="清除 Docker 及所有镜像、容器和卷:"
armbian-config --cmd CON004
~~~





## Portainer


Portainer 容器管理平台


<!--- section image START from tools/include/images/POR001.png --->
[![Portainer](/images/POR001.png)](#)
<!--- section image STOP from tools/include/images/POR001.png --->


<!--- header START from tools/include/markdown/POR001-header.md --->
Portainer 通过 Portainer Web 界面简化您的 Docker 容器管理。它能够更快地部署应用程序，并提供实时可见性。

<!--- header STOP from tools/include/markdown/POR001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/POR001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/POR001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span>  
__Maintainer:__ @schwar3kat  
__Documentation:__ [Link](https://docs.portainer.io/)  

~~~ custombash
armbian-config --cmd POR001
~~~


<!--- footer START from tools/include/markdown/POR001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **9002** 访问：

    - URL = `http://<your.IP>:9002`

<!--- footer STOP from tools/include/markdown/POR001-footer.md --->


~~~ bash title="移除 Portainer:"
armbian-config --cmd POR002
~~~


~~~ bash title="清除 Portainer 及数据文件夹:"
armbian-config --cmd POR003
~~~


