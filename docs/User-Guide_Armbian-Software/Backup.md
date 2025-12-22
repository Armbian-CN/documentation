---
comments: true
---

# 数据备份解决方案

## Duplicati


Duplicati 安装


<!--- section image START from tools/include/images/DPL001.png --->
[![Duplicati](/images/DPL001.png)](#)
<!--- section image STOP from tools/include/images/DPL001.png --->


<!--- header START from tools/include/markdown/DPL001-header.md --->
Duplicati 是一款多功能且安全的备份工具，适合所有人使用，包括：

- 需要简单可靠解决方案的备份系统新手用户。
- 希望完全控制加密备份和存储目标的高级用户。
- 需要在多个平台上进行自动化、加密备份的系统管理员。

Duplicati 提供强大的功能，如强 AES-256 加密、备份调度和灵活的存储支持（本地文件夹、NAS、云提供商如 Google Drive、Dropbox、S3 等）。  
通过其基于 Web 的界面，用户可以从任何浏览器轻松配置、监控和恢复备份。

得益于 Duplicati 的智能设计——通过标准协议和容器化部署工作——它可以无缝融入任何环境，从个人设置到企业基础设施。

<!--- header STOP from tools/include/markdown/DPL001-header.md --->

__Edit:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/DPL001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/DPL001-header.md)  
__Status:__ Stable  
__Architecture:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span>  
__Maintainer:__ @igorpecovnik  
__Documentation:__ [Link](https://prev-docs.duplicati.com/en/latest/)  

~~~ custombash
armbian-config --cmd DPL001
~~~


<!--- footer START from tools/include/markdown/DPL001-footer.md --->
=== "访问 Web 界面"

    Web 界面可通过端口 **8200** 访问：

    - URL: `http://<your.IP>:8200`

=== "目录"

    - 安装目录：`/armbian/duplicati`
    - 配置目录：`/armbian/duplicati/config`
    - 备份目标目录：`/armbian/duplicati/backups`

=== "查看日志"

    ```sh
    docker logs -f duplicati
    ```

<!--- footer STOP from tools/include/markdown/DPL001-footer.md --->


~~~ bash title="移除 Duplicati:"
armbian-config --cmd DPL002
~~~


~~~ bash title="清除 Duplicati 及数据文件夹:"
armbian-config --cmd DPL003
~~~


