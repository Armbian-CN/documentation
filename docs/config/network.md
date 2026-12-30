---
seo_title: "Armbian 网络设置：Wi-Fi 与静态 IP"
description: "使用 armbian-config 配置有线和无线网络，包括 Wi-Fi、静态 IP、DHCP 和网桥等高级设置。"
comments: true
---

# 有线与无线网络设置 { #fixed-and-wireless-network-settings }

## 基础配置 { #basic-setup }


基础网络配置


<!--- section image START from tools/include/images/BNS001.png --->
![基础配置](/images/BNS001.png)
<!--- section image STOP from tools/include/images/BNS001.png --->


<!--- header START from tools/include/markdown/BNS001-header.md --->
``` mermaid
graph LR
  A{Select interface} --> B[Configure];
  A{Select interface} --> C[Drop];
  C ---->A;
  B -->F[DHCP];
  B ---->G[Static];
  G ------>| MAC, IP, route, GW, DNS|H[Configured];
  F -->| MAC | H[Configured];
```

<!--- header STOP from tools/include/markdown/BNS001-header.md --->


~~~ bash title="基础配置"
armbian-config --cmd BNS001
~~~


<!--- footer START from tools/include/markdown/BNS001-footer.md --->
**选择接口**
选取需要配置的网络接口，例如：

- `eth0`：有线以太网。
- `wlan0`：无线连接。

如果选择**无线接口**：

- 程序会列出可用接入点（AP）。
- 选择所需的接入点，按提示输入密码。
- 开放网络的密码栏留空。

**配置 IP 地址**
选择以下一种方式：

- **DHCP（动态主机配置协议）**
  自动获取 IP 地址。

- **静态 IP**
  手动填写以下信息：
  - **MAC 地址（可选）**：如需覆盖接口原有的 MAC 地址，请在此填写。
  - **IP 地址**：使用 CIDR 格式，例如 `192.168.1.10/24`。
  - **路由**：默认为 `0.0.0.0/0`。
  - **网关**：通常填写路由器的 IP 地址，例如 `192.168.1.1`。
  - **DNS**：默认为 `9.9.9.9`，也可指定其他地址。

**应用配置**

- 检查并确认设置。
- 系统将应用配置。
- 配置完成后，检查网络连接是否正常。

如果遇到问题或需要手动配置，请参阅[手动网络配置指南](https://docs.armbian.com/user-guide/networking/)。

<!--- footer STOP from tools/include/markdown/BNS001-footer.md --->


~~~ bash title="移除备用 DHCP 配置"
armbian-config --cmd BNS002
~~~



## 查看配置 { #view-configuration }


查看网络配置


<!--- section image START from tools/include/images/VNS001.png --->
![查看配置](/images/VNS001.png)
<!--- section image STOP from tools/include/images/VNS001.png --->


<!--- header START from tools/include/markdown/VNS001-header.md --->
以 Netplan YAML 格式查看系统当前生效的网络配置，包括接口、IP 地址、网关和 DNS 服务器。使用 Netplan 管理网络时，可以用这项功能核对设置、排查问题或准备手动修改配置。

<!--- header STOP from tools/include/markdown/VNS001-header.md --->


~~~ bash title="查看配置"
armbian-config --cmd VNS001
~~~


## 高级配置 { #advanced }


高级网桥配置

#### 添加或更改 { #add-or-change }


添加或更改网络接口


<!--- header START from tools/include/markdown/NEA002-header.md --->
``` mermaid
graph LR
  A[Network] --> B[Add / Change interface];
  A[Network] --> O[Revert to defaults];
  A[Network] --> P[Show configuration];
  B ---->E[Wired];
  B ---->F[Wireless];
  E -->R[DHCP];
  E -->T[Static];
  E -->S[Spoof MAC];
  F -->X[Station];
  F -->W[Access point]; 
```

<!--- header STOP from tools/include/markdown/NEA002-header.md --->


~~~ bash title="添加或更改"
armbian-config --cmd NEA002
~~~


<!--- footer START from tools/include/markdown/NEA002-footer.md --->
=== "检查有线设备"

    网卡需要内核驱动支持，才能进行配置。

    运行以下命令检查：

    ```sh
    ip addr
    ```

    接口名称通常类似 `eth0`、`enp4s3` 或 `lan`。

=== "检查无线设备"

    无线网卡需要内核驱动支持，才能进行配置。

    运行以下命令检查：

    ```sh
    iw dev | awk '$1=="Interface"{print $2}'
    ```

    接口名称通常类似 `wlan0`、`wlo1` 或 `wlx12334c47dec3`。如果没有输出，内核可能不支持这块无线网卡或 USB 无线适配器。

<!--- footer STOP from tools/include/markdown/NEA002-footer.md --->


~~~ bash title="恢复 Armbian 默认配置"
armbian-config --cmd NEA003
~~~


~~~ bash title="显示配置"
armbian-config --cmd NEA004
~~~


~~~ bash title="显示当前状态"
armbian-config --cmd NEA005
~~~




