## 它做什么？

- 为低资源硬件构建自定义**内核**、**镜像**或基于 Debian 的 Linux **发行版**，
- 包括文件系统生成、低级控制软件、内核镜像和**引导加载程序**编译，
- 通过在不同平台之间保持系统标准，提供**一致的用户体验**。

``` mermaid
graph LR
  A[./compile.sh] --> B{更改<br>内核<br>配置};
  B ---> |yes| C["HW"];
  B ---> |no| C["HW"];
  C ---> |分支| D["legacy<br>vendor<br>current<br>edge"];
  D --> |基础| E["Debian<br>Ubuntu"];
  E ---> |类型| F["CLI"];
  F ---> |类型| G["Server"];
  F ---> |类型| H["Minimal"];
  E ---> I["Desktop"];
  I ---> K["XFCE"];
  I ---> L["Gnome"];
  I ---> M["Cinammon"];
  I ---> N["KDE Neon"];
```

## 主要优势

- 具有交互式图形界面的简单性。
- 生成广泛认可和维护良好的用户空间
- 复杂操作的快速学习曲线

查看与其他领先行业标准构建软件相比的其他相似性、优势和劣势。

功能 | Armbian | Yocto | Buildroot |
|:--|:--|:--|:--|
| 目标 | 通用 | 嵌入式 | 嵌入式 / IOT |
| U-boot 和内核 | 从源代码编译 | 从源代码编译 | 从源代码编译 |
| 板卡支持维护 &nbsp; | 完整 | 外部 | 外部 |
| 根文件系统 | 基于 Debian 或 Ubuntu| 自定义 | 自定义 |
| 包管理器 | APT | 任何 | 无 |
| 可配置性 | 有限 | 大 | 大 |
| Initramfs 支持 | 是 | 是 | 是 |
| 入门 | 快速 | 非常慢 | 慢 |
| 交叉编译 | 是 | 是 | 是 |

## 框架结构

```text
├── cache                                工作 / 缓存目录
│   ├── aptcache                         软件包
│   ├── ccache                           C/C++ 编译器
│   ├── docker                           Docker 最后拉取
│   ├── git-bare                         最小 Git
│   ├── git-bundles                      完整 Git
│   ├── initrd                           内存盘
│   ├── memoize                          Git 状态
│   ├── patch                            内核驱动程序补丁
│   ├── pip                              Python
│   ├── rootfs                           压缩的用户空间
│   ├── sources                          内核、u-boot 和其他源代码
│   ├── tools                            其他工具，如 ORAS
│   └── utility
├── config                               软件包仓库配置
│   ├── targets.conf                     板卡构建目标配置
│   ├── boards                           板卡配置
│   ├── bootenv                          每个系列的初始引导加载程序环境
│   ├── bootscripts                      每个系列的初始引导加载程序脚本
│   ├── cli                              每个发行版的 CLI 软件包配置
│   ├── desktop                          每个发行版的桌面软件包配置
│   ├── distributions                    发行版设置
│   ├── kernel                           每个系列的内核构建配置
│   ├── sources                          内核和 u-boot 源代码位置和脚本
│   ├── templates                        用户配置模板，用于填充 userpatches
│   └── torrents                         外部编译器和 rootfs 缓存种子
├── extensions                           使用特定功能扩展构建系统
├── lib                                  主要构建框架库
│   ├── functions
│   │   ├── artifacts
│   │   ├── bsp
│   │   ├── cli
│   │   ├── compilation
│   │   ├── configuration
│   │   ├── general
│   │   ├── host
│   │   ├── image
│   │   ├── logging
│   │   ├── main
│   │   └── rootfs
│   └── tools
├── output                               构建产物
│   └── deb                               Deb 软件包
│   └── images                           可启动镜像 - RAW 或压缩
│   └── debug                            补丁和构建日志
│   └── config                           内核配置导出位置
│   └── patch                            创建的补丁位置
├── packages                             支持脚本、二进制 blob、软件包
│   ├── blobs                            壁纸、各种配置、闭源引导加载程序
│   ├── bsp-cli                          自动添加到 armbian-bsp-cli 软件包
│   ├── bsp-desktop                      自动添加到 armbian-bsp-desktopo 软件包
│   ├── bsp                              用于 rootfs 的脚本和配置覆盖
│   └── extras-buildpkgs                 可选的编译和打包引擎
├── patch                                 补丁集合
│   ├── atf                              ARM 可信固件
│   ├── kernel                           Linux 内核补丁
|   |   └── family-branch                每个内核系列和分支
│   ├── misc                             Linux 内核打包补丁
│   └── u-boot                           通用引导加载程序补丁
|       ├── u-boot-board                 针对特定板卡
|       └── u-boot-family                针对整个内核系列
├── tools                                用于处理内核补丁和配置的工具
└── userpatches                          用户：配置补丁区域
    ├── config-example.conf              用户：示例用户配置文件
    ├── customize-image.sh               用户：脚本将在关闭镜像之前执行
    ├── atf                              用户：ARM 可信固件
    ├── extensions                       用户：使用特定功能扩展构建系统
    ├── kernel                           用户：每个内核系列的 Linux 内核
    ├── misc                             用户：各种
    └── u-boot                            用户：通用引导加载程序补丁
```
