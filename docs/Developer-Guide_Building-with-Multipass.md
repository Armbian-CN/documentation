# 使用 Multipass 构建

为了从头构建 Armbian 镜像，无论是用于开发目的还是在基础镜像之上[应用用户自定义](https://docs.armbian.com/Developer-Guide_User-Configurations/)，都需要构建环境。根据 Armbian 文档，Ubuntu 24.04 是[官方支持的](https://docs.armbian.com/Developer-Guide_Build-Preparation/)构建平台。

[Multipass](https://multipass.run/) 旨在快速、轻松地配置 Ubuntu VM。


### 创建 VM 并准备构建

Multipass 可用于 [macOS、Windows 和 Linux 平台](https://multipass.run/install)。

安装 multipass 后，可以使用单个命令配置一个 Jammy (22.04) 实例，具有 4 个 CPU、4GB RAM 和 25GB 空间：

```bash
multipass launch --cpus 4 --disk 25G --mem 4G --name jammy
```

### 克隆构建仓库

您可以直接在实例上运行命令来克隆构建仓库：

```bash
multipass exec jammy -- bash -c "git clone --depth 1 https://github.com/armbian/build" 
```

### 使用实例
然后您可以获取实例的 shell 并根据需要运行构建：

```bash
C:\> multipass shell armbian
Welcome to Ubuntu 22.04.1 LTS (GNU/Linux 5.4.0-48-generic x86_64)
Last login: Tue Jan 30 12:23:08 2024 from 172.22.111.1
# Let's get building!  
ubuntu@armbian:~$ cd build
ubuntu@armbian:~/build$ ./compile.sh BOARD=orangepizero ... etc
```

### 与实例共享数据

在主机和实例之间使用 Multipass 共享数据的推荐方法是命令：mount
```bash
multipass mount /my/dir jammy
multipass info jammy
```

挂载：         /my/dir => /my/dir

从这一点开始，/my/dir 将在实例内可用。
