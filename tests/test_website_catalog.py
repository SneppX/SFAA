from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def test_website_catalog_builds_from_canonical_content(tmp_path: Path) -> None:
    output = tmp_path / "catalog.json"
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build_website_catalog.py"),
         "--root", str(ROOT), "--output", str(output)],
        check=True, capture_output=True, text=True,
    )
    payload = json.loads(output.read_text(encoding="utf-8"))
    assert payload["schema_version"] == 1
    assert payload["skills"] == sum(entry["kind"] == "skill" for entry in payload["entries"])
    assert payload["agents"] == sum(entry["kind"] == "agent" for entry in payload["entries"])
    assert payload["categories"] == 21
    assert any(entry["id"] == "binary-static-analysis" for entry in payload["entries"])
    assert f"Generated {len(payload['entries'])} catalog records" in result.stdout


def test_website_navigation_and_sitemap_include_installation_and_release_pages() -> None:
    root = Path(__file__).resolve().parents[1]
    homepage = (root / "website" / "index.html").read_text(encoding="utf-8")
    sitemap = (root / "website" / "sitemap.xml").read_text(encoding="utf-8")
    assert 'href="install.html"' in homepage
    assert 'href="releases.html"' in homepage
    assert "https://ammar49-cyber.github.io/Skills-for-all-AI/install.html" in sitemap
    assert "https://ammar49-cyber.github.io/Skills-for-all-AI/releases.html" in sitemap


def test_catalog_and_release_scripts_avoid_unsafe_html_and_external_links() -> None:
    root = Path(__file__).resolve().parents[1]
    catalog_script = (root / "website" / "catalog.js").read_text(encoding="utf-8")
    release_script = (root / "website" / "releases.js").read_text(encoding="utf-8")
    assert "safeSourceUrl" in catalog_script
    assert 'part === ".."' in catalog_script
    assert "innerHTML" not in catalog_script
    assert "innerHTML" not in release_script
    assert 'url.hostname === "github.com"' in release_script
    assert 'url.pathname.startsWith(releasePath + "download/")' in release_script
    assert 'params.get("category")' in catalog_script
