"""Command-line interface for the SFAA SDK."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .api import SFAA
from .updater import update


def main(argv: list[str] | None = None) -> int:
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
    updater.add_argument("--check", "--no-install", dest="check", action="store_true", help="Check without installing")
    updater.add_argument("--channel", choices=("stable", "beta"), default="stable", help="Release channel (default: stable)")
    updater.add_argument("--version", dest="target_version", help="Install a specific published version")

    export = commands.add_parser("export", help="Export portable Markdown for agent hosts")
    export_commands = export.add_subparsers(dest="export_kind")

    export_skill_parser = export_commands.add_parser("skill", help="Export one skill")
    export_skill_parser.add_argument("entry_id")
    export_skill_parser.add_argument("--output", required=True, help="Destination directory")
    export_skill_parser.add_argument("--force", action="store_true", help="Replace an existing export")

    export_agent_parser = export_commands.add_parser("agent", help="Export one specialist agent")
    export_agent_parser.add_argument("entry_id")
    export_agent_parser.add_argument("--output", required=True, help="Destination directory")
    export_agent_parser.add_argument("--include-skills", action="store_true", help="Also export its declared skills")
    export_agent_parser.add_argument("--force", action="store_true", help="Replace existing exports")

    export_context_parser = export_commands.add_parser("context", help="Export composed agent context")
    export_context_parser.add_argument("entry_id")
    export_context_parser.add_argument("--output", required=True, help="Destination directory")
    export_context_parser.add_argument("--include-optional", action="store_true", help="Include optional skills")
    export_context_parser.add_argument("--force", action="store_true", help="Replace an existing export")

    export_copilot_parser = export_commands.add_parser(
        "copilot-agent", help="Export a least-privilege GitHub Copilot custom agent"
    )
    export_copilot_parser.add_argument("entry_id")
    export_copilot_parser.add_argument("--output", required=True, help="Destination repository root")
    export_copilot_parser.add_argument("--include-optional", action="store_true")
    export_copilot_parser.add_argument(
        "--target", choices=("github-copilot", "vscode"), default="github-copilot",
        help="Target Copilot cloud/CLI or the VS Code local harness",
    )
    export_copilot_parser.add_argument("--force", action="store_true")

    export_copilot_skill_parser = export_commands.add_parser(
        "copilot-skill", help="Export a GitHub Copilot project Agent Skill"
    )
    export_copilot_skill_parser.add_argument("entry_id")
    export_copilot_skill_parser.add_argument("--output", required=True, help="Destination repository root")
    export_copilot_skill_parser.add_argument("--force", action="store_true")

    commands.add_parser("version", help="Display the installed version")

    mcp = commands.add_parser("mcp", help="Run the optional Model Context Protocol server")
    mcp_commands = mcp.add_subparsers(dest="mcp_command")
    serve = mcp_commands.add_parser("serve", help="Start the read-only SFAA MCP server")
    serve.add_argument("--transport", choices=("stdio", "streamable-http"), default="stdio")
    serve.add_argument("--host", default="127.0.0.1", help="HTTP bind host; remote hosts are rejected")
    serve.add_argument("--port", type=int, default=8765)

    args = parser.parse_args(argv)

    if args.command in (None, "version"):
        print(f"SFAA {__version__}")
        return 0
    if args.command == "update":
        return update(check_only=args.check, channel=args.channel, target_version=args.target_version)
    if args.command == "export":
        if args.export_kind is None:
            export.print_help()
            return 0
        from .export import export_agent, export_agent_context, export_copilot_agent, export_copilot_skill, export_skill
        sdk = SFAA()
        try:
            if args.export_kind == "skill":
                outputs = [export_skill(sdk, args.entry_id, args.output, overwrite=args.force)]
            elif args.export_kind == "agent":
                outputs = export_agent(
                    sdk, args.entry_id, args.output,
                    include_skills=args.include_skills, overwrite=args.force,
                )
            elif args.export_kind == "context":
                outputs = [export_agent_context(
                    sdk, args.entry_id, args.output,
                    include_optional=args.include_optional, overwrite=args.force,
                )]
            elif args.export_kind == "copilot-agent":
                outputs = [export_copilot_agent(
                    sdk, args.entry_id, args.output,
                    include_optional=args.include_optional, target=args.target,
                    overwrite=args.force,
                )]
            else:
                outputs = [export_copilot_skill(
                    sdk, args.entry_id, args.output, overwrite=args.force,
                )]
        except (OSError, ValueError, LookupError) as exc:
            print(f"SFAA export error: {exc}", file=sys.stderr)
            return 2
        for output in outputs:
            print(output)
        return 0
    if args.command == "mcp":
        if args.mcp_command != "serve":
            mcp.print_help()
            return 0
        from .mcp.server import run_server
        try:
            run_server(transport=args.transport, host=args.host, port=args.port)
        except (RuntimeError, ValueError) as exc:
            print(f"SFAA MCP error: {exc}", file=sys.stderr)
            return 2
        return 0
    try:
        sdk = SFAA()
        if args.command == "list":
            entries = getattr(sdk, args.kind).list(category=args.category)
        elif args.command == "search":
            entries = getattr(sdk, args.kind).search(
                args.query, limit=args.limit, category=args.category
            )
        else:
            entry = (
                sdk.skills.get(args.entry_id)
                if args.kind == "skill"
                else sdk.agents.get(args.entry_id)
            )
            print(entry.content.rstrip())
            return 0
    except (OSError, ValueError, LookupError) as exc:
        print(f"SFAA error: {exc}", file=sys.stderr)
        return 2

    for entry in entries:
        print(f"{entry.id}\t{entry.name}\t[{entry.category}]\t{entry.description}")
    print(f"{len(entries)} result(s).", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
