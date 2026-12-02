"""Verify wheel contents and exercise bundled catalog access outside the checkout."""

from __future__ import annotations

import os
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path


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
        required = ["sfaa/__init__.py", "sfaa/api.py", "sfaa/cli.py", "sfaa/data/catalog/categories.json",
                    "sfaa/data/LICENSE", "sfaa/data/LICENSE-CONTENT"]
        missing = [name for name in required if name not in names]
        if missing or len(skills) != 173 or len(agents) != 170:
            raise SystemExit(f"Wheel catalog incomplete: {len(skills)} skills, {len(agents)} agents; missing={missing}")
    with tarfile.open(sdists[0], "r:gz") as archive:
        names = archive.getnames()
        if not any(name.endswith("/skills/cybersecurity/defensive-security-review/SKILL.md") for name in names):
            raise SystemExit("Source archive is missing canonical skill content")
        if not any(name.endswith("/agents/reverse-engineering/reverse-engineering-specialist.md") for name in names):
            raise SystemExit("Source archive is missing specialist agent content")
    with tempfile.TemporaryDirectory(prefix="sfaa-wheel-test-") as temp:
        target = Path(temp) / "site"
        subprocess.run([sys.executable, "-m", "pip", "install", "--no-deps", "--target", str(target), str(wheels[0])], check=True)
        env = os.environ.copy()
        env["PYTHONPATH"] = str(target)
        probe = "from sfaa import SFAA; c=SFAA(); assert len(c.skills.list()) == 173; assert len(c.agents.list()) == 170; c.skills.get('binary-static-analysis')"
        subprocess.run([sys.executable, "-c", probe], cwd=temp, env=env, check=True)
    print(f"Verified {wheels[0].name}: 173 skills, 170 agents; offline installed catalog and source archive passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
