from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path
import platform


def _downloads_dir() -> Path:
    downloads = Path.home() / "Downloads"
    return downloads if downloads.exists() else Path.home()


def _app_support_root() -> Path:
    current_platform = platform.system()
    if current_platform == "Windows":
        local_app_data = os.getenv("LOCALAPPDATA")
        if local_app_data:
            return Path(local_app_data)
        return Path.home() / "AppData" / "Local"
    if current_platform == "Darwin":
        return Path.home() / "Library" / "Application Support"
    xdg_data_home = os.getenv("XDG_DATA_HOME")
    if xdg_data_home:
        return Path(xdg_data_home)
    return Path.home() / ".local" / "share"


@dataclass(frozen=True)
class AppPaths:
    app_name: str = "Apple Music Downloader"
    default_downloads_folder_name: str = "Apple Music Downloader"
    base_dir: Path | None = None

    @property
    def app_support_dir(self) -> Path:
        if self.base_dir is not None:
            return self.base_dir / self.app_name
        return _app_support_root() / self.app_name

    @property
    def logs_dir(self) -> Path:
        return self.app_support_dir / "logs"

    @property
    def diagnostics_dir(self) -> Path:
        return self.app_support_dir / "diagnostics"

    @property
    def settings_path(self) -> Path:
        return self.app_support_dir / "settings.json"

    @property
    def session_path(self) -> Path:
        return self.app_support_dir / "session.json"

    @property
    def token_fallback_path(self) -> Path:
        return self.app_support_dir / ".token"

    @property
    def default_output_path(self) -> Path:
        return _downloads_dir() / self.default_downloads_folder_name

    @property
    def temp_dir(self) -> Path:
        return self.app_support_dir / "tmp"

    def ensure(self) -> None:
        for path in (
            self.app_support_dir,
            self.logs_dir,
            self.diagnostics_dir,
            self.temp_dir,
        ):
            path.mkdir(parents=True, exist_ok=True)
