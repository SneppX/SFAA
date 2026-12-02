from __future__ import annotations

import json

from sfaa import updater


def _payload(releases: dict) -> dict:
    return {
        "info": {
            "name": "sfaa",
            "version": "0.2.0",
            "project_urls": {
                "Repository": "https://github.com/ammar49-cyber/Skills-for-all-AI"
            },
        },
        "releases": releases,
    }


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
    payload = _payload({"0.1.0": [{}], "0.2.0b1": [{}], "0.2.0a2": [{}]})

    class Response:
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return None
        def read(self, size):
            return json.dumps(payload).encode()

    monkeypatch.setattr(updater, "urlopen", lambda *args, **kwargs: Response())
    assert updater._latest_release("beta") == "0.2.0b1"


def test_stable_channel_does_not_select_prerelease(monkeypatch) -> None:
    payload = _payload({"0.2.0b1": [{}], "0.1.9": [{}]})

    class Response:
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return None
        def read(self, size):
            return json.dumps(payload).encode()

    monkeypatch.setattr(updater, "urlopen", lambda *args, **kwargs: Response())
    assert updater._latest_release("stable") == "0.1.9"


def test_unrelated_pypi_project_is_rejected(monkeypatch) -> None:
    payload = _payload({"0.2.0": [{}]})
    payload["info"]["project_urls"]["Repository"] = "https://example.invalid/not-sfaa"

    class Response:
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return None
        def read(self, size):
            return json.dumps(payload).encode()

    monkeypatch.setattr(updater, "urlopen", lambda *args, **kwargs: Response())
    try:
        updater._latest_release("stable")
    except ValueError as exc:
        assert "official SFAA repository" in str(exc)
    else:
        raise AssertionError("unrelated PyPI project metadata was accepted")


def test_specific_version_must_exist_in_official_release_metadata(monkeypatch) -> None:
    monkeypatch.setattr(updater, "_installed_version", lambda: "0.1.0")
    payload = _payload({"0.2.0": [{}]})

    class Response:
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return None
        def read(self, size):
            return json.dumps(payload).encode()

    monkeypatch.setattr(updater, "urlopen", lambda *args, **kwargs: Response())
    assert updater.update(target_version="0.9.0", check_only=True) == 1
