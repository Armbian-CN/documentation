---
seo_title: "Armbian 成员存储空间：通过 SFTP 共享镜像"
description: "为 Armbian GitHub 组织成员提供的公共存储空间。通过 SFTP 上传测试镜像、软件包和自定义构建，并用下载链接分享。"
---

# 成员存储空间 { #member-storage }

GitHub 上 [Armbian 组织](https://github.com/armbian)的成员可使用 [storage.armbian.com](https://storage.armbian.com/) 提供的公共存储空间。它便于分享测试镜像、软件包和自定义构建，只需使用 SFTP，无需借助来源不可靠的云存储或下载服务。

## 使用要求 { #requirements }

- 你已加入 GitHub 上的 [Armbian 组织](https://github.com/armbian)。加入方式见[角色与相应权限](index.md#roles-and-what-they-unlock)。
- 你已[在 GitHub 账号中添加 SSH 密钥](https://github.com/settings/keys)。
  不接受 DSA 密钥。
- 你有支持 [SFTP](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) 的工具，例如 `sftp`、`scp` 或图形客户端。

## 连接方式 { #how-to-connect }

| 设置 | 值 |
| :------ | :---- |
| 主机 | `storage.armbian.com` |
| 端口 | `23` |
| 协议 | SFTP |
| 用户 | 你的 GitHub 用户名（**区分大小写**） |

认证使用 GitHub 账号中的 SSH 密钥。连接时请使用与之匹配的私钥。

```bash
sftp -i <path-to-private-key> -P 23 <GitHubUser>@storage.armbian.com
```

!!! warning "使用 23 端口"
    多次尝试连接 22 端口可能触发 fail2ban，导致连接被封锁。

下面是一个实际连接会话。

```console
$ sftp -i keys/evilolaf_github.key -P 23 EvilOlaf@storage.armbian.com
Enter passphrase for key 'keys/evilolaf_github.key':
Connected to storage.armbian.com.
sftp> cd EvilOlaf/
sftp> dir
10M   asdf
sftp>
```

在 `~/.ssh/config` 中添加主机条目，可以省去每次连接时输入选项的步骤。

```text
Host armbian-storage
    HostName storage.armbian.com
    Port 23
    User <GitHubUser>
    IdentityFile <path-to-private-key>
```

此后只需执行 `sftp armbian-storage`。

## 共享文件 { #sharing-files }

上传的文件存放在以你的 GitHub 用户名命名的目录中。任何人都可以通过以下地址浏览和下载其中的内容。

```text
https://storage.armbian.com/<GitHubUser>/
```

例如，上述会话中的文件可从 <https://storage.armbian.com/EvilOlaf/> 下载。可以分享整个目录的链接，也可以分享单个文件的链接。

!!! warning "上传的所有内容都公开可见"
    存储空间全部公开。请勿上传机密信息、密钥、凭据或其他不适合公开的内容。

## 其他说明 { #good-to-know }

- 所有用户共享的当前总配额为 5T。
- 加入组织后，创建存储账户最多可能需要 24 小时。
- 组织成员身份被撤销后，存储账户会自动锁定。
