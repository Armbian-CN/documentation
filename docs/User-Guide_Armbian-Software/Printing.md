---
comments: true
---

# 用于打印和 3D 打印的工具

## OctoPrint


OctoPrint 基于 Web 的 3D 打印机管理工具


<!--- section image START from tools/include/images/OCT001.png --->
[![OctoPrint](/images/OCT001.png)](#)
<!--- section image STOP from tools/include/images/OCT001.png --->


<!--- header START from tools/include/markdown/OCT001-header.md --->
OctoPrint 是一个开源的 3D 打印机控制器应用程序，为连接的打印机提供 Web 界面。它显示打印机状态和关键参数，并允许用户安排打印并远程控制打印机。
<!--- header STOP from tools/include/markdown/OCT001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/OCT001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/OCT001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://transmissionbt.com/)  

~~~ custombash
armbian-config --cmd OCT001
~~~


<!--- footer START from tools/include/markdown/OCT001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **7981** 访问：

    - URL: `https://<your.IP>:7981`

=== "目录"

    - 安装目录：`/armbian/octoprint`

=== "查看日志"

    ```sh
    docker logs -f octoprint
    ```

<!--- footer STOP from tools/include/markdown/OCT001-footer.md --->


~~~ bash title="移除 OctoPrint:"
armbian-config --cmd OCT002
~~~


~~~ bash title="清除 OctoPrint 及数据文件夹:"
armbian-config --cmd OCT003
~~~


