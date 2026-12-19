"""Command-line interface for the SFAA SDK."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .api import SFAA
from .updater import doctor, update


def _entry_payload(entry, *, include_content: bool = False) -> dict:
    payload = {
        "id": entry.id,
        "name": entry.name,
        "description": entry.description,
        "kind": entry.kind,
        "category": entry.category,
        "path": entry.path,
    }
    if include_content:
        payload["content"] = entry.content
        payload["metadata"] = entry.metadata
    return payload


def _print_entries(entries, *, as_json: bool) -> None:
    if as_json:
        print(json.dumps([_entry_payload(entry) for entry in entries], indent=2, ensure_ascii=False))
        return
    for entry in entries:
        print(f"{entry.id}\t{entry.name}\t[{entry.category}]\t{entry.description}")
    print(f"{len(entries)} result(s).", file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="sfaa", description="Skills for All AI")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command")

    listing = commands.add_parser("list", help="List skills or agents")
    listing.add_argument("kind", choices=("skills", "agents"))
    listing.add_argument("--category")
    listing.add_argument("--limit", type=int, help="Limit output to 1–200 entries")
    listing.add_argument("--json", action="store_true", help="Emit machine-readable JSON")

    search = commands.add_parser("search", help="Search skills or agents")
    search.add_argument("kind", choices=("skills", "agents"))
    search.add_argument("query")
    search.add_argument("--limit", type=int, default=20)
    search.add_argument("--category")
    search.add_argument("--json", action="store_true", help="Emit machine-readable JSON")

    show = commands.add_parser("show", help="Display a skill or agent definition")
    show.add_argument("kind", choices=("skill", "agent"))
    show.add_argument("entry_id")
    show.add_argument("--json", action="store_true", help="Emit metadata and content as JSON")

    categories = commands.add_parser("categories", help="List catalog categories")
    categories.add_argument("--json", action="store_true", help="Emit machine-readable JSON")

    stats = commands.add_parser("stats", help="Display catalog counts and version")
    stats.add_argument("--json", action="store_true", help="Emit machine-readable JSON")

    updater = commands.add_parser("update", help="Check for and install SFAA updates")
    updater.add_argument("--check", "--no-install", dest="check", action="store_true", help="Check without installing")
    updater.add_argument("--channel", choices=("stable", "beta"), default="stable", help="Release channel (default: stable)")
    updater.add_argument("--version", dest="target_version", help="Install a specific published version")

    doctor_parser = commands.add_parser(
        "doctor", help="Diagnose the local SFAA installation and updater support"
    )
    doctor_parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON")

    completion = commands.add_parser(
        "completion", help="Print shell completion code for Bash, Zsh, or PowerShell"
    )
    completion.add_argument("shell", choices=("bash", "zsh", "powershell"))

    related = commands.add_parser(
        "related", help="Find related skills and agents using catalog metadata"
    )
    related.add_argument("kind", choices=("skill", "agent"))
    related.add_argument("entry_id")
    related.add_argument("--limit", type=int, default=10, help="Maximum results (1–100)")
    related.add_argument("--json", action="store_true", help="Emit machine-readable JSON")

    dependencies = commands.add_parser(
        "dependencies", help="Inspect an agent's required and optional skill dependencies"
    )
    dependencies.add_argument("agent_id")
    dependencies.add_argument("--json", action="store_true", help="Emit machine-readable JSON")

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
    if args.command == "doctor":
        return doctor(as_json=args.json)
    if args.command == "completion":
        from .completions import completion_script

        print(completion_script(args.shell), end="")
        return 0

    if args.command == "export":
        if args.export_kind is None:
            export.print_help()
            return 0
        try:
            from .export import (
                export_agent,
                export_agent_context,
                export_copilot_agent,
                export_copilot_skill,
                export_skill,
            )

            sdk = SFAA()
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
        except (OSError, ValueError, LookupError, RuntimeError) as exc:
            print(f"SFAA export error: {exc}", file=sys.stderr)
            return 2
        for output in outputs:
            print(output)
        return 0

    if args.command == "mcp":
        if args.mcp_command != "serve":
            mcp.print_help()
            return 0
        try:
            from .mcp.server import run_server

            run_server(transport=args.transport, host=args.host, port=args.port)
        except (OSError, RuntimeError, ValueError) as exc:
            print(f"SFAA MCP error: {exc}", file=sys.stderr)
            return 2
        return 0

    try:
        sdk = SFAA()
        if args.command == "related":
            entries = sdk.related_entries(args.entry_id, kind=args.kind, limit=args.limit)
            _print_entries(entries, as_json=args.json)
            return 0
        if args.command == "dependencies":
            resolved = sdk.agent_dependencies(args.agent_id)
            payload = {
                group: [_entry_payload(entry) for entry in resolved[group]]
                for group in ("required", "optional")
            }
            if args.json:
                print(json.dumps(payload, indent=2, ensure_ascii=False))
            else:
                print(f"Agent: {args.agent_id}")
                for group in ("required", "optional"):
                    print(f"{group.title()} skills:")
                    if not payload[group]:
                        print("  (none)")
                    for entry in payload[group]:
                        print(f"  {entry['id']}\t{entry['name']}\t[{entry['category']}]")
            return 0
        if args.command == "list":
            if args.limit is not None and not 1 <= args.limit <= 200:
                raise ValueError("limit must be between 1 and 200.")
            entries = getattr(sdk, args.kind).list(category=args.category)
            if args.limit is not None:
                entries = entries[:args.limit]
            _print_entries(entries, as_json=args.json)
            return 0
        if args.command == "search":
            entries = getattr(sdk, args.kind).search(
                args.query, limit=args.limit, category=args.category
            )
            _print_entries(entries, as_json=args.json)
            return 0
        if args.command == "show":
            collection = sdk.skills if args.kind == "skill" else sdk.agents
            entry = collection.get(args.entry_id)
            if args.json:
                print(json.dumps(_entry_payload(entry, include_content=True), indent=2, ensure_ascii=False))
            else:
                print(entry.content.rstrip())
            return 0
        if args.command == "categories":
            items = sdk.categories()
            if args.json:
                print(json.dumps(items, indent=2, ensure_ascii=False))
            else:
                for item in items:
                    print(f"{item.get('id', '')}\t{item.get('label', '')}")
                print(f"{len(items)} category(ies).", file=sys.stderr)
            return 0
        if args.command == "stats":
            summary = {
                "version": __version__,
                "skills": len(sdk.skills.list()),
                "agents": len(sdk.agents.list()),
                "categories": len(sdk.categories()),
                "offline_catalog": True,
            }
            if args.json:
                print(json.dumps(summary, indent=2, sort_keys=True))
            else:
                print(
                    f"SFAA {summary['version']}\n"
                    f"Skills: {summary['skills']}\n"
                    f"Agents: {summary['agents']}\n"
                    f"Categories: {summary['categories']}\n"
                    "Catalog: offline"
                )
            return 0
    except (OSError, ValueError, LookupError, RuntimeError) as exc:
        print(f"SFAA error: {exc}", file=sys.stderr)
        return 2

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
