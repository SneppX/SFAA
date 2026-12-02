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
    parser.add_argument(
        "--json",
        action="store_true",
        help="emit a machine-readable JSON report (validate command only)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="treat validation warnings as failures",
    )
    args = parser.parse_args()

    if args.json and args.command != "validate":
        parser.error("--json is only supported with the validate command")

    report = validate_repository(args.root)
    blocking_issues = [
        issue
        for issue in report["issues"]
        if issue["severity"] == "error"
        or (args.strict and issue["severity"] == "warning")
    ]

    if args.command == "validate":
        if args.json:
            print(json.dumps(report, indent=2, sort_keys=True))
        else:
            for issue in report["issues"]:
                print(f"{issue['severity']}: {issue['path']}: {issue['message']}")
            print(
                f"Validated {report['skills']} skills and {report['agents']} agents; "
                f"{len(report['issues'])} issue(s)."
            )
        return 1 if blocking_issues else 0

    if blocking_issues:
        print("Catalog generation blocked: fix validation errors and strict-mode warnings first.")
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
