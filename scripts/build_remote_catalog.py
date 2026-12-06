"""Build a deterministic, validated catalog artifact for remote MCP consumers."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from sfaa import SFAA, __version__
from skills_for_all.validator import validate_repository


def build_catalog_payload(root: Path) -> dict[str, Any]:
    """Validate and serialize the canonical catalog without executing definitions."""
    root = Path(root).expanduser().resolve()
    report = validate_repository(root)
    errors = [issue for issue in report["issues"] if issue["severity"] == "error"]
    if errors:
        details = "; ".join(
            f"{issue['path']}: {issue['message']}" for issue in errors[:20]
        )
        if len(errors) > 20:
            details += f"; and {len(errors) - 20} more validation errors"
        raise ValueError(f"Refusing to export an invalid SFAA catalog: {details}")

    sdk = SFAA(root)
    skills = [
        {
            "id": entry.id,
            "name": entry.name,
            "description": entry.description,
            "category": entry.category,
            "path": entry.path,
            "content": entry.content,
        }
        for entry in sdk.skills.list()
    ]

    agents = []
    for entry in sdk.agents.list():
        dependencies = sdk.agent_skills(entry.id)
        agents.append(
            {
                "id": entry.id,
                "name": entry.name,
                "description": entry.description,
                "category": entry.category,
                "path": entry.path,
                "status": entry.metadata["status"],
                "required_skills": dependencies["required"],
                "optional_skills": dependencies["optional"],
                "content": entry.content,
            }
        )

    skills.sort(key=lambda item: item["id"])
    agents.sort(key=lambda item: item["id"])
    categories = sorted(sdk.categories(), key=lambda item: item["id"])

    payload: dict[str, Any] = {
        "schema_version": 1,
        "catalog_version": __version__,
        "counts": {
            "skills": len(skills),
            "agents": len(agents),
            "categories": len(categories),
        },
        "categories": categories,
        "skills": skills,
        "agents": agents,
    }
    canonical = json.dumps(
        payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    payload["sha256"] = hashlib.sha256(canonical).hexdigest()
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, default=Path("remote/mcp/catalog.json"))
    args = parser.parse_args()

    payload = build_catalog_payload(args.root)
    output = args.output if args.output.is_absolute() else args.root / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        "Generated validated remote catalog: "
        f"{payload['counts']['skills']} skills, "
        f"{payload['counts']['agents']} agents, "
        f"{payload['counts']['categories']} categories "
        f"({payload['sha256']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
