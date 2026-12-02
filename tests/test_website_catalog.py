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
    assert payload["skills"] == 173
    assert payload["agents"] == 170
    assert any(entry["id"] == "binary-static-analysis" for entry in payload["entries"])
    assert "Generated 343 catalog records" in result.stdout
