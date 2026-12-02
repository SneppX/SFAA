"""Conservative PyPI-backed self-update support."""

from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys
import sysconfig
from importlib import metadata
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


PYPI_JSON_URL = "https://pypi.org/pypi/sfaa/json"
OFFICIAL_REPOSITORY = "https://github.com/ammar49-cyber/Skills-for-all-AI"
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


def _release_payload() -> dict:
    request = Request(
        PYPI_JSON_URL,
        headers={"Accept": "application/json", "User-Agent": "SFAA-Updater"},
    )
    with urlopen(request, timeout=8) as response:
        payload = json.loads(response.read(1_000_000).decode("utf-8"))
    info = payload.get("info", {})
    if str(info.get("name", "")).casefold() != _PACKAGE:
        raise ValueError("PyPI metadata does not identify the expected SFAA distribution.")
    project_urls = info.get("project_urls") or {}
    repository = (
        project_urls.get("Repository")
        or project_urls.get("Source")
        or project_urls.get("Homepage")
    )
    if not isinstance(repository, str) or repository.rstrip("/").casefold() != OFFICIAL_REPOSITORY.casefold():
        raise ValueError("PyPI metadata does not identify the official SFAA repository.")
    if not isinstance(payload.get("releases"), dict):
        raise ValueError("PyPI release metadata is malformed.")
    return payload


def _latest_release(channel: str) -> str:
    payload = _release_payload()
    versions = []
    for candidate, files in payload["releases"].items():
        if not isinstance(candidate, str) or not isinstance(files, list) or not files:
            continue
        try:
            key = _version_key(candidate)
        except ValueError:
            continue
        if channel == "stable" and key[3] != 3:
            continue
        versions.append(candidate)
    if not versions:
        raise ValueError(f"PyPI returned no published {channel} SFAA releases.")
    return max(versions, key=_version_key)


def update(*, check_only: bool = False, channel: str = "stable", target_version: str | None = None) -> int:
    """Check PyPI and upgrade only a managed installation in a virtual environment."""
    if channel not in {"stable", "beta"}:
        print("Unsupported update channel.", file=sys.stderr)
        return 2
    current = _installed_version()
    print("Checking for SFAA updates...")
    try:
        current_key = _version_key(current)
        if target_version is not None:
            target_key = _version_key(target_version)
            payload = _release_payload()
            release_files = payload["releases"].get(target_version)
            if not isinstance(release_files, list) or not release_files:
                raise ValueError(f"Version {target_version} is not a published SFAA release.")
            latest = target_version
            latest_key = target_key
        else:
            latest = _latest_release(channel)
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

    if sys.prefix == sys.base_prefix:
        marker = Path(sysconfig.get_path("stdlib")) / "EXTERNALLY-MANAGED"
        if marker.exists():
            print("This Python installation is externally managed; use its package manager.", file=sys.stderr)
        else:
            print("Automatic updates require the virtual environment where SFAA is installed.", file=sys.stderr)
        return 2

    print("Installing update...")
    command = [
        sys.executable, "-m", "pip", "install", "--upgrade", "--no-input",
        "--disable-pip-version-check", "--index-url", "https://pypi.org/simple",
        f"{_PACKAGE}=={latest}",
    ]
    try:
        result = subprocess.run(command, check=False)
    except OSError as exc:
        print(f"Could not start pip: {exc}", file=sys.stderr)
        return 1
    if result.returncode != 0:
        print("SFAA update failed. The package manager reported an error.", file=sys.stderr)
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
