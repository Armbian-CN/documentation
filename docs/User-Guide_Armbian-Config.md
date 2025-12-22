# Armbian Config

``` mermaid
flowchart LR
  A[armbian-config] -----> B["System"];
  A[armbian-config] -----> C["Network"];
  A[armbian-config] -----> D["Localisation"];
  A[armbian-config] -----> E["Software"];
  A[armbian-config] -----> F["Help"];
```

<img src="https://raw.githubusercontent.com/armbian/configng/main/share/icons/hicolor/scalable/configng-tux.svg">

用于配置开发板、调整服务和安装应用程序的实用程序。它默认随 Armbian 一起提供。

要启动 Armbian 配置实用程序，请使用以下命令：
~~~
armbian-config
~~~

## 添加新功能

请查看[说明](/Contribute/Armbian-config/)。

## 源代码

<https://github.com/armbian/configng>

## 在第三方 Linux OS 上安装

此工具专为与 Armbian Linux 配合使用而定制，但也在以下系统上进行了自动测试：

- Debian Bookworm
- Ubuntu Jammy
- Ubuntu Noble

理论上，它应该可以在任何基于 systemd APT 的 Linux 发行版上工作，例如：Linux Mint、Elementary OS、Kali Linux、MX Linux、Parrot OS、Proxmox、Raspberry Pi OS 等。

~~~
wget -qO - https://apt.armbian.com/armbian.key | gpg --dearmor | \
sudo tee /usr/share/keyrings/armbian.gpg > /dev/null
cat << EOF | sudo tee /etc/apt/sources.list.d/armbian-config.sources > /dev/null
Types: deb
URIs: https://github.armbian.com/configng
Suites: stable
Components: main
Signed-By: /usr/share/keyrings/armbian.gpg
EOF
sudo apt update
sudo apt -y install armbian-config
~~~
