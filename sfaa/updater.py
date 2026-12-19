"""Conservative, package-manager-aware SFAA self-update support.

The updater only modifies a managed SFAA installation in a virtual environment
(or a pip-managed user-site installation). It never invokes a shell.
"""

from __future__ import annotations

import json
import os
import platform
from pathlib import Path
import re
import shutil
import site
import subprocess
import sys
import sysconfig
from importlib import metadata
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

PYPI_JSON_URL = "https://pypi.org/pypi/sfaa/json"
OFFICIAL_REPOSITORY = "https://github.com/SneppX/SFAA"
_PACKAGE = "sfaa"
_VERSION_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:(a|b|rc)(\d+))?$")


def _version_key(value: str) -> tuple[int, int, int, int, int]:
    """Return a sortable key for SFAA's supported SemVer-like release versions."""
    if not isinstance(value, str):
        raise ValueError("Release version must be a string.")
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
        raw = response.read(1_000_001)
    if len(raw) > 1_000_000:
        raise ValueError("PyPI release metadata exceeds the 1 MB safety limit.")
    payload = json.loads(raw.decode("utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("PyPI returned malformed release metadata.")
    info = payload.get("info", {})
    if not isinstance(info, dict) or str(info.get("name", "")).casefold() != _PACKAGE:
        raise ValueError("PyPI metadata does not identify the expected SFAA distribution.")
    project_urls = info.get("project_urls") or {}
    if not isinstance(project_urls, dict):
        raise ValueError("PyPI project URLs are malformed.")
    repository = project_urls.get("Repository") or project_urls.get("Source") or project_urls.get("Homepage")
    if not isinstance(repository, str) or repository.rstrip("/").casefold() != OFFICIAL_REPOSITORY.casefold():
        raise ValueError("PyPI metadata does not identify the official SFAA repository.")
    if not isinstance(payload.get("releases"), dict):
        raise ValueError("PyPI release metadata is malformed.")
    return payload


def _has_installable_file(files: object) -> bool:
    if not isinstance(files, list):
        return False
    return any(
        isinstance(item, dict)
        and item.get("yanked") is not True
        and isinstance(item.get("filename"), str)
        and bool(item["filename"].strip())
        for item in files
    )


def _latest_release(channel: str) -> str:
    payload = _release_payload()
    versions: list[str] = []
    for candidate, files in payload["releases"].items():
        if not isinstance(candidate, str) or not _has_installable_file(files):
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


def _is_relative_to(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def _installation_context() -> tuple[metadata.Distribution, str, bool]:
    """Return distribution, installer name, and whether this is a user-site install."""
    distribution = metadata.distribution(_PACKAGE)
    direct_url = distribution.read_text("direct_url.json")
    if direct_url:
        direct_data = json.loads(direct_url)
        if not isinstance(direct_data, dict):
            raise RuntimeError("Installation metadata is malformed; refusing to update.")
        directory_info = direct_data.get("dir_info", {})
        if not isinstance(directory_info, dict):
            raise RuntimeError("Installation metadata is malformed; refusing to update.")
        if directory_info.get("editable"):
            raise RuntimeError("Automatic updates are disabled for editable development installations.")

    installer = (distribution.read_text("INSTALLER") or "").strip().casefold()
    if installer not in {"pip", "uv"}:
        raise RuntimeError(
            f"Unsupported or unknown installer ({installer or 'not recorded'}); "
            "use the package manager that installed SFAA."
        )

    if sys.prefix != sys.base_prefix:
        return distribution, installer, False

    marker = Path(sysconfig.get_path("stdlib")) / "EXTERNALLY-MANAGED"
    if marker.exists():
        raise RuntimeError("This Python installation is externally managed; use its package manager.")

    installed_at = Path(distribution.locate_file("")).resolve()
    user_site = Path(site.getusersitepackages()).resolve()
    if _is_relative_to(installed_at, user_site):
        return distribution, installer, True

    if os.access(installed_at, os.W_OK):
        return distribution, installer, False

    raise RuntimeError(
        "The SFAA installation is not writable by this process. "
        "Run the command from an elevated terminal or update SFAA with the package manager "
        "that owns this Python installation."
    )


def _installer_command(version: str, installer: str, *, user_site: bool = False) -> list[str]:
    """Build an argument-safe update command for the detected installer."""
    if installer == "pip":
        command = [
            sys.executable, "-m", "pip", "install", "--upgrade", "--no-input",
            "--disable-pip-version-check", "--only-binary=:all:",
            "--index-url", "https://pypi.org/simple",
        ]
        if user_site:
            command.append("--user")
        command.append(f"{_PACKAGE}=={version}")
        return command
    if installer == "uv":
        executable = shutil.which("uv")
        if not executable:
            raise RuntimeError("This installation was managed by uv, but the uv executable is unavailable.")
        if user_site:
            raise RuntimeError("Automatic updates for uv user-site installations are not supported.")
        return [
            executable, "pip", "install", "--python", sys.executable,
            "--upgrade", "--only-binary", ":all:", f"{_PACKAGE}=={version}",
        ]
    raise RuntimeError(f"Unsupported installer: {installer}")


def update(
    *,
    check_only: bool = False,
    channel: str = "stable",
    target_version: str | None = None,
) -> int:
    """Check PyPI and safely upgrade a managed SFAA installation."""
    if not isinstance(channel, str) or channel not in {"stable", "beta"}:
        print("Unsupported update channel.", file=sys.stderr)
        return 2
    if target_version is not None and not isinstance(target_version, str):
        print("Target version must be a version string.", file=sys.stderr)
        return 2

    current = _installed_version()
    print("Checking for SFAA updates...")
    print(f"Installed version: {current}")
    try:
        current_key = _version_key(current)
        if target_version is not None:
            normalized_target = target_version.removeprefix("v")
            target_key = _version_key(normalized_target)
            if channel == "stable" and target_key[3] != 3:
                raise ValueError("A prerelease cannot be installed from the stable channel.")
            payload = _release_payload()
            release_files = payload["releases"].get(normalized_target)
            if not _has_installable_file(release_files):
                raise ValueError(f"Version {normalized_target} is not an installable published SFAA release.")
            latest = normalized_target
            latest_key = target_key
        else:
            latest = _latest_release(channel)
            latest_key = _version_key(latest)
    except (HTTPError, URLError, TimeoutError, OSError, UnicodeError, ValueError, json.JSONDecodeError) as exc:
        print(f"Unable to check SFAA updates: {exc}", file=sys.stderr)
        return 1

    print(f"Latest {channel} version: {latest}")
    if latest_key == current_key:
        print("SFAA is already up to date.")
        return 0
    if latest_key < current_key:
        if target_version is not None:
            print("Refusing to downgrade SFAA.", file=sys.stderr)
            return 2
        print("Installed SFAA is newer than the latest release in this channel; no downgrade was performed.")
        return 0

    print(f"A new SFAA release is available: {latest}")
    if check_only:
        print("Update check completed; no installation was performed.")
        return 0

    try:
        _, installer, user_site = _installation_context()
        command = _installer_command(latest, installer, user_site=user_site)
    except (metadata.PackageNotFoundError, OSError, RuntimeError, ValueError, json.JSONDecodeError) as exc:
        print(f"Automatic update refused: {exc}", file=sys.stderr)
        return 2

    print(f"Installing update using {installer}...")
    try:
        result = subprocess.run(command, check=False, timeout=300)
    except subprocess.TimeoutExpired:
        print("SFAA update timed out after 5 minutes; the package manager may still need attention.", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"Could not start the package manager: {exc}", file=sys.stderr)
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



def _diagnostics() -> dict[str, object]:
    """Build local installation diagnostics without accessing the network."""
    report: dict[str, object] = {
        "version": _installed_version(),
        "python": platform.python_version(),
        "executable": sys.executable,
        "installation": None,
        "self_update": {"supported": False, "reason": None},
    }
    try:
        distribution, installer, user_site = _installation_context()
    except (
        metadata.PackageNotFoundError, OSError, RuntimeError, ValueError,
        json.JSONDecodeError,
    ) as exc:
        report["self_update"] = {"supported": False, "reason": str(exc)}
        return report

    environment = "user site" if user_site else (
        "virtual environment" if sys.prefix != sys.base_prefix else "system Python"
    )
    report["installation"] = {
        "path": str(distribution.locate_file("")),
        "installer": installer,
        "environment": environment,
    }
    report["self_update"] = {"supported": True, "reason": None}
    return report


def doctor(*, as_json: bool = False) -> int:
    """Print local installation diagnostics without accessing the network."""
    report = _diagnostics()
    if as_json:
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0

    print("SFAA diagnostics")
    print(f"Version: {report['version']}")
    print(f"Python: {report['python']}")
    print(f"Executable: {report['executable']}")
    installation = report["installation"]
    if not isinstance(installation, dict):
        print("Self-update: unavailable")
        update_status = report["self_update"]
        if isinstance(update_status, dict) and update_status.get("reason"):
            print(f"Reason: {update_status['reason']}")
        return 0

    print(f"Installation: {installation['path']}")
    print(f"Installer: {installation['installer']}")
    print(f"Environment: {installation['environment']}")
    print("Self-update: supported")
    return 0
