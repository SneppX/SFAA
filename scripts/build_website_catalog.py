"""Generate a compact searchable website catalog from canonical entries."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from sfaa import SFAA


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, default=Path("website/data/catalog.json"))
    args = parser.parse_args()
    catalog = SFAA(args.root)
    records = []
    for kind in ("skills", "agents"):
        for entry in catalog.list(kind):
            parts = Path(entry.path).parts
            records.append({
                "id": entry.id,
                "kind": kind[:-1],
                "name": entry.name,
                "description": entry.description,
                "category": parts[1] if len(parts) > 2 else "uncategorized",
                "path": entry.path,
            })
    payload = {
        "schema_version": 1,
        "skills": sum(item["kind"] == "skill" for item in records),
        "agents": sum(item["kind"] == "agent" for item in records),
        "entries": records,
    }
    output = args.output if args.output.is_absolute() else args.root / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(records)} catalog records at {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
