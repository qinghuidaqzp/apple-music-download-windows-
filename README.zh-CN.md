# Apple Music Downloader Windows

[English](README.md) | [简体中文](README.zh-CN.md)

[![Windows Build](https://github.com/qinghuidaqzp/apple-music-download-windows-/actions/workflows/build-windows.yml/badge.svg)](https://github.com/qinghuidaqzp/apple-music-download-windows-/actions/workflows/build-windows.yml)
[![License](https://img.shields.io/github/license/qinghuidaqzp/apple-music-download-windows-)](https://github.com/qinghuidaqzp/apple-music-download-windows-/blob/main/LICENSE)

<p align="center">
  <img src="assets/macos/app-icon-1024.png" alt="Apple Music Downloader icon" width="180" />
</p>

这是一个面向 Windows 桌面使用的 Apple Music 下载器仓库，基于 [gamdl](https://github.com/glomatico/gamdl) 和 [Mrgu2/gu_music_downloader](https://github.com/Mrgu2/gu_music_downloader) 修改而来，重点是让它能在本地 Windows 电脑上直接运行。

## 这个仓库现在适合谁

- 想直接下载 Windows 可运行版本的用户
- 想在 Windows 上自己打包 `.exe` 的用户
- 想批量把 `m4a` 转成 `MP3` 或 `FLAC` 的用户
- 想继续在原项目基础上做 Windows 定制的开发者

## 目前已经完成的 Windows 适配

- Windows 桌面启动器已可直接运行
- 程序数据目录改为 `LOCALAPPDATA`
- 接入了 Windows 文件/文件夹选择器
- 增加了手动导入 `media-user-token` 的登录方案
- 增加了批量转换页面，可输出 `MP3` / `FLAC`
- 本地 Windows 打包流程已经验证通过

## 普通用户怎么用

### 直接下载可运行版本

1. 打开 [Releases](https://github.com/qinghuidaqzp/apple-music-download-windows-/releases)
2. 下载最新的 Windows 压缩包
3. 解压到任意普通目录
4. 保持 `Apple Music Downloader Windows.exe` 和 `_internal` 在同一个文件夹里
5. 双击 `Apple Music Downloader Windows.exe`

### 从源码启动

```powershell
uv sync --extra desktop-build
uv run python -m gamdl.windows_app
```

## 主要功能

### 下载

- 下载歌曲、专辑、歌单、艺人内容
- 支持浏览器导入登录态
- 当 Chrome / Edge 导入失败时，可手动导入 `media-user-token`
- 统一任务队列和日志页面
- 默认下载 `AAC`

### 转换

- 支持单文件转换
- 支持整个目录批量转换
- 支持输出 `MP3`
- 支持输出 `FLAC`
- 目录模式下保留原来的歌手 / 专辑结构
- 尽量保留封面和常见标签

### Windows 使用体验

- 下载目录可直接选文件夹
- 转换页可直接选文件或目录
- 打包后的程序可在 Windows 上独立运行
- GitHub Actions 会自动生成 Windows 压缩包

## 批量转换怎么用

不需要一首一首转。

1. 打开左侧 `转换`
2. 把输入模式从 `文件` 改成 `目录`
3. 选择你的总下载目录，例如 `E:\Dasan\saolei\applemusicdownload`
4. 选择输出格式 `MP3` 或 `FLAC`
5. 选择输出目录
6. 点击 `加入转换队列`

这样程序会递归处理整个目录里的音频文件，并保留原来的文件夹结构。

## 音质说明

- `AAC`：有损，文件更小，日常听歌尤其是蓝牙耳机基本够用
- `MP3`：有损，但兼容性更高
- `FLAC`：无损格式，但如果源文件本来就是 `AAC`，转成 `FLAC` 也不会变成真正无损
- `ALAC`：Apple 无损，才属于真正无损，但目前仍依赖外部 wrapper

如果你平时主要是蓝牙耳机听歌，通常没必要为了 `ALAC` 折腾太多环境。

## Windows 登录说明

如果浏览器导入失败，可以这样做：

1. 在浏览器登录 `music.apple.com`
2. 按 `F12`
3. 打开 `Application` / `应用程序`
4. 找到 `Cookies`
5. 找到 `media-user-token`
6. 只复制它的值
7. 粘贴到程序里的手动导入框

## 如何自己打包 Windows 版

### 1. 安装依赖

```powershell
uv sync --extra desktop-build
```

### 2. 准备 `ffmpeg`

先在系统里安装 `ffmpeg`，然后运行：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\prepare-windows-ffmpeg.ps1
```

这个脚本会把打包需要的 `ffmpeg.exe` 和依赖 DLL 复制到 `assets/windows/`。

### 3. 跑测试

```powershell
uv run python -m unittest discover -s tests
```

### 4. 打包

```powershell
uv run pyinstaller --noconfirm "Apple Music Downloader Windows.spec"
```

输出目录：

```text
dist/Apple Music Downloader Windows/
```

## Release 策略

这个仓库现在采用“源码仓库 + Release 附件”的方式：

- 大二进制文件不再长期放进 Git 历史里
- Windows 可运行包通过 GitHub Release 提供下载
- GitHub Actions 在打 tag 时自动构建 zip 并附加到 Release

## 自动发布

Windows 构建工作流在：

- [.github/workflows/build-windows.yml](.github/workflows/build-windows.yml)

当前流程会：

- 安装 Python 和 `uv`
- 安装 `ffmpeg`
- 准备 Windows 打包依赖
- 跑测试
- 构建 Windows 程序
- 生成 zip
- 上传为 Actions Artifact
- 在推送 `v*` tag 时自动发布到 GitHub Release

## 仓库结构

- `gamdl/windows_app.py`：Windows 桌面入口
- `gamdl/web_gui.py`：桌面 UI 和本地 API
- `gamdl/app/auth.py`：登录态导入与 token 处理
- `gamdl/app/conversion.py`：本地转换逻辑
- `Apple Music Downloader Windows.spec`：Windows 打包配置
- `scripts/prepare-windows-ffmpeg.ps1`：Windows `ffmpeg` 打包准备脚本

## 上游来源

- 当前 Windows 仓库：[qinghuidaqzp/apple-music-download-windows-](https://github.com/qinghuidaqzp/apple-music-download-windows-)
- 上一个桌面 fork：[Mrgu2/gu_music_downloader](https://github.com/Mrgu2/gu_music_downloader)
- 原始上游：[glomatico/gamdl](https://github.com/glomatico/gamdl)
