---
title: 选择 Armbian 镜像
description: "为开发板选择合适的 Armbian 镜像，了解 Debian、Ubuntu、精简版、服务器版、桌面版及各内核分支的区别。"
---
# 选择镜像 { #choosing-an-image }

如果你的硬件[受支持](../index.md#which-hardware-is-supported)，推荐使用 **[Armbian Imager](https://imager.armbian.com/)**，在同一工具中完成选择板型、下载镜像和写入。也可以从 [Armbian 下载页](https://www.armbian.com/download/)手动下载镜像，再用 Armbian Imager 写入。

<!-- TODO: add some information about using the user interface on the site -->


## Debian 或 Ubuntu { #debian-or-ubuntu }

如果没有特殊偏好或要求，建议使用基于 Ubuntu 的 Armbian 镜像。


## 精简版、服务器版或桌面版 { #minimal-server-or-desktop }

通常，每款开发板会提供以下类型的镜像：

- **精简版（Minimal）**：轻量的命令行环境，仅包含最基本的软件包，不提供图形界面。
- **服务器版（Server）**：预装常用工具，不提供图形界面。
- **桌面版（Desktop）**：提供完整的桌面环境。

受硬件限制，部分开发板只提供精简版。


## 内核分支：Vendor、Current、Edge 和 Legacy { #vendor-current-edge-or-legacy }

部分板型提供不同内核的镜像。各分支的硬件支持程度不同：

- **vendor** 使用厂商提供的内核，通常对该硬件的支持最好，但软件包版本可能较旧，通用修复也可能较少。 <!-- TODO: phrasing -->
- **current** 跟随近期的 [Linux 主线长期支持（LTS）内核](https://www.kernel.org/category/releases.html)，通常是首选。

当只有以下版本可用，或你希望参与测试时，再考虑这些镜像：

- **edge** 使用较新的内核，可能是开发版或最新稳定版，仅经过自动化测试，随时可能出现故障。建议仅由有经验的用户使用。
- **legacy** 使用较早的稳定内核。如果没有 `current` 可用，或它在你的设备上运行不佳，可以尝试这一分支。

内核支持程度仍取决于板型系列。遇到兼容性问题时，可以尝试使用其他内核的镜像，或通过 [armbian-config](../config/index.md) 切换内核。


## 滚动发布 { #rolling-releases }

<!-- TODO: this might be too much here; explanation could go into development docs, or appendix maybe?? -->

滚动发布适合希望尽快使用新软件包，并能自行处理更新故障的 Linux 用户。如果你需要稳定的生产环境，或刚开始使用 Armbian，请选用常规发布版。滚动发布的支持程度有限。

``` mermaid
graph LR
  A[Hardware] --> B{Armbian kernel};
  B -->|legacy| C["rolling release"];
  B -->|vendor| C["rolling release"];
  B -->|current| C["rolling release"];
  B -->|edge| C["rolling release"];
  B -->|legacy| X["point release"];
  B -->|vendor| X["point release"];
  B -->|current| X["point release"];
  B -->|edge| X["point release"];


  C ---->|minimal| E[Debian or Ubuntu];
  C ---->|server| F[Debian or Ubuntu];
  C ---->|desktop| G[Debian or Ubuntu];

  X ---->|minimal| E[Debian or Ubuntu];
  X ---->|server| F[Debian or Ubuntu];
  X ---->|desktop| G[Debian or Ubuntu];
```

!!! danger

    **请勿在生产环境中使用**滚动发布镜像或 `edge` 镜像。这些镜像用于测试，并便于向[开发者反馈问题](https://forum.armbian.com/forum/4-development/)。


## 下载与校验 { #download-and-verification }

选定镜像后，下载项由三个独立文件组成：

- **.xz**：压缩镜像。
- **.sha**：用于校验下载完整性（可选）。
- **.asc**：用于验证镜像签名（可选）。

下载后，建议检查压缩镜像的完整性和真实性。

!!! question "如何检查下载的完整性？"

    文件在下载过程中可能损坏，因此我们为每个镜像提供校验和。请将镜像的 SHA-256 哈希值与 `.sha` 文件中的值进行比对。

    Windows 用户可以下载 [QuickHash GUI](https://www.quickhash-gui.org/download/quickhash-v3-1-0-windows/)，按界面提示操作。Linux 或 macOS 上，如果已安装 `sha256sum`，请在压缩镜像与校验文件所在目录运行：

    ```sh
    sha256sum -c Armbian_25.2.1_Bananapicm4io_bookworm_current_6.12.13_minimal.img.xz.sha
    ```

    校验通过时，输出类似如下：

    ```sh
    Armbian_25.2.1_Bananapicm4io_bookworm_current_6.12.13_minimal.img.xz: OK
    ```

!!! question "如何验证镜像签名？"

    所有镜像都有数字签名。Linux 和 macOS 用户可能需要先安装 GnuPG。在 Debian 或 Ubuntu 上运行 `sudo apt-get install gnupg`，macOS 上运行 `brew install gnupg`。Windows 用户可以从 [GnuPG 下载页](https://gnupg.org/download/)安装。验证前需要导入镜像签名公钥，可从密钥服务器或 Armbian 的软件包仓库获取，通常只需导入一次：

    ```sh
    # download public keys either from a keyserver
    gpg --keyserver hkp://keyserver.ubuntu.com --recv-key DF00FAF1C577104B50BF1D0093D6889F9F0E78D5
    gpg --keyserver hkp://keyserver.ubuntu.com --recv-key 8CFA83D13EB2181EEF5843E41EB30FAF236099FE
    # or from the repository server
    wget -O- https://apt.armbian.com/armbian.key | gpg --import -
    ```

    运行以下命令验证签名：

    ```sh
    gpg --verify Armbian_25.2.1_Bananapicm4io_bookworm_current_6.12.13_minimal.img.xz.asc
    ```

    输出会因 GnuPG 版本而异。出现 `Good signature` 表示签名通过所用公钥的验证。如果同时出现公钥未受信任的警告，请先通过可信渠道核对完整的签名公钥指纹，再确认镜像来源。参见 [GnuPG 完整性检查指南](https://gnupg.org/download/integrity_check.html)。示例输出如下：

    ```sh
    gpg: Signature made Thu Feb 13 11:53:18 2025 CET
    gpg:                using RSA key DF00FAF1C577104B50BF1D0093D6889F9F0E78D5
    gpg: Good signature from "Igor Pecovnik <igor@++++++++++++.com>" [unknown]
    gpg:                 aka "Igor Pecovnik (Ljubljana, Slovenia) <igor.++++++++++++@gmail.com>" [unknown]
    gpg: WARNING: This key is not certified with a trusted signature!
    gpg:          There is no indication that the signature belongs to the owner.
    Primary key fingerprint: DF00 FAF1 C577 104B 50BF  1D00 93D6 889F 9F0E 78D5
    ```

    签名验证失败时，输出类似如下：

    ```sh
    gpg: Signature made Thu Feb 13 11:53:18 2025 CET
    gpg:                using RSA key DF00FAF1C577104B50BF1D0093D6889F9F0E78D5
    gpg: BAD signature from "Igor Pecovnik <igor@++++++++++++>" [unknown]
    ```

---

**上一篇：** [入门指南](index.md)

**下一篇：** [写入镜像](writing-the-image.md)

返回[入门指南](index.md)概览。
