---
seo_title: "Armbian kernel-rust 扩展：构建 Rust 内核模块"
description: "在 Armbian 内核中启用 CONFIG_RUST，并使用固定版本的 rustup 工具链编译 Rust 内核模块。"
---

# 扩展：kernel-rust { #extension-kernel-rust }

Linux 内核从 6.1 开始逐步增加 Rust 支持，越来越多的子系统和驱动采用 Rust 与传统 C 代码共同实现。部分面向 Armbian 板型的驱动也可能依赖这项能力。构建时启用 `CONFIG_RUST` 即可支持相应代码。

未启用此扩展时，Armbian 内核不会安装 Rust 工具链，`CONFIG_RUST` 也不会出现在 menuconfig 中。扩展通过 `rustup` 安装固定版本的工具链，自动启用 `CONFIG_RUST` 并设置所需的构建参数，使 Rust 模块可以与 C 代码一同编译。工具链版本及其他设置可通过[参数](#parameters)调整。

## 为什么使用 rustup？ { #why-rustup-instead-of-distro-packages }

发行版中的 Rust 软件包目前未必能满足较新内核的全部依赖。把发行版软件包和外部组件混用容易发生兼容性问题。扩展通过 `rustup` 独立下载完整的工具链，并固定其版本。

当构建环境所用的发行版可以完整提供新内核所需的 Rust 组件后，Armbian 可能改用发行版软件包。

## 快速开始 { #quick-start }

```bash
./compile.sh BOARD=<board> BRANCH=<branch> ENABLE_EXTENSIONS="kernel-rust"
```

在 menuconfig 中显示 Rust 选项：

```bash
./compile.sh kernel-config BOARD=<board> BRANCH=<branch> ENABLE_EXTENSIONS="kernel-rust"
```

要在用户配置文件中持续启用：

```bash
enable_extension "kernel-rust"
```

## 要求 { #requirements }

- **内核版本**：6.12 或更新。最低 rustc 版本因内核版本而异，参见 [Rust for Linux 版本策略](https://rust-for-linux.com/rust-version-policy)。
- **主机软件包**：`libclang-dev`，由扩展自动安装。
- **构建主机架构**：x86_64、aarch64 或 riscv64。
- 首次使用需要联网，以下载 rustup-init 和工具链组件。

## 参数 { #parameters }

| 变量 | 默认值 | 说明 |
|---|---|---|
| **`RUST_VERSION`** | `1.85.0` | 通过 rustup 安装的 rustc 版本。 |
| **`BINDGEN_VERSION`** | `0.71.1` | 通过 Cargo 安装的 `bindgen-cli` 版本。 |
| **`RUST_KERNEL_SAMPLES`** | `no` | 设为 `yes` 可将示例 `rust_minimal`、`rust_print` 和 `rust_driver_faux` 构建为可加载模块，用于检查工具链能否正常工作。 |
| **`RUST_EXTRA_COMPONENTS`** | 空数组 | 要安装的额外 rustup 组件，例如 `clippy` 或 `llvm-tools`。 |
| **`RUST_EXTRA_CARGO_CRATES`** | 空数组 | 要安装的额外 Cargo crate，接受 `name` 或 `name@version`。 |

## 工具链缓存 { #toolchain-cache }

工具链安装到 `${SRC}/cache/tools/rustup/`，可跨构建复用。缓存按下列输入的哈希区分：

- `RUST_VERSION`
- `BINDGEN_VERSION`
- 构建主机架构
- `RUST_EXTRA_COMPONENTS`
- `RUST_EXTRA_CARGO_CRATES`

任一输入变化都会使缓存失效，下一次构建会重新安装完整工具链。缓存目录中的标记文件为 `.marker-<hash>`。

## 通过其他扩展补充依赖 { #extensibility }

其他扩展可以在工具链安装前请求额外组件或 Cargo crate：

```bash
# In your extension file:
RUST_EXTRA_COMPONENTS+=("clippy" "llvm-tools")
RUST_EXTRA_CARGO_CRATES+=("mdbook" "cargo-deb@2.11.0")
```

## 内核产物版本 { #kernel-artifact-versioning }

扩展会把 `RUST_VERSION|BINDGEN_VERSION` 的短哈希加入内核产物的版本字符串（键为 `_R`，例如 `rust1a2b`）。这样即使内核源码没有变化，调整工具链版本也会重新构建内核。

## 实现说明 { #implementation-notes }

### env -i 隔离 { #env-i-isolation }

内核构建在 `env -i` 下运行，这会清空环境变量。扩展直接把 Rust 工具路径作为 make 参数（`RUSTC=`、`RUSTFMT=`、`BINDGEN=`）传入，并通过 make 的环境数组设置 `RUST_LIB_SRC`。构建使用工具链 sysroot 下的实际路径，而非 rustup 代理程序，因此无需在清空后的环境中提供 `RUSTUP_HOME`。

### ccache 与 Rust { #ccache-and-rust }

ccache 不支持 rustc，上游从 2019 年起未安排支持。内核构建系统没有 `RUSTC_WRAPPER` 机制，Rust 代码不会使用 ccache。启用此扩展后，ccache 仍可缓存 C 与汇编代码的编译结果。

## 参考资料 { #references }

- [Linux 内核 Rust 快速入门](https://docs.kernel.org/rust/quick-start.html)
- [Rust for Linux 版本策略](https://rust-for-linux.com/rust-version-policy)
- [rustup 安装指南](https://rust-lang.github.io/rustup/installation/index.html)
