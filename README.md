# Apple Music Downloader Windows

[English](README.md) | [Chinese](README.zh-CN.md)

[![Windows Build](https://github.com/qinghuidaqzp/apple-music-download-windows-/actions/workflows/build-windows.yml/badge.svg)](https://github.com/qinghuidaqzp/apple-music-download-windows-/actions/workflows/build-windows.yml)
[![License](https://img.shields.io/github/license/qinghuidaqzp/apple-music-download-windows-)](https://github.com/qinghuidaqzp/apple-music-download-windows-/blob/main/LICENSE)

<p align="center">
  <img src="assets/macos/app-icon-1024.png" alt="Apple Music Downloader icon" width="180" />
</p>

Windows desktop fork of [gamdl](https://github.com/glomatico/gamdl), adapted from [Mrgu2/gu_music_downloader](https://github.com/Mrgu2/gu_music_downloader) and focused on running cleanly on local Windows machines.

## What Changed For Windows

- Native Windows desktop launcher with an embedded app window
- Settings and session files stored under `LOCALAPPDATA`
- Windows folder and file pickers wired into the UI
- Manual `media-user-token` import for Chrome / Edge login fallback
- Batch conversion page for `MP3` and `FLAC`
- Windows PyInstaller packaging verified locally

## Quick Start

### Run the packaged app

1. Open [Releases](https://github.com/qinghuidaqzp/apple-music-download-windows-/releases)
2. Download the latest Windows package
3. Extract it to a normal folder
4. Keep `Apple Music Downloader Windows.exe` and `_internal` in the same directory
5. Double-click `Apple Music Downloader Windows.exe`

### Run from source

```powershell
uv sync --extra desktop-build
uv run python -m gamdl.windows_app
```

## Main Features

### Download

- Download songs, albums, playlists, and artists
- Import Apple Music login state on Windows
- Fallback manual token import for browsers that block cookie decryption
- Unified job queue and logs page
- Default `AAC` download mode for practical daily use

### Convert

- Convert a single file or an entire folder
- Batch convert downloaded libraries
- Output to `MP3` or `FLAC`
- Preserve folder structure in directory mode
- Carry over common tags and cover art

### Windows Usability

- Folder picker for download path
- File picker and folder picker for conversion input
- Output opens correctly on Windows
- Packaged `ffmpeg` support during Windows builds and releases

## Batch Conversion

You do not need to convert one song at a time.

1. Go to `Convert`
2. Change input mode from `File` to `Directory`
3. Select your full download folder, for example `E:\Dasan\saolei\applemusicdownload`
4. Choose `MP3` or `FLAC`
5. Choose an output folder
6. Click `Add To Queue`

The app will recursively process audio files and keep the original artist / album directory structure.

## Audio Quality Notes

- `AAC`: lossy, smaller files, usually enough for Bluetooth listening
- `MP3`: lossy, high compatibility, useful when devices do not like `m4a`
- `FLAC`: lossless container format, but converting an existing `AAC` file to `FLAC` does not restore true lossless quality
- `ALAC`: true Apple lossless, but still requires an external wrapper and is usually not worth the extra setup if you only listen over Bluetooth

## Login On Windows

If browser import fails on Windows:

1. Sign in to `music.apple.com` in your browser
2. Press `F12`
3. Open `Application` -> `Cookies`
4. Find `media-user-token`
5. Copy only the cookie value
6. Paste it into the app's manual token import box

## Build A Windows Package

### 1. Install dependencies

```powershell
uv sync --extra desktop-build
```

### 2. Prepare `ffmpeg` binaries for packaging

Install `ffmpeg` first, then run:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\prepare-windows-ffmpeg.ps1
```

The script copies `ffmpeg.exe` and required sibling DLLs into `assets/windows/` for packaging.

### 3. Run tests

```powershell
uv run python -m unittest discover -s tests
```

### 4. Build

```powershell
uv run pyinstaller --noconfirm "Apple Music Downloader Windows.spec"
```

Output:

```text
dist/Apple Music Downloader Windows/
```

## Release Asset Strategy

This repository is intended to stay source-focused.

- Large build-time binaries such as `ffmpeg.exe` and companion DLLs should not be committed to Git history
- Desktop packages should be distributed as GitHub Release assets or Actions artifacts
- The Windows workflow prepares `ffmpeg` during CI, builds the app, zips the package, and can publish the zip as a release attachment on version tags

## GitHub Actions

The Windows workflow lives at:

- [.github/workflows/build-windows.yml](.github/workflows/build-windows.yml)

It currently:

- installs Python and `uv`
- installs `ffmpeg`
- prepares Windows packaging binaries
- runs tests
- builds the Windows app
- uploads a zipped Windows package
- publishes a Release asset when you push a `v*` tag

## Project Layout

- `gamdl/windows_app.py`: Windows desktop entry point
- `gamdl/web_gui.py`: desktop web UI and local API
- `gamdl/app/auth.py`: browser import and manual token import
- `gamdl/app/conversion.py`: local conversion service
- `Apple Music Downloader Windows.spec`: Windows packaging spec
- `scripts/prepare-windows-ffmpeg.ps1`: helper for bundling Windows `ffmpeg`

## Upstream

- Current Windows fork: [qinghuidaqzp/apple-music-download-windows-](https://github.com/qinghuidaqzp/apple-music-download-windows-)
- Previous desktop fork: [Mrgu2/gu_music_downloader](https://github.com/Mrgu2/gu_music_downloader)
- Original upstream: [glomatico/gamdl](https://github.com/glomatico/gamdl)
