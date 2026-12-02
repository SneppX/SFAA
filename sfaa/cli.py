"""SFAA command-line interface."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .api import CatalogError, SFAA


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="sfaa", description="Discover and use Skills for All AI resources.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command")
    for command in ("search", "list"):
        command_parser = sub.add_parser(command)
        command_parser.add_argument("kind", choices=("skills", "agents"))
        if command == "search":
            command_parser.add_argument("query")
            command_parser.add_argument("--limit", type=int, default=20)
        else:
            command_parser.add_argument("--category")
    show = sub.add_parser("show")
    show.add_argument("kind", choices=("skill", "agent"))
    show.add_argument("entry_id")
    update = sub.add_parser("update", help="check for and install official SFAA updates")
    update.add_argument("--check", action="store_true", help="check for updates without installing")
    update.add_argument("--channel", choices=("stable", "beta"), default="stable")
    sub.add_parser("catalog", help="show catalog counts and categories")
    sub.add_parser("validate", help="run the source repository validator")
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    if args.command == "update":
        if args.channel != "stable":
            print("The beta update channel is not published yet.")
            return 2
        from .updater import run_update
        return run_update(check_only=args.check)
    if args.command == "validate":
        from skills_for_all.cli import main as legacy_main
        original = sys.argv
        try:
            tail = sys.argv[2:] if argv is None else argv[1:]
            sys.argv = ["skills-for-all", "validate", *tail]
            return legacy_main()
        finally:
            sys.argv = original
    catalog = SFAA()
    if args.command == "show":
        try:
            entry = catalog.get(args.entry_id, "skills" if args.kind == "skill" else "agents")
        except CatalogError as exc:
            print(str(exc), file=sys.stderr)
            return 2
        print(entry.content)
        return 0
    if args.command == "catalog":
        print(json.dumps({"version": __version__, "skills": len(catalog.list("skills")),
                          "agents": len(catalog.list("agents")), "categories": catalog.categories()}, indent=2))
        return 0
    entries = catalog.list(args.kind, args.category) if args.command == "list" else catalog.search(args.query, args.kind, args.limit)
    for entry in entries:
        print(f"{entry.id}\t{entry.name}\t{entry.description}")
    if not entries:
        print("No matching entries found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
