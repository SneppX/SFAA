from __future__ import annotations

import json

from sfaa import updater


def _payload(releases: dict) -> dict:
    return {
        "info": {
            "name": "sfaa",
            "version": "0.2.0",
            "project_urls": {"Repository": updater.OFFICIAL_REPOSITORY},
        },
        "releases": releases,
    }


def _response(payload):
    class Response:
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return None
        def read(self, size):
            return json.dumps(payload).encode()
    return Response()


def test_version_ordering_handles_stable_and_prerelease() -> None:
    assert updater._version_key("0.2.0") > updater._version_key("0.2.0rc1")
    assert updater._version_key("0.2.0rc1") > updater._version_key("0.2.0b2")


def test_update_reports_already_current(monkeypatch, capsys) -> None:
    monkeypatch.setattr(updater, "_installed_version", lambda: "0.2.0")
    monkeypatch.setattr(updater, "_latest_release", lambda channel: "0.2.0")
    assert updater.update() == 0
    assert "Your SFAA is already up to date." in capsys.readouterr().out


def test_check_only_never_runs_installer(monkeypatch, capsys) -> None:
    monkeypatch.setattr(updater, "_installed_version", lambda: "0.1.0")
    monkeypatch.setattr(updater, "_latest_release", lambda channel: "0.2.0")
    monkeypatch.setattr(updater.subprocess, "run", lambda *args, **kwargs: (_ for _ in ()).throw(AssertionError("installer called")))
    assert updater.update(check_only=True) == 0
    assert "no installation was performed" in capsys.readouterr().out


def test_invalid_target_version_is_rejected(monkeypatch) -> None:
    monkeypatch.setattr(updater, "_installed_version", lambda: "0.1.0")
    assert updater.update(target_version="../latest") == 1


def test_beta_channel_selects_highest_semantic_version(monkeypatch) -> None:
    payload = _payload({"0.1.0": [{"filename": "sfaa-0.1.0.whl"}],
                        "0.2.0b1": [{"filename": "sfaa-0.2.0b1.whl"}],
                        "0.2.0a2": [{"filename": "sfaa-0.2.0a2.whl"}]})
    monkeypatch.setattr(updater, "urlopen", lambda *args, **kwargs: _response(payload))
    assert updater._latest_release("beta") == "0.2.0b1"


def test_stable_channel_does_not_select_prerelease(monkeypatch) -> None:
    payload = _payload({"0.2.0b1": [{"filename": "sfaa-0.2.0b1.whl"}],
                        "0.1.9": [{"filename": "sfaa-0.1.9.whl"}]})
    monkeypatch.setattr(updater, "urlopen", lambda *args, **kwargs: _response(payload))
    assert updater._latest_release("stable") == "0.1.9"


def test_yanked_release_is_not_selected(monkeypatch) -> None:
    payload = _payload({"0.2.0": [{"filename": "sfaa-0.2.0.whl", "yanked": True}],
                        "0.1.9": [{"filename": "sfaa-0.1.9.whl"}]})
    monkeypatch.setattr(updater, "urlopen", lambda *args, **kwargs: _response(payload))
    assert updater._latest_release("stable") == "0.1.9"


def test_unrelated_pypi_project_is_rejected(monkeypatch) -> None:
    payload = _payload({"0.2.0": [{"filename": "sfaa-0.2.0.whl"}]})
    payload["info"]["project_urls"]["Repository"] = "https://example.invalid/not-sfaa"
    monkeypatch.setattr(updater, "urlopen", lambda *args, **kwargs: _response(payload))
    try:
        updater._latest_release("stable")
    except ValueError as exc:
        assert "official SFAA repository" in str(exc)
    else:
        raise AssertionError("unrelated PyPI project metadata was accepted")


def test_specific_version_must_exist_in_official_release_metadata(monkeypatch) -> None:
    monkeypatch.setattr(updater, "_installed_version", lambda: "0.1.0")
    payload = _payload({"0.2.0": [{"filename": "sfaa-0.2.0.whl"}]})
    monkeypatch.setattr(updater, "urlopen", lambda *args, **kwargs: _response(payload))
    assert updater.update(target_version="0.9.0", check_only=True) == 1


def test_stable_channel_rejects_prerelease_target(monkeypatch, capsys) -> None:
    monkeypatch.setattr(updater, "_installed_version", lambda: "0.1.0")
    assert updater.update(target_version="0.2.0b1") == 1
    assert "prerelease" in capsys.readouterr().err


def test_installer_commands_are_argument_arrays(monkeypatch) -> None:
    pip = updater._installer_command("0.2.0", "pip")
    assert pip[:3] == [updater.sys.executable, "-m", "pip"]
    assert pip[-1] == "sfaa==0.2.0"
    assert updater._installer_command("0.2.0", "pip", user_site=True)[-2] == "--user"
    monkeypatch.setattr(updater.shutil, "which", lambda name: "/usr/bin/uv")
    uv = updater._installer_command("0.2.0", "uv")
    assert uv[:3] == ["/usr/bin/uv", "pip", "install"]
    assert "--python" in uv

def test_explicit_older_version_refuses_downgrade(monkeypatch, capsys) -> None:
    monkeypatch.setattr(updater, "_installed_version", lambda: "0.2.0")
    payload = _payload({"0.1.9": [{"filename": "sfaa-0.1.9.whl"}]})
    monkeypatch.setattr(updater, "_release_payload", lambda: payload)
    assert updater.update(target_version="0.1.9", check_only=True) == 2
    assert "Refusing to downgrade" in capsys.readouterr().err


def test_malformed_direct_url_metadata_is_refused(monkeypatch) -> None:
    class Distribution:
        def read_text(self, name):
            return "[]" if name == "direct_url.json" else "pip"
        def locate_file(self, value):
            return updater.Path("/venv/lib/python/site-packages")

    monkeypatch.setattr(updater.metadata, "distribution", lambda name: Distribution())
    try:
        updater._installation_context()
    except RuntimeError as exc:
        assert "malformed" in str(exc)
    else:
        raise AssertionError("malformed direct_url metadata was accepted")


def test_non_string_target_version_is_rejected_without_network(monkeypatch, capsys) -> None:
    monkeypatch.setattr(updater, "_installed_version", lambda: "0.2.0")
    monkeypatch.setattr(
        updater, "urlopen",
        lambda *args, **kwargs: (_ for _ in ()).throw(AssertionError("network called")),
    )
    assert updater.update(target_version=123) == 2
    assert "Target version must be a version string." in capsys.readouterr().err


def test_non_string_update_channel_is_rejected_without_network(monkeypatch, capsys) -> None:
    monkeypatch.setattr(updater, "_installed_version", lambda: "0.2.0")
    assert updater.update(channel=[]) == 2
    assert "Unsupported update channel." in capsys.readouterr().err


def test_invalid_utf8_release_metadata_returns_clean_error(monkeypatch, capsys) -> None:
    class Response:
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return None
        def read(self, size):
            return b"\xff"

    monkeypatch.setattr(updater, "_installed_version", lambda: "0.1.0")
    monkeypatch.setattr(updater, "urlopen", lambda *args, **kwargs: Response())
    assert updater.update(check_only=True) == 1
    captured = capsys.readouterr()
    assert "Unable to check SFAA updates:" in captured.err
    assert "Traceback" not in captured.err


def test_empty_release_filename_is_not_installable() -> None:
    assert updater._has_installable_file([{"filename": ""}]) is False
    assert updater._has_installable_file([{"filename": "   "}]) is False


def test_official_repository_is_the_current_sneppx_location() -> None:
    assert updater.OFFICIAL_REPOSITORY == "https://github.com/SneppX/SFAA"
