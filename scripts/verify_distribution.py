"""Verify package archives and offline catalog access."""

from __future__ import annotations

import os
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path


EXPECTED_SKILLS = 194
EXPECTED_AGENTS = 183


def main() -> int:
    dist = Path("dist")
    wheels = list(dist.glob("*.whl"))
    sdists = list(dist.glob("*.tar.gz"))
    if len(wheels) != 1 or len(sdists) != 1:
        raise SystemExit("Expected exactly one wheel and one source archive in dist/")
    with zipfile.ZipFile(wheels[0]) as archive:
        names = archive.namelist()
        skills = [name for name in names if "/data/skills/" in name and name.endswith("/SKILL.md")]
        agents = [name for name in names if "/data/agents/" in name and name.endswith(".md")]
        required = [
            "sfaa/__init__.py", "sfaa/api.py", "sfaa/cli.py", "sfaa/export.py",
            "sfaa/data/catalog/categories.json", "sfaa/data/LICENSE",
            "sfaa/data/LICENSE-CONTENT",
        ]
        missing = [name for name in required if name not in names]
        if missing or len(skills) != EXPECTED_SKILLS or len(agents) != EXPECTED_AGENTS:
            raise SystemExit(
                f"Wheel catalog incomplete: {len(skills)} skills, {len(agents)} agents; missing={missing}"
            )
    with tarfile.open(sdists[0], "r:gz") as archive:
        names = archive.getnames()
        if not any(name.endswith("/skills/reverse-engineering/binary-static-analysis/SKILL.md") for name in names):
            raise SystemExit("Source archive is missing reverse-engineering skill content")
        if not any(name.endswith("/agents/reverse-engineering/reverse-engineering-specialist.md") for name in names):
            raise SystemExit("Source archive is missing reverse-engineering agent content")
    with tempfile.TemporaryDirectory(prefix="sfaa-wheel-test-") as temporary:
        target = Path(temporary) / "site"
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "--no-deps", "--target", str(target), str(wheels[0])],
            check=True,
        )
        environment = os.environ.copy()
        environment["PYTHONPATH"] = str(target)
        probe = (
            "from sfaa import SFAA; sdk=SFAA(); "
            f"assert len(sdk.skills.list()) == {EXPECTED_SKILLS}; "
            f"assert len(sdk.agents.list()) == {EXPECTED_AGENTS}; "
            "assert sdk.skills.get('binary-static-analysis')"
        )
        subprocess.run([sys.executable, "-c", probe], cwd=temporary, env=environment, check=True)
    print(
        f"Verified {wheels[0].name}: {EXPECTED_SKILLS} skills, {EXPECTED_AGENTS} agents; "
        "offline wheel and source archive checks passed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
