---
seo_title: "向 armbian-config 添加软件：编写安装模块"
description: "了解如何向 armbian-config 添加软件，包括手动测试安装、克隆 configng 仓库、设计 JSON 菜单，以及编写安装和卸载模块。"
---

# 向 armbian-config 添加软件 { #adding-software-title-to-armbian-config }

## 开发步骤 { #tinkering }

### 手动安装 { #manual-install }

先尝试手动安装应用。确认它能在 Debian 或 Ubuntu 上运行后再继续。本例使用 `test`。

### 克隆仓库 { #clone-repository }

~~~bash
git clone https://github.com/armbian/configng
~~~

### 设计菜单 { #design-menu }

先确定菜单要提供哪些命令。安装应用通常需要 `install` 和 `uninstall` 两个命令。armbian-config 将菜单存放在 JSON 文件中，请选择对应的文件。
本例将菜单项放在 `Software -> Management` 下。

``` yaml title="File location: tools/json/config.software.json"
{
    "id": "MAN005",
    "description": "Webmin web-based management tool",
    "short": "Webmin",
    "module": "module_webmin",
    "command": [
        "see_menu module_webmin"
    ],
    "status": "Stable",
    "author": "@Tearran",
    "condition": ""
}
```

| 字段名称 | 用途 | 说明 |
| :---------------------- | :-------------- | :----------- |
| `id` | 唯一标识符 | 选用较大的未使用编号。复用已有编号会导致应用无法运行 |
| `description` | 菜单描述 | 在菜单中显示的文字 |
| `short` | 文档菜单描述 | 生成文档时覆盖 `description` |
| `module` | 将 JSON 条目关联到模块 | 用于生成文档，从 `module_options` 中读取信息 |
| `prompt` | 确认提示 | 部分功能必须先确认才能继续 |
| `command` | 执行函数 | 选择并确认后运行的命令（可选） |
| `status` | `Stable\|Disabled` | 控制功能是否在菜单中向用户显示 |
| `author` | GitHub 用户名 | 此功能的开发者或维护者 |
| `condition` | 显示条件 | 控制在什么条件下显示此菜单项 |


!!! note

    注意 JSON 结构。空格或逗号位置有误时，拉取请求中的 JSON 校验可能失败。

### 模块代码 { #module-code }

每个模块函数单独存放在一个文件中，按文件命名约定放入相应目录。

``` bash title="Folder location: tools/modules"
docs
functions
network
runtime
software
system
```

``` bash title="File location: tools/template/module_software_template.sh"

declare -A module_options
module_options+=(
	["module_template,author"]="@armbian"
	["module_template,feature"]="module_template"
	["module_template,example"]="install remove help"
	["module_template,desc"]="Example module unattended interface."
	["module_template,status"]="review"
)

function module_template() {
	local title="test"
	local condition=$(which "$title" 2>/dev/null)

	# Convert the example string to an array
	local commands
	IFS=' ' read -r -a commands <<< "${module_options["module_template,example"]}"

	case "$1" in
		"${commands[0]}")
		echo "Installing $title..."
		# Installation logic here
		;;
		"${commands[1]}")
		echo "Removing $title..."
		# Removal logic here
		;;
		"${commands[2]}")
			echo -e "\nUsage: ${module_options["module_template,feature"]} <command>"
			echo -e "Commands:  ${module_options["module_template,example"]}"
			echo "Available commands:"
			echo -e "\tinstall\t- Install $title."
			echo -e "\tremove\t- Remove $title."
			echo
		;;
		*)
		${module_options["module_template,feature"]} ${commands[2]}
		;;
	esac
	}

# uncomment to test the module
#module_template "$1"

```

!!! note

    请遵循[代码风格配置](https://github.com/armbian/configng/blob/main/.editorconfig)。现代 IDE 通常可以自动应用该配置。

### 手动测试 { #manual-testing }

每次修改 JSON 或模块结构后，都要将 JSON 片段合并到主 JSON 文件。运行以下命令。

~~~ python
tools/config-assemble.sh -p
~~~

此工具需要 Python。

~~~ bash
sudo bin/armbian-config --cmd
~~~

### 单元测试 { #unit-tests }

单元测试可选，但强烈建议至少覆盖安装功能。CI 会在提交拉取请求、向主分支推送更改时以及每天定时测试此功能，使用最新的 Debian 和 Ubuntu 镜像。
单元测试的结构如下。

以功能 ID（唯一标识符）命名配置文件，例如 `CON004.conf`。

``` bash title="File location: tests/CON004.conf"
ENABLED=true
RELEASE="bookworm:jammy:noble"
CONDITION="test=\$(docker container ls -a |  grep portainer )"
```
请添加能验证功能是否正常的测试条件。测试成功时返回 0，失败时返回 1。

| 变量 | 用途 | 说明 |
| :---------------------- | :-------------- | :-------------- |
| ENABLED | false / true | 是否启用测试 |
| PREINSTALL | 要执行的命令 | 用于准备此测试的依赖 |
| CONDITION | 主要验证条件 | 测试成功时必须返回 0 |
| RELEASE  | bookworm:jammy:noble" | 指定运行测试的发行版，留空则在所有发行版上运行 |

### 提交拉取请求 { #pull-request }

在本地验证方案可用并准备好单元测试后，提交拉取请求。调整代码和单元测试，直至拉取请求的各项检查通过。

示例

- <https://github.com/armbian/configng/pull/210>
- <https://github.com/armbian/configng/pull/230>
- <https://github.com/armbian/configng/pull/240>

## 文档 { #documentation }

拉取请求合并后会自动生成文档。若需要补充，可添加封面图、页首和页尾内容。可使用 Markdown 及 Material for MkDocs 提供的扩展，见 https://squidfunk.github.io/mkdocs-material/

### 封面图 { #cover-image }

确认代码运行正常后，准备 .png 或 .webp 格式的封面图。例如，将图片放到 `tools/include/images/CON004.webp`。

### 页首 { #header }

``` text title="Header: tools/include/markdown/CON004-header.md"
Portainer simplifies your Docker container management via Portainer web interface. It enables faster deploy of the applications and it gives real time visibility.
```

### 页尾 { #footer }

``` text title="Footer: tools/include/markdown/CON004-footer.md"

=== "Access to the web interface"

    The web interface is accessible via port **9002**:

    - URL = `http://<your.IP>:9002`
```
