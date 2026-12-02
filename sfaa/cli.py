"""Command-line interface for the SFAA SDK."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .api import SFAA
from .updater import update


def main() -> int:
    parser = argparse.ArgumentParser(prog="sfaa", description="Skills for All AI")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command")

    listing = commands.add_parser("list", help="List skills or agents")
    listing.add_argument("kind", choices=("skills", "agents"))
    listing.add_argument("--category")

    search = commands.add_parser("search", help="Search skills or agents")
    search.add_argument("kind", choices=("skills", "agents"))
    search.add_argument("query")
    search.add_argument("--limit", type=int, default=20)
    search.add_argument("--category")

    show = commands.add_parser("show", help="Display a skill or agent definition")
    show.add_argument("kind", choices=("skill", "agent"))
    show.add_argument("entry_id")

    updater = commands.add_parser("update", help="Check for and install SFAA updates")
    updater.add_argument("--check", action="store_true", help="Check without installing")
    updater.add_argument("--channel", choices=("stable", "beta"), default="stable")
    updater.add_argument("--version", dest="target_version", help="Install a specific published version")

    commands.add_parser("version", help="Display the installed version")
    args = parser.parse_args()

    if args.command in (None, "version"):
        print(f"SFAA {__version__}")
        return 0
    if args.command == "update":
        return update(check_only=args.check, channel=args.channel, target_version=args.target_version)
    sdk = SFAA()
    if args.command == "list":
        entries = getattr(sdk, args.kind).list(category=args.category)
    elif args.command == "search":
        entries = getattr(sdk, args.kind).search(args.query, limit=args.limit, category=args.category)
    else:
        entry = sdk.skills.get(args.entry_id) if args.kind == "skill" else sdk.agents.get(args.entry_id)
        print(entry.content.rstrip())
        return 0
    for entry in entries:
        print(f"{entry.id}\t{entry.name}\t[{entry.category}]\t{entry.description}")
    print(f"{len(entries)} result(s).", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
