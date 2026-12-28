# 更新日志

## 0.1.11.13

- 中科大 Debian 主源和安全更新源恢复使用 HTTPS。

## 0.1.10.12

- 中科大 APT 软件源改用 sed 更新 Trixie 的 deb822 配置，移除冗余的传统格式分支。

## 0.1.9.11

- 中科大 Debian 主源和安全更新源改用 HTTP，规避构建环境无法连接 HTTPS 软件源的问题。

## 0.1.8.10

- Debian 和 PyPI 软件源切换为中科大固定镜像，移除 APT mirror+ 镜像列表依赖。
- 修复 APT 配置的 Dockerfile 解析问题。
- 更新 Python 依赖，NumPy 和 OpenCV 使用支持 Python 3.15 的预编译包。

## 0.1.7.9

- 基础镜像升级为 Python 3.15 和 Debian Trixie。
- Debian 与 PyPI 软件源切换为教育网联合镜像，并自动选择适用的 APT 配置格式。
- 使用 BuildKit 缓存 APT 和 pip 下载内容，加快重复构建。

## 0.1.6.8

- 为全部配置项添加中英文名称和简短说明。
- 在配置页提供页面操作基础等待时间设置，支持 2–30 秒。
- 所有 Chromium 配置模式统一使用空白启动页，避免加载 DuckDuckGo 默认新标签页。
