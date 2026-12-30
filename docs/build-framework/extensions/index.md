---
seo_title: "Armbian 构建扩展框架与钩子"
description: "通过 Bash 钩子和扩展方法定制 Armbian 构建，了解相关术语、命名约定和示例。"
---

# 扩展 { #extensions }

> 可以在核心里新增 `prepare_bootloader` 钩子，再把 `u-boot` 重构为扩展。

扩展框架让板型和板型系列维护者、扩展作者以及用户可以为 Armbian 添加构建功能，同时保持核心代码的通用性。

框架用 Bash 编写，**根据函数命名约定运行**，提供跟踪与调试、错误控制、内联文档及基本的依赖解析。

### 术语 { #terminology }
- **核心**：构建系统的基础，包括 `lib/` 目录、`compile.sh` 等。
- **扩展**：独立的 Bash 源文件，以函数定义为主。扩展位于 `extensions/` 或 `userpatches/extensions/`，将来也可能独立存放。
- **扩展方法（钩子）**：核心通过 `call_extension_method()` 调用扩展的入口。框架会找到所有已启用的方法实现，排序后逐个调用。
    - Armbian 核心已在若干关键阶段设置钩子。
    - 随着需求明确，也会添加新的钩子。
- **扩展方法实现**：钩子触发时调用的函数。除了扩展文件，也可在板型、板型系列或用户配置中定义。

#### 示例 { #example }

##### 由核心调用扩展 { #core-calls-extensions }

Armbian 核心构建系统在 `lib/functions/main/start-end.sh` 中定义了名为 `run_after_build` 的扩展方法，也称为 `run_after_build` 钩子。

```bash
# in lib/functions/main/start-end.sh
call_extension_method "run_after_build" [...]
```


##### 实现扩展方法 { #extension-method-implementation }

下面是一个函数示例：

```bash
function run_after_build__say_congratulations() { 
  echo "Congrats, the build is finished!"
}
```

该函数是扩展方法 `run_after_build` 的一份实现，名为 `say_congratulations`。

##### 扩展文件 { #extension-file }

将上述函数存为 `userpatches/extensions/be-festive.sh`，就创建了名为 `be-festive` 的扩展。

##### 启用扩展 { #using-it }

在构建配置文件中调用 `enable_extension "be-festive"`，或在构建命令行传入 `ENABLE_EXTENSIONS=be-festive`，即可启用该扩展。


### 命名约定和执行顺序 { #naming-conventions-and-ordering }

扩展方法实现是一个 Bash 函数，其名称类似 `run_after_build__say_congratulations`，由三部分组成：

- `run_after_build` 是扩展方法的名称。
- `__` 是分隔符，必须恰好包含两个下划线。
- `say_congratulations` 是实现的名称，应保持唯一。

框架会将名称以 `run_after_build__` 开头的钩子函数组合成一个 `run_after_build()` 函数。

钩子函数按实现名称开头的数字排序。如果没有数字前缀，框架自动使用 `500_`。

因此，`run_after_build__do_this` 和 `run_after_build__500_do_this` 的顺序相同：

- 早于 `run_after_build__900_do_smth_else`。
- 晚于 `run_after_build__300_do_even_another_thing`。



### 扩展文件可以包含什么？ { #what-is-an-extension }

扩展是 Bash 源文件，只应包含：

- 函数定义：
    - 扩展方法实现，使用 `__` 分隔。
    - 为组织代码而定义的内部辅助函数。
- 在文件开头调用 `enable_extension "another-extension"`。
    - 这种依赖声明允许一个扩展启用另一个扩展。

除声明扩展依赖外，请把实际操作放在函数内，避免加载文件时就产生副作用。

官方扩展位于 `/extensions`，用户扩展位于 `/userpatches/extensions`。

可采用以下目录结构：

- `/extensions/our-ext.sh`：官方单文件扩展。
- `/userpatches/extensions/my-ext.sh`：用户单文件扩展。
- `/extensions/our-dir-ext/our-dir-ext.sh`：官方目录式扩展。
- `/userpatches/extensions/my-dir-ext/my-dir-ext.sh`：用户目录式扩展。

板型或板型系列配置等可以启用官方扩展。用户扩展由 userpatches 中的代码启用，或通过 `ENABLE_EXTENSIONS=my-ext,my-dir-ext` 传入。

#### 单文件扩展与目录式扩展 { #single-file-vs-directory-based }

两种形式的执行方式相同。目录式扩展还有以下特点：

- 框架会传入环境变量 `${EXTENSION_DIR}`。
- 因此可以把模板、配置或其他资源和扩展一起保存。
- 通过 `${EXTENSION_DIR}` 引用这些文件，可以更方便地迁移扩展和提交拉取请求。

### 常见问题 { #faq }

#### Armbian 随附了哪些扩展？ { #can-you-give-me-examples-of-some-extensions-shipped-in-armbian }

- [image-output-qcow2](https://github.com/armbian/build/blob/main/extensions/image-output-qcow2.sh)：生成可在虚拟机中试用的 qcow2 镜像。
- [uboot-btrfs](https://github.com/armbian/build/blob/main/extensions/uboot-btrfs.sh)：为 U-Boot 添加 Btrfs 支持。
- [watchdog](https://github.com/armbian/build/blob/main/extensions/watchdog.sh)：添加看门狗告警支持。

#### 可以实现哪些钩子？ { #which-hook-points-can-i-implement }

参见[扩展钩子](/build-framework/extensions/hooks/)。要查看当前源码树的钩子（包括 userpatches），请运行 [`./compile.sh show-extensions`](/build-framework/commands/advanced/#show-extensions)。附加 `SHOW_EXTENSIONS=docs` 会输出钩子文档。

#### 如何跳过某个钩子实现？ { #how-to-opt-out-of-a-specific-hook-function }

可在板型或板型系列配置中跳过某个扩展实现，通常是形如 `hook_name__individual_function` 的函数。方法如下：

```bash
extension_hook_opt_out "hook_name__individual_function"
```

跳过钩子不在官方支持范围内，板型或板型系列维护者应评估影响。最好拆分实现，只跳过目标板型无法执行的那一部分。
也可跳过原实现后，把函数复制到自己的配置中按需修改。仍建议优先拆分无法执行的部分。
