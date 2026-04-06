# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path

datas = [('README.md', '.')]
binaries = []
hiddenimports = []

windows_asset_dir = Path('assets/windows')
if windows_asset_dir.exists():
    for asset in sorted(windows_asset_dir.iterdir()):
        if asset.is_file() and asset.suffix.lower() in {'.exe', '.dll'}:
            binaries.append((str(asset), 'bin'))


a = Analysis(
    ['gamdl/windows_app.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Apple Music Downloader Windows',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='Apple Music Downloader Windows',
)
