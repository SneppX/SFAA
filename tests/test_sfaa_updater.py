from __future__ import annotations

import json

from sfaa import updater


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
    payload = {
        "info": {"version": "0.1.0"},
        "releases": {"0.1.0": [], "0.2.0b1": [], "0.2.0a2": []},
    }

    class Response:
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return None
        def read(self, size):
            return json.dumps(payload).encode()

    monkeypatch.setattr(updater, "urlopen", lambda *args, **kwargs: Response())
    assert updater._latest_release("beta") == "0.2.0b1"
