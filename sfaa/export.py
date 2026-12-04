"""Portable, explicit export of SFAA skills and agent context."""

from __future__ import annotations

import os
from pathlib import Path
import tempfile

import yaml

from .api import SFAA


def _destination(root: str | Path, relative: Path, *, overwrite: bool) -> Path:
    """Resolve one safe destination beneath an explicit output directory."""
    if relative.is_absolute() or any(part in {"", ".", ".."} for part in relative.parts):
        raise ValueError("Export paths must be relative and cannot traverse parent directories.")

    destination_root = Path(root).expanduser()
    destination_root.mkdir(parents=True, exist_ok=True)
    destination_root = destination_root.resolve(strict=True)
    if not destination_root.is_dir():
        raise NotADirectoryError(destination_root)

    parent = destination_root
    for component in relative.parts[:-1]:
        parent = parent / component
        if parent.is_symlink():
            raise ValueError(f"Refusing to write through a symbolic link: {parent}")
        if parent.exists():
            if not parent.is_dir():
                raise NotADirectoryError(parent)
        else:
            parent.mkdir()

    destination = parent / relative.name
    if destination.is_symlink():
        raise ValueError(f"Refusing to replace a symbolic link: {destination}")
    if destination.exists():
        if not destination.is_file():
            raise IsADirectoryError(destination)
        if not overwrite:
            raise FileExistsError(
                f"Export already exists: {destination}; pass overwrite=True to replace it"
            )
    return destination


def _write_export(root: str | Path, relative: Path, content: str, *, overwrite: bool) -> Path:
    """Atomically write one Markdown file after validating its destination."""
    destination = _destination(root, relative, overwrite=overwrite)
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
            prefix=".sfaa-export-",
            suffix=".tmp",
            dir=destination.parent,
            delete=False,
        ) as temporary:
            temporary.write(content.rstrip() + "\n")
            temporary_path = Path(temporary.name)
        os.replace(temporary_path, destination)
    except Exception:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
        raise
    return destination


def export_skill(
    sdk: SFAA,
    skill_id: str,
    output_dir: str | Path,
    *,
    overwrite: bool = False,
) -> Path:
    """Export one skill in a portable Markdown skill-directory layout."""
    entry = sdk.skills.get(skill_id)
    return _write_export(
        output_dir,
        Path("skills") / entry.id / "SKILL.md",
        entry.content,
        overwrite=overwrite,
    )


def export_agent(
    sdk: SFAA,
    agent_id: str,
    output_dir: str | Path,
    *,
    include_skills: bool = False,
    overwrite: bool = False,
) -> list[Path]:
    """Export one agent and optionally its declared required and optional skills."""
    agent = sdk.agents.get(agent_id)
    exports: list[tuple[Path, str]] = [
        (Path("agents") / f"{agent.id}.md", agent.content)
    ]
    if include_skills:
        references = sdk.agent_skills(agent.id)
        skill_ids = dict.fromkeys(references["required"] + references["optional"])
        for skill_id in skill_ids:
            skill = sdk.skills.get(skill_id)
            exports.append(
                (Path("skills") / skill.id / "SKILL.md", skill.content)
            )

    # Validate every destination before writing the first file, so a known
    # collision or symlink cannot leave a half-exported agent bundle.
    for relative, _ in exports:
        _destination(output_dir, relative, overwrite=overwrite)
    return [
        _write_export(output_dir, relative, content, overwrite=overwrite)
        for relative, content in exports
    ]


def export_agent_context(
    sdk: SFAA,
    agent_id: str,
    output_dir: str | Path,
    *,
    include_optional: bool = False,
    overwrite: bool = False,
) -> Path:
    """Export composed agent and skill instructions as one portable Markdown file."""
    agent = sdk.agents.get(agent_id)
    context = sdk.compose_agent_context(agent.id, include_optional=include_optional)
    return _write_export(
        output_dir,
        Path("contexts") / f"{agent.id}.md",
        context,
        overwrite=overwrite,
    )



def export_copilot_agent(
    sdk: SFAA,
    agent_id: str,
    output_dir: str | Path,
    *,
    include_optional: bool = False,
    target: str = "github-copilot",
    overwrite: bool = False,
) -> Path:
    """Export a least-privilege GitHub Copilot or VS Code custom-agent profile."""
    if target not in {"github-copilot", "vscode"}:
        raise ValueError("target must be 'github-copilot' or 'vscode'.")
    agent = sdk.agents.get(agent_id)
    prompt = sdk.compose_agent_context(agent.id, include_optional=include_optional)
    if len(prompt) > 30_000:
        raise ValueError(
            "Composed agent prompt exceeds GitHub Copilot's 30,000-character limit."
        )
    frontmatter = yaml.safe_dump(
        {
            "name": agent.name,
            "description": agent.description,
            "target": target,
            "tools": [],
        },
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
    ).rstrip()
    content = f"---\n{frontmatter}\n---\n\n{prompt.rstrip()}\n"
    return _write_export(
        output_dir,
        Path(".github") / "agents" / f"{agent.id}.agent.md",
        content,
        overwrite=overwrite,
    )



def export_copilot_skill(
    sdk: SFAA,
    skill_id: str,
    output_dir: str | Path,
    *,
    overwrite: bool = False,
) -> Path:
    """Export one skill using GitHub Copilot's project Agent Skills layout."""
    skill = sdk.skills.get(skill_id)
    if len(skill.id) > 64:
        raise ValueError("GitHub Copilot skill names must not exceed 64 characters.")
    if len(skill.description) > 1024:
        raise ValueError("GitHub Copilot skill descriptions must not exceed 1,024 characters.")
    frontmatter_data = {
        "name": skill.id,
        "description": skill.description,
    }
    license_name = skill.metadata.get("license")
    if isinstance(license_name, str) and license_name.strip():
        frontmatter_data["license"] = license_name
    frontmatter = yaml.safe_dump(
        frontmatter_data,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
    ).rstrip()
    content = f"---\n{frontmatter}\n---\n\n{skill.body}\n"
    return _write_export(
        output_dir,
        Path(".github") / "skills" / skill.id / "SKILL.md",
        content,
        overwrite=overwrite,
    )
