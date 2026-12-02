"""Conservative PyPI-backed self-update support."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from importlib import metadata
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


PYPI_JSON_URL = "https://pypi.org/pypi/sfaa/json"
_PACKAGE = "sfaa"
_VERSION_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:(a|b|rc)(\d+))?$")


def _version_key(value: str) -> tuple[int, int, int, int, int]:
    match = _VERSION_RE.fullmatch(value.removeprefix("v"))
    if not match:
        raise ValueError(f"Unsupported release version: {value!r}")
    major, minor, patch, stage, serial = match.groups()
    stage_rank = {None: 3, "rc": 2, "b": 1, "a": 0}[stage]
    return int(major), int(minor), int(patch), stage_rank, int(serial or 0)


def _installed_version() -> str:
    try:
        return metadata.version(_PACKAGE)
    except metadata.PackageNotFoundError:
        from . import __version__

        return __version__


def _latest_release(channel: str) -> str:
    request = Request(PYPI_JSON_URL, headers={"Accept": "application/json", "User-Agent": "SFAA-Updater"})
    with urlopen(request, timeout=8) as response:
        payload = json.loads(response.read(1_000_000).decode("utf-8"))
    info = payload.get("info", {})
    stable = info.get("version")
    if channel == "stable":
        if not isinstance(stable, str):
            raise ValueError("PyPI returned no stable release version.")
        return stable
    releases = payload.get("releases", {})
    candidates = [version for version in releases if isinstance(version, str)]
    valid = []
    for candidate in candidates:
        try:
            _version_key(candidate)
            valid.append(candidate)
        except (TypeError, ValueError):
            continue
    if not valid:
        raise ValueError("PyPI returned no compatible release versions.")
    return max(valid, key=_version_key)


def update(*, check_only: bool = False, channel: str = "stable", target_version: str | None = None) -> int:
    """Check PyPI and optionally upgrade this interpreter's SFAA installation."""
    if channel not in {"stable", "beta"}:
        print("Unsupported update channel.", file=sys.stderr)
        return 2
    current = _installed_version()
    print("Checking for SFAA updates...")
    try:
        latest = target_version or _latest_release(channel)
        current_key = _version_key(current)
        latest_key = _version_key(latest)
    except (HTTPError, URLError, TimeoutError, OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Unable to check SFAA updates: {exc}", file=sys.stderr)
        return 1

    if latest_key <= current_key:
        print("Your SFAA is already up to date.")
        return 0
    print(f"A new SFAA release is available: {latest}")
    print(f"Current version: {current}")
    if check_only:
        print("Update check completed; no installation was performed.")
        return 0

    try:
        distribution = metadata.distribution(_PACKAGE)
        direct_url = distribution.read_text("direct_url.json")
        if direct_url:
            direct_data = json.loads(direct_url)
            if direct_data.get("dir_info", {}).get("editable"):
                print("Automatic updates are disabled for editable development installations.", file=sys.stderr)
                return 2
    except metadata.PackageNotFoundError:
        print("SFAA is not installed as a managed Python distribution.", file=sys.stderr)
        return 2
    except (OSError, json.JSONDecodeError):
        print("Could not safely identify this installation; refusing to update.", file=sys.stderr)
        return 2

    print("Installing update...")
    command = [
        sys.executable, "-m", "pip", "install", "--upgrade", "--no-input",
        "--disable-pip-version-check", f"{_PACKAGE}=={latest}",
    ]
    try:
        result = subprocess.run(command, check=False)
    except OSError as exc:
        print(f"Could not start pip: {exc}", file=sys.stderr)
        return 1
    if result.returncode != 0:
        print("SFAA update failed. Your existing installation was not intentionally removed.", file=sys.stderr)
        return result.returncode or 1
    try:
        installed = metadata.version(_PACKAGE)
    except metadata.PackageNotFoundError:
        print("Update command completed, but the installed version could not be verified.", file=sys.stderr)
        return 1
    if installed != latest:
        print(f"Update verification failed: expected {latest}, found {installed}.", file=sys.stderr)
        return 1
    print(f"SFAA successfully updated to {installed}.")
    return 0
