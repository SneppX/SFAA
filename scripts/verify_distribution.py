"""Verify package archives and exercise the installed CLI offline."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import sysconfig
import tarfile
import tempfile
import zipfile
from pathlib import Path


EXPECTED_SKILLS = 220
EXPECTED_AGENTS = 220


def _run_cli(arguments: list[str], *, environment: dict[str, str], cwd: Path) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        [sys.executable, "-S", "-m", "sfaa.cli", *arguments],
        cwd=cwd,
        env=environment,
        check=False,
        capture_output=True,
        text=True,
        timeout=30,
    )
    if result.returncode != 0:
        command = " ".join(arguments)
        raise SystemExit(
            f"Installed CLI command failed ({result.returncode}): sfaa {command}\n"
            f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
        )
    return result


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
        workspace = Path(temporary)
        target = workspace / "site"
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "--no-deps", "--target", str(target), str(wheels[0])],
            check=True,
            timeout=120,
        )
        environment = os.environ.copy()
        environment["PYTHONPATH"] = os.pathsep.join((str(target), sysconfig.get_paths()["purelib"]))
        probe = (
            "from sfaa import SFAA; sdk=SFAA(); "
            f"assert len(sdk.skills.list()) == {EXPECTED_SKILLS}; "
            f"assert len(sdk.agents.list()) == {EXPECTED_AGENTS}; "
            "assert sdk.skills.get('binary-static-analysis')"
        )
        subprocess.run(
            [sys.executable, "-S", "-c", probe],
            cwd=workspace,
            env=environment,
            check=True,
            timeout=30,
        )

        smoke_commands = [
            ["--version"],
            ["version"],
            ["list", "skills", "--limit", "1"],
            ["list", "agents", "--limit", "1"],
            ["search", "skills", "binary static analysis", "--limit", "1", "--json"],
            ["search", "agents", "reverse engineering", "--limit", "1"],
            ["show", "skill", "binary-static-analysis"],
            ["show", "agent", "reverse-engineering-specialist", "--json"],
            ["categories", "--json"],
            ["stats", "--json"],
            ["doctor"],
            ["mcp"],
        ]
        for command in smoke_commands:
            result = _run_cli(command, environment=environment, cwd=workspace)
            if "--json" in command:
                json.loads(result.stdout)

        export_root = workspace / "exports"
        agent_export_root = workspace / "agent-exports"
        context_export_root = workspace / "context-exports"
        copilot_export_root = workspace / "copilot-exports"
        _run_cli(
            ["export", "skill", "binary-static-analysis", "--output", str(export_root)],
            environment=environment,
            cwd=workspace,
        )
        _run_cli(
            ["export", "agent", "reverse-engineering-specialist", "--include-skills", "--output", str(agent_export_root)],
            environment=environment,
            cwd=workspace,
        )
        _run_cli(
            ["export", "context", "reverse-engineering-specialist", "--output", str(context_export_root)],
            environment=environment,
            cwd=workspace,
        )
        _run_cli(
            ["export", "copilot-agent", "ai-agent-safety-engineer", "--output", str(copilot_export_root)],
            environment=environment,
            cwd=workspace,
        )
        _run_cli(
            ["export", "copilot-skill", "binary-static-analysis", "--output", str(copilot_export_root)],
            environment=environment,
            cwd=workspace,
        )
        expected_exports = [
            export_root / "skills" / "binary-static-analysis" / "SKILL.md",
            agent_export_root / "agents" / "reverse-engineering-specialist.md",
            agent_export_root / "skills" / "binary-static-analysis" / "SKILL.md",
            context_export_root / "contexts" / "reverse-engineering-specialist.md",
            copilot_export_root / ".github" / "agents" / "ai-agent-safety-engineer.agent.md",
            copilot_export_root / ".github" / "skills" / "binary-static-analysis" / "SKILL.md",
        ]
        missing_exports = [str(path) for path in expected_exports if not path.is_file()]
        if missing_exports:
            raise SystemExit(f"CLI export smoke test did not create expected files: {missing_exports}")

        venv = workspace / "cli-venv"
        subprocess.run([sys.executable, "-m", "venv", str(venv)], check=True, timeout=60)
        if os.name == "nt":
            venv_python = venv / "Scripts" / "python.exe"
            sfaa_executable = venv / "Scripts" / "sfaa.exe"
        else:
            venv_python = venv / "bin" / "python"
            sfaa_executable = venv / "bin" / "sfaa"
        subprocess.run(
            [str(venv_python), "-m", "pip", "install", "--disable-pip-version-check", str(wheels[0])],
            check=True,
            timeout=180,
        )
        entrypoint_commands = [
            ["--version"],
            ["version"],
            ["list", "skills", "--limit", "1"],
            ["list", "agents", "--limit", "1"],
            ["search", "skills", "binary static analysis", "--limit", "1"],
            ["search", "agents", "reverse engineering", "--limit", "1"],
            ["show", "skill", "binary-static-analysis"],
            ["show", "agent", "reverse-engineering-specialist", "--json"],
            ["categories", "--json"],
            ["stats", "--json"],
            ["doctor"],
            ["mcp"],
        ]
        for command in entrypoint_commands:
            result = subprocess.run(
                [str(sfaa_executable), *command],
                cwd=workspace,
                check=False,
                capture_output=True,
                text=True,
                timeout=30,
            )
            if result.returncode != 0:
                raise SystemExit(
                    f"Installed console script failed ({result.returncode}): sfaa {' '.join(command)}\n"
                    f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
                )

    print(
        f"Verified {wheels[0].name}: {EXPECTED_SKILLS} skills, {EXPECTED_AGENTS} agents; "
        "offline SDK, module CLI, doctor diagnostics, installed console script, exports, and source archive checks passed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
