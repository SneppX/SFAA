"""Command-line interface for validating entries and generating catalogs."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from skills_for_all.coverage import coverage_report
from skills_for_all.dependencies import dependency_report
from skills_for_all.evaluation import evaluate_results
from skills_for_all.evaluation_pack import evaluation_pack
from skills_for_all.validator import validate_repository


def main() -> int:
    parser = argparse.ArgumentParser(prog="skills-for-all")
    parser.add_argument(
        "command", choices=("validate", "catalog", "evaluate", "coverage", "dependencies", "evaluation-pack"), nargs="?", default="validate"
    )
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument(
        "--json",
        action="store_true",
        help="emit a machine-readable JSON report (validate command only)",
    )
    parser.add_argument("--results", type=Path, help="evaluation result manifest (evaluate command only)")
    parser.add_argument("--cases", type=Path, help="evaluation case manifest (defaults to <root>/evaluations/cases.json)")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="treat validation warnings as failures",
    )
    args = parser.parse_args()

    if args.json and args.command != "validate":
        parser.error("--json is only supported with the validate command")

    if args.command == "evaluation-pack":
        if args.strict or args.results is not None:
            parser.error("--strict and --results are not supported with evaluation-pack")
        cases_path = args.cases or (args.root / "evaluations" / "cases.json")
        if args.cases is not None and not cases_path.is_absolute():
            cases_path = args.root / cases_path
        report = evaluation_pack(cases_path)
        print(json.dumps(report, indent=2, sort_keys=True))
        return 1 if report["errors"] else 0

    if args.command == "dependencies":
        if args.strict:
            parser.error("--strict is not supported with dependencies")
        report = dependency_report(args.root)
        print(json.dumps(report, indent=2, sort_keys=True))
        return 1 if report["errors"] else 0

    if args.command == "coverage":
        if args.strict:
            parser.error("--strict is not supported with coverage")
        report = coverage_report(args.root)
        print(json.dumps(report, indent=2, sort_keys=True))
        return 1 if report["errors"] else 0

    if args.command == "evaluate":
        if args.results is None:
            parser.error("evaluate requires --results")
        if args.strict:
            parser.error("--strict is not supported with evaluate")
        cases_path = args.cases or (args.root / "evaluations" / "cases.json")
        if args.cases is not None and not cases_path.is_absolute():
            cases_path = args.root / cases_path
        results_path = args.results if args.results.is_absolute() else args.root / args.results
        report = evaluate_results(cases_path, results_path)
        print(json.dumps(report, indent=2, sort_keys=True))
        return 1 if report["errors"] else 0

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
