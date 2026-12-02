"""Generate website search data from the canonical SFAA catalog."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from sfaa import SFAA


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, default=Path("website/data/catalog.json"))
    args = parser.parse_args()
    sdk = SFAA(args.root)
    records = []
    for collection in (sdk.skills, sdk.agents):
        for entry in collection.list():
            records.append({
                "id": entry.id,
                "kind": entry.kind,
                "name": entry.name,
                "description": entry.description,
                "category": entry.category,
                "path": entry.path,
            })
    records.sort(key=lambda item: (item["kind"], item["category"], item["id"]))
    payload = {
        "schema_version": 1,
        "skills": sum(item["kind"] == "skill" for item in records),
        "agents": sum(item["kind"] == "agent" for item in records),
        "categories": len(sdk.categories()),
        "entries": records,
    }
    output = args.output if args.output.is_absolute() else args.root / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(records)} catalog records at {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
