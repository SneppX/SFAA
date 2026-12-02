# Python SDK

SFAA provides a read-only Python API for searching and retrieving its complete catalog.

## Install

~~~bash
python -m pip install sfaa
~~~

The package build bundles skills, agents, category metadata, schemas, and evaluation data into the wheel. Catalog access works offline after installation.

## Quick start

~~~python
from sfaa import SFAA

catalog = SFAA()
matches = catalog.search("reverse engineering", kind="skills")
agent = catalog.get("reverse-engineering-specialist", kind="agents")

for skill in matches:
    print(skill.id, skill.description)

print(agent.content)
~~~

## API

- SFAA(root=None) opens bundled data by default. Pass a repository path to inspect a source checkout.
- catalog.list("skills" or "agents", category=None) returns entries.
- catalog.search(query, kind="skills", limit=20) performs deterministic local search.
- catalog.get(entry_id, kind="skills") returns the full Markdown definition or raises CatalogError.
- catalog.categories() returns category metadata.

The initial API is read-only. It does not execute agent instructions, load third-party tools, or make network requests.
