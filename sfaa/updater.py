"""Conservative self-update support for official PyPI installations."""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import sysconfig
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from . import __version__

PROJECT = "sfaa"
PYPI_JSON = "https://pypi.org/pypi/sfaa/json"
OFFICIAL_REPOSITORY = "https://github.com/ammar49-cyber/Skills-for-all-AI"


class UpdateError(RuntimeError):
    """Raised when an update cannot be safely checked or installed."""


def _version_key(value: str) -> tuple:
    import re

    match = re.fullmatch(r"([0-9]+(?:\.[0-9]+)*)(?:[-+.]?(a|b|rc|dev)([0-9]*))?", value, re.I)
    if not match:
        raise UpdateError(f"Unsupported release version format: {value!r}")
    numbers = tuple(int(part) for part in match.group(1).split("."))
    prerelease = match.group(2)
    stage = {"dev": -3, "a": -2, "b": -1, "rc": 0, None: 1}[prerelease.lower() if prerelease else None]
    return numbers, stage, int(match.group(3) or 0)


def check_latest_version(timeout: float = 5.0) -> str:
    request = Request(PYPI_JSON, headers={"Accept": "application/json", "User-Agent": f"SFAA/{__version__}"})
    try:
        with urlopen(request, timeout=timeout) as response:
            payload = json.load(response)
    except (HTTPError, URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
        raise UpdateError(f"Could not retrieve official release metadata: {exc}") from exc
    info = payload.get("info", {})
    if str(info.get("name", "")).casefold() != PROJECT:
        raise UpdateError("Release metadata does not identify the expected SFAA package")
    urls = info.get("project_urls") or {}
    repository = urls.get("Repository") or urls.get("Source") or urls.get("Homepage")
    if not isinstance(repository, str) or repository.rstrip("/").casefold() != OFFICIAL_REPOSITORY.casefold():
        raise UpdateError("Package metadata does not point to the official SFAA repository")
    latest = info.get("version")
    if not isinstance(latest, str):
        raise UpdateError("Official release metadata has no version")
    _version_key(latest)
    return latest


def update_package() -> int:
    """Install an update only in an environment that can be identified safely."""
    import shutil

    if os.environ.get("UV_TOOL_DIR") and shutil.which("uv"):
        command = [shutil.which("uv"), "tool", "upgrade", PROJECT, "--index-url", "https://pypi.org/simple"]
    else:
        if sys.prefix == sys.base_prefix:
            marker = Path(sysconfig.get_path("stdlib")) / "EXTERNALLY-MANAGED"
            if marker.exists():
                raise UpdateError("This Python installation is externally managed; use its package manager or a virtual environment.")
            raise UpdateError("Automatic pip updates require an active virtual environment. Run this command from the environment where SFAA is installed.")
        command = [sys.executable, "-m", "pip", "install", "--upgrade", "--index-url", "https://pypi.org/simple", PROJECT]
    try:
        result = subprocess.run(command, check=False)
    except OSError as exc:
        raise UpdateError(f"Could not start the package manager: {exc}") from exc
    return result.returncode


def run_update(check_only: bool = False) -> int:
    print("Checking for SFAA updates...")
    try:
        latest = check_latest_version()
        current = __version__
        if _version_key(latest) <= _version_key(current):
            print("Your SFAA is already up to date.")
            return 0
        print(f"A new SFAA release is available: {latest}")
        print(f"Current version: {current}")
        if check_only:
            print("Run 'sfaa update' to install it.")
            return 0
        print("Installing the update through the configured package manager...")
        code = update_package()
        if code:
            print(f"Update failed; package manager exited with status {code}.")
            return code
        print(f"SFAA update to {latest} was installed. Restart the current shell to use the updated command.")
        return 0
    except UpdateError as exc:
        print(f"Update check unavailable: {exc}")
        return 2
