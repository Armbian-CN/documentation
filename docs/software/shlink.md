---
title: "Shlink"
seo_title: "在 Armbian 上安装 Shlink"
description: "在 Armbian 上安装和运行 Shlink。在自己的域名下生成和管理短链接。适用于 ARM64 和 x86 单板计算机。"
image: /images/SHL001.png
category: "WebHosting"
comments: true
---
# Shlink


<!--- section image START from tools/include/images/SHL001.png --->
![Shlink](/images/SHL001.png){ .app-logo }
<!--- section image STOP from tools/include/images/SHL001.png --->


:material-cpu-64-bit:{ title="架构" } <span style="background-color:#e0e0e0; color:#333333; padding:3px 6px; border-radius:4px; font-size:90%;">x86-64</span> <span style="background-color:#d3f9d8; color:#1b5e20; padding:3px 6px; border-radius:4px; font-size:90%;">arm64</span> · <span style="background-color:#ffffff; color:#039BE5; padding:3px 6px; border-radius:4px; font-size:90%;">🐳 Docker</span> · :material-book-open-variant:{ title="文档" } [文档](https://shlink.io/documentation/) · :material-lan-connect:{ title="访问端口" } `http://<your.IP>:8085`


<!--- header START from tools/include/markdown/SHL001-header.md --->
[Shlink](https://shlink.io) 是一款自托管短链接服务，可将长链接转换为自己域名下的短链接，支持自定义短链接标识、标签、有效期和二维码。
可通过 REST API、`shlink` 命令行或 [Shlink 网页客户端](https://app.shlink.io)管理链接。

<!--- header STOP from tools/include/markdown/SHL001-header.md --->


安装入口为 **[armbian-config](/config/) → Software → Web Hosting → Shlink**

请先[安装 Armbian 系统镜像](/software/#how-to-install-an-app)，再安装本应用。应用用法见[相关文档](https://shlink.io/documentation/)。

~~~ custombash title="通过命令行安装"
armbian-config --cmd SHL001
~~~


<!--- footer START from tools/include/markdown/SHL001-footer.md --->
=== "短链接域名"

    安装时会询问短链接要使用的域名，例如 `go.example.com`。

    - 域名未带端口时会使用 HTTPS。此时 Shlink 只监听 `127.0.0.1:8085`。可在其前面部署带证书的反向代理，例如 [SWAG](https://docs.armbian.com/software/swag/)。
    - 保留默认值 `<your.IP>:8085` 时，仅在局域网中使用 Shlink。
    - 无人值守安装时，在环境中设置域名。

    ```sh
    sudo SHLINK_DOMAIN=go.example.com armbian-config --api module_shlink install
    ```

=== "API 密钥"

    安装时会创建 API 密钥。可从配置文件读取。

    ```sh
    sudo grep INITIAL_API_KEY /armbian/shlink/shlink.env
    ```

    创建短链接时，通过 HTTPS 使用短链接域名。`http://<your.IP>:8085` 只适用于局域网安装。

    ```sh
    curl -X POST https://go.example.com/rest/v3/short-urls \
      -H "X-Api-Key: <key>" -H "Content-Type: application/json" \
      -d '{"longUrl": "https://docs.armbian.com/", "customSlug": "docs"}'
    ```

=== "命令行"

    ```sh
    docker exec -it shlink shlink short-url:create https://docs.armbian.com/
    docker exec -it shlink shlink short-url:list
    ```

=== "目录"

    - 配置和 API 密钥 `/armbian/shlink/shlink.env`
    - 数据目录 `/armbian/shlink/data/`

=== "查看日志"

    ```sh
    docker logs -f shlink
    ```

<!--- footer STOP from tools/include/markdown/SHL001-footer.md --->


**`armbian-config` 命令列表**

| 操作 | 命令 |
| --- | --- |
| 安装 | `armbian-config --api module_shlink install` |
| 移除 Shlink | `armbian-config --api module_shlink remove` |
| 彻底清除 Shlink及数据目录 | `armbian-config --api module_shlink purge` |
| 查看状态 | `armbian-config --api module_shlink status` |
| 查看帮助 | `armbian-config --api module_shlink help` |

---

_本应用归入 Armbian [网站托管](/software/web-hosting/) 分类。_
