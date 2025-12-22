# 向 Armbian config 添加软件标题

### 实验

#### 手动安装

首先尝试手动安装应用程序。如果它在 Debian 或 Ubuntu 上可以正常工作，则继续。在此示例中，我们将使用 `test`。

#### 克隆仓库

~~~
git clone https://github.com/armbian/configng
~~~

#### 设计菜单

预测您希望在菜单中使用的命令。对于安装应用程序，我们通常需要两个命令：`install` 和 `uninstall`。Armbian-config 将菜单存储在 JSON 文件中，因此您需要选择适当的文件。
这个我们将放在 `Software -> Management` 下。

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

| 字段名称 | 功能 | 说明 |
| :---------------------- | :-------------- | :----------- |
| `id` |  `唯一标识符` | 选择更高的数字。如果您选择已存在的，应用程序将无法运行 |
| `description` |  `菜单描述符` | 这将在菜单中显示 |
| `short` |  `文档菜单描述符` | 这将在文档渲染中覆盖描述 |
| `module` |  `将 JSON 条目与模块链接` | 用于文档生成 - 从 `module_options` 读取信息 |
| `prompt` |  `确认文本` | 某些功能在继续之前需要确认 |
| `command` |  `执行函数` | 在我们选择并同意后应该运行什么（可选） |
| `status` |  `Stable|Disabled` | 控制是否在菜单中向用户显示此功能 |
| `author` |  `GitHub 用户名` | 此功能的开发者或维护者 |
| `condition` |  `控制显示` | 在什么条件下我们显示此菜单项 |


!!! note

    注意 JSON 结构。如果空格或逗号放置错误，拉取请求中的 JSON 验证器将会失败。

#### 模块代码

将模块函数（每个函数放在自己的文件中）按照文件命名约定放置到以下文件夹之一：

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

    注意[编码风格结构](https://github.com/armbian/configng/blob/main/.editorconfig)。如果您使用现代 IDE，这将自动完成。 

#### 手动测试

每当您对 JSON 或模块结构进行更改时，请确保将 JSON 段合并到主 JSON 文件中。您可以使用以下命令执行此操作：
``` python
tools/config-assemble.sh -p
```
运行此工具需要 Python。

``` bash
sudo sudo bin/armbian-config --cmd
```

#### 单元测试

这部分是可选的，但强烈建议至少包含安装功能。我们的 CI 基础设施将在拉取请求时、一般代码更改（推送到主分支）时以及每天测试此功能。它将在最新的 Debian 和 Ubuntu 镜像上测试功能。
单元测试设计简单：

配置文件的名称是函数 id（唯一标识符）`CON004.conf`

``` bash title="File location: tests/CON004.conf"
ENABLED=true
RELEASE="bookworm:jammy:noble"
CONDITION="test=\$(docker container ls -a |  grep portainer )"
```
确保添加有意义的测试条件。测试成功时必须返回 0，失败时返回 1。

| 变量 | 功能 | 说明 |
| :---------------------- | :-------------- | :-------------- |
| ENABLED | false / true | 测试是否启用 |
| PREINSTALL | 要运行的命令 | 特定的测试依赖项 |
| CONDITION | 主要测试验证 | 测试成功必须返回 0 |
| RELEASE  | bookworm:jammy:noble" | 在特定版本上运行或留空以在所有版本上运行 |

#### 拉取请求

当您的解决方案在本地工作并且您准备好单元测试时，就可以提交拉取请求了。修复您的代码和单元测试，直到所有拉取请求检查都变为绿色。

Examples:

- <https://github.com/armbian/configng/pull/210>
- <https://github.com/armbian/configng/pull/230>
- <https://github.com/armbian/configng/pull/240>

### 文档

文档在您的拉取请求合并后自动生成。但由于自动生成的文档可能不够完善，您可以添加封面图片、页眉和页脚。您可以使用来自 https://squidfunk.github.io/mkdocs-material/ 的增强功能的 markdown 元素。

#### 封面图片

一旦代码完美运行，请寻找封面图片。它可以是 .png 或 .webp 格式。将图片放置到 `tools/include/images/CON004.webp`

#### 页眉

``` text title="Header: tools/include/markdown/CON004-header.md"
Portainer 通过 Portainer Web 界面简化了您的 Docker 容器管理。它能够更快地部署应用程序并提供实时可见性。
```

#### 页脚

``` text title="Footer: tools/include/markdown/CON004-footer.md"

=== "访问 Web 界面"

    Web 界面可通过端口 **9002** 访问：

    - URL = `http://<your.IP>:9002`
```
