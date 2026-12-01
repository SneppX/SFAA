"""Command-line interface for validating entries and generating catalogs."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from skills_for_all.validator import validate_repository


def main() -> int:
    parser = argparse.ArgumentParser(prog="skills-for-all")
    parser.add_argument(
        "command", choices=("validate", "catalog"), nargs="?", default="validate"
    )
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()

    report = validate_repository(args.root)
    if args.command == "validate":
        for issue in report["issues"]:
            print(f"{issue['severity']}: {issue['path']}: {issue['message']}")
        print(
            f"Validated {report['skills']} skills and {report['agents']} agents; "
            f"{len(report['issues'])} issue(s)."
        )
        return 1 if any(i["severity"] == "error" for i in report["issues"]) else 0

    if any(issue["severity"] == "error" for issue in report["issues"]):
        print("Catalog generation blocked: fix validation errors first.")
        return 1

    catalog = {
        "schema_version": 1,
        "skills": report["skill_entries"],
        "agents": report["agent_entries"],
    }
    output = args.root / "catalog" / "index.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
