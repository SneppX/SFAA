import io
import json

import pytest

from sfaa import __version__
from sfaa.updater import UpdateError, _version_key, check_latest_version, run_update


def test_release_versions_compare_numerically():
    assert _version_key("0.1.10") > _version_key("0.1.9")
    assert _version_key("1.0.0") > _version_key("0.9.99")


def test_prereleases_sort_before_final_release():
    assert _version_key("0.1.0rc1") < _version_key("0.1.0")
    assert _version_key("0.1.0a1") < _version_key("0.1.0b1")


def test_invalid_version_is_rejected():
    with pytest.raises(UpdateError):
        _version_key("latest")


def test_update_metadata_requires_official_repository(monkeypatch):
    payload = {"info": {"name": "sfaa", "version": "0.1.1",
                        "project_urls": {"Repository": "https://example.invalid/unrelated"}}}
    monkeypatch.setattr("sfaa.updater.urlopen", lambda *args, **kwargs: io.BytesIO(json.dumps(payload).encode()))
    with pytest.raises(UpdateError, match="official SFAA repository"):
        check_latest_version()


def test_update_metadata_accepts_official_repository(monkeypatch):
    payload = {"info": {"name": "sfaa", "version": "0.1.1",
                        "project_urls": {"Repository": "https://github.com/ammar49-cyber/Skills-for-all-AI"}}}
    monkeypatch.setattr("sfaa.updater.urlopen", lambda *args, **kwargs: io.BytesIO(json.dumps(payload).encode()))
    assert check_latest_version() == "0.1.1"


def test_current_version_reports_already_up_to_date(monkeypatch, capsys):
    monkeypatch.setattr("sfaa.updater.check_latest_version", lambda: __version__)
    monkeypatch.setattr("sfaa.updater.update_package", lambda: pytest.fail("must not install an unchanged release"))
    assert run_update() == 0
    assert "Your SFAA is already up to date." in capsys.readouterr().out
