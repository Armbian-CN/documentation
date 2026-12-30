---
seo_title: "Armbian compile.sh 构建命令"
description: "查阅 Armbian 构建框架的 compile.sh 命令，了解镜像构建和写入、容器管理、内核与补丁管理及开发板开发。"
---

# 构建命令 { #build-commands }

构建框架由 `compile.sh` 脚本驱动：

```bash
./compile.sh PARAM=value OTHER_PARAM=value [<configfile> ...] [<command>]
```

- 省略 `<command>` 时默认使用 `build`。其他可用命令见下方。
- 参数（`PARAM=value`，见[构建选项](/build-framework/switches/)）、配置文件名和命令可以按**任意顺序**提供。
- 框架**没有默认配置文件**。如果把设置保存在 `userpatches/config-<name>.conf`，需要在命令行显式选择该配置（`./compile.sh BOARD=... <name>`）。配置名不能与命令同名。

命令按用途分组：

| 页面 | 用途 |
|---|---|
| [基础命令](basic.md) | 准备构建主机，构建完整镜像、内核或引导加载程序，并通过交互式工具调整配置 |
| [高级命令](advanced.md) | 管理容器、写入镜像、创建或改写补丁、验证设备树，以及执行发布和信息查询 |
