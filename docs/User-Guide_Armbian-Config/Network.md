---
comments: true
---

# 固定和无线网络设置

## 基本设置


基本网络设置


<!--- section image START from tools/include/images/BNS001.png --->
[![基本设置](/images/BNS001.png)](#)
<!--- section image STOP from tools/include/images/BNS001.png --->


<!--- header START from tools/include/markdown/BNS001-header.md --->
``` mermaid
graph LR
  A{选择接口} --> B[配置];
  A{选择接口} --> C[删除];
  C ---->A;
  B -->F[DHCP];
  B ---->G[静态];
  G ------>| MAC, IP, 路由, 网关, DNS|H[已配置];
  F -->| MAC | H[已配置];
```

<!--- header STOP from tools/include/markdown/BNS001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/BNS001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/BNS001-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd BNS001
~~~


<!--- footer START from tools/include/markdown/BNS001-footer.md --->
**选择接口:**  
选择所需的网络接口，例如：

- `eth0` 用于有线以太网
- `wlan0` 用于无线连接

如果选择**无线接口**：

- 将显示可用接入点（AP）列表。
- 选择您首选的 AP，并在提示时输入密码。
- 对于开放网络，请将密码字段留空。

**IP 地址配置:**  
选择以下之一：

- **DHCP（动态主机配置协议）：**  
  自动分配 IP 地址。

- **静态 IP：**  
  手动输入以下详细信息：
  - **MAC 地址（可选）：** 如果要欺骗 MAC 地址，请指定。
  - **IP 地址：** 使用 CIDR 表示法（例如，`192.168.1.10/24`）。
  - **路由：** 默认为 `0.0.0.0/0`。
  - **网关：** 通常是路由器的 IP（例如，`192.168.1.1`）。
  - **DNS：** 默认为 `9.9.9.9`，但您可以指定另一个。

**完成配置：**  

- 检查并确认您的设置。
- 系统将应用配置。
- 然后您的网络连接应该完全建立。

如果您遇到问题或希望完全控制，请遵循[手动网络设置指南](https://docs.armbian.com/User-Guide_Networking/)。

<!--- footer STOP from tools/include/markdown/BNS001-footer.md --->


~~~ bash title="删除回退 DHCP 配置:"
armbian-config --cmd BNS002
~~~



## 查看配置


查看网络配置


<!--- section image START from tools/include/images/VNS001.png --->
[![查看配置](/images/VNS001.png)](#)
<!--- section image STOP from tools/include/images/VNS001.png --->


<!--- header START from tools/include/markdown/VNS001-header.md --->
查看网络配置允许您以 Netplan YAML 配置格式显示系统的活动网络设置。这以清晰、人类可读的格式显示接口、IP 地址、网关、DNS 服务器和其他网络详细信息。对于使用 Netplan 管理网络接口的系统，这对于验证、故障排除或手动编辑网络设置非常有用。

<!--- header STOP from tools/include/markdown/VNS001-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/VNS001-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/VNS001-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd VNS001
~~~


## 高级


高级桥接网络配置

__编辑:__ [footer](https://github.com/armbian/configng/new/main/tools/include/markdown/NEA001-footer.md) [header](https://github.com/armbian/configng/new/main/tools/include/markdown/NEA001-header.md)  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  
#### 添加或更改


添加 / 更改接口


<!--- header START from tools/include/markdown/NEA002-header.md --->
``` mermaid
graph LR
  A[网络] --> B[添加 / 更改接口];
  A[网络] --> O[恢复为默认值];
  A[网络] --> P[显示配置];
  B ---->E[有线];
  B ---->F[无线];
  E -->R[DHCP];
  E -->T[静态];
  E -->S[欺骗 MAC];
  F -->X[站点];
  F -->W[接入点]; 
```

<!--- header STOP from tools/include/markdown/NEA002-header.md --->

__编辑:__ [footer](https://github.com/armbian/configng/edit/main/tools/include/markdown/NEA002-footer.md) [header](https://github.com/armbian/configng/edit/main/tools/include/markdown/NEA002-header.md)  
__状态:__ 稳定  
__架构:__ <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">aarch64</span> <span style="background-color:#fff3bf; color:#7c4d00; padding:3px 6px; border-radius:4px; font-size:90%;">armhf</span> <span style="background-color:#f3d9fa; color:#6a1b9a; padding:3px 6px; border-radius:4px; font-size:90%;">riscv64</span>  
__维护者:__ @armbian  
__文档:__ [链接](https://forum.armbian.com/)  

~~~ custombash
armbian-config --cmd NEA002
~~~


<!--- footer START from tools/include/markdown/NEA002-footer.md --->
=== "有线设备检查"

    为了配置您的网络设备，它们需要被内核支持。

    要验证，请使用命令：

    ```sh
    ip addr
    ```

    通常是类似 eth0、enp4s3 或 lan 的名称。

=== "无线设备检查"

    为了配置您的无线网络设备，它们需要被内核支持。

    要验证，请使用命令：

    ```sh
    iw dev | awk '$1=="Interface"{print $2}'
    ```

    通常是类似 `wlan0`、`wlo1` 或 `wlx12334c47dec3` 的名称。如果您得到空白响应，这意味着您的 WiFi 设备/适配器不被内核支持。

<!--- footer STOP from tools/include/markdown/NEA002-footer.md --->


~~~ bash title="恢复为 Armbian 默认值:"
armbian-config --cmd NEA003
~~~


~~~ bash title="显示配置:"
armbian-config --cmd NEA004
~~~


~~~ bash title="显示活动状态:"
armbian-config --cmd NEA005
~~~


