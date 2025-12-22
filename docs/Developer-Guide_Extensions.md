# 扩展

> "我将创建一个 `prepare_bootloader` 钩子[在核心中]，这样我们就可以将 `u-boot` [重构为扩展]"

扩展框架允许板卡/系列开发人员、扩展作者和用户扩展 Armbian 构建系统，而不会用特定功能使核心过载。

这是一个简单的框架，用 Bash 编写，**基于函数命名约定工作**。它为核心和扩展提供跟踪和调试、（错误控制？）内联文档和非常简单的依赖解析。

### 术语
- "核心"是 `lib/` 目录中的所有内容加上 `compile.sh` 和其他一些内容。它是构建系统的支柱。
- "扩展"是一个单独的 Bash 源文件，仅包含函数。扩展位于 `extensions/` 或 `userpatches/extensions/` 目录中，但有一天也可能在单独的仓库中。
- "扩展方法"（也称为"钩子"）由核心用于调用扩展，通过 `call_extension_method()`。这将发现所有启用的扩展方法实现，对它们进行排序，并逐一调用它们。
    - Armbian 核心已经在战略位置有了相当多的这些。
    - 随着它们的识别，还会有更多。
- "扩展方法实现"是一个函数，当调用其扩展方法时将被调用。它可以在扩展中定义，也可以在板卡配置、系列配置、用户配置等中定义。

#### 示例

##### 核心调用扩展

Armbian 核心构建系统有一个名为 `run_after_build` 的扩展方法，也称为"`run_after_build` 钩子"。您可以在 `lib/main.sh` 的第 546 行左右找到它。

```bash
# 在 lib/main.sh:546
call_extension_method "run_after_build" [...]
```


##### 扩展方法实现

考虑以下函数：

```bash
function run_after_build__say_congratulations() { 
  echo "Congrats, the build is finished!"
}
```

这样的函数是扩展方法 `run_after_build` 的"扩展方法实现"，称为 `say_congratulations`。

##### 扩展文件

包含上述函数的文件 `userpatches/extensions/be-festive.sh` 是一个名为 `be-festive` 的"扩展"。

##### 使用它

构建系统的用户可以通过在其配置文件中添加对 `enable_extension "be-festive"` 的调用来启用该扩展，或者通过将 `ENABLE_EXTENSIONS=be-festive` 作为参数传递给构建。


### 命名约定和排序

扩展方法实现只是一个遵循模式 `run_after_build__say_congratulations` 的 Bash 函数，其中

- `run_after_build` 是扩展方法的名称。
- `__` 是标记/分隔符 -- 非常重要 -- 两个下划线，不是一个，不是三个。
- `say_congratulations` 是扩展方法实现的名称，应该是唯一的。

系统将"神奇地"组合一个 `run_after_build()` 函数，基于所有以 `run_after_build__` 开头的钩子函数。

钩子函数将按其数值排序；不以数字开头的钩子函数将自动获得 `500_` 前缀。

因此，示例 `run_after_build__do_this` 和 `run_after_build__500_do_this` 是等效的，并且将运行

- 早于 `run_after_build__900_do_smth_else`
- 晚于 `run_after_build__300_do_even_another_thing`



### 什么是_扩展_？

扩展是 Bash 源文件，**仅包含**：

- 函数定义：
    - 扩展方法实现定义（带 `__` 分隔符）
    - 其他内部函数（如果需要，用于结构和清晰度）
- 在文件顶部调用 `enable_extension "another-extension"`。
    - 这是一个非常简单的依赖系统，一个扩展可以启用另一个。

具体来说，**扩展文件不应包含函数外的任何代码** -- 它们在加载时应该什么都不做。

扩展可以是官方的 Armbian 片段，位于 `/extensions` 中，也可以是用户特定的
在 `/userpatches/extensions` 中。

扩展可以在以下任何文件/目录结构中实现：

- `/extensions/our-ext.sh` - 官方的单文件扩展。
- `/userpatches/extensions/my-ext.sh` - 用户特定的单文件扩展。
- `/extensions/our-dir-ext/our-dir-ext.sh` - 官方的基于目录的扩展。
- `/userpatches/extensions/my-dir-ext/my-dir-ext.sh` - 用户特定的基于目录的扩展。

官方扩展可以被板卡、系列包含等使用，而用户特定的扩展只能通过 userpatches 代码或通过 `ENABLE_EXTENSIONS=my-ext,my-dir-ext` 构建参数使用。

#### 单文件与基于目录

它们相同，除了：

- 基于目录的扩展将传递 `${EXTENSION_DIR}` 环境变量。
- 如果有其他文件/资产与该扩展一起属于，这很有用。例如模板文件、某些配置文件或与该扩展直接相关的其他静态资产。
- 使用基于目录的扩展和 `${EXTENSION_DIR}` 可以轻松移动和 PR 用户扩展。

### 常见问题

#### 您能给我一些 Armbian 附带的扩展示例吗？

- [image-output-qcow2](https://github.com/armbian/build/blob/main/extensions/image-output-qcow2.sh)：创建 qcow2 格式的镜像，适合在 VM 中测试运行。
- [uboot-btrfs](https://github.com/armbian/build/blob/main/extensions/uboot-btrfs.sh)：为 u-boot 添加 btrfs 支持
- [watchdog](https://github.com/armbian/build/blob/main/extensions/watchdog.sh)：添加看门狗警报支持

#### 如何选择退出特定的钩子函数？

任何使用扩展框架的函数[通常形式为 `hook_name__individual_function`]都可以在板卡或系列配置中跳过，通过

```bash
unset -f hook_name__individual_function
```

这样做由板卡/系列维护者自行承担风险，并且这样做是官方不支持的。考虑将函数拆分为多个部分，以便只跳过板卡/系列无法容忍的部分。
