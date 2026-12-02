# SFAA website architecture

The static website in `website/` is the public discovery, documentation, and
release interface. The Git repository remains the canonical source of skill and
agent definitions.

## Build inputs and generated data

Run:

```bash
python scripts/build_website_catalog.py --root . --output website/data/catalog.json
```

The generated JSON index contains catalog records and current skill, agent, and
category totals. The homepage reads those totals at runtime instead of relying
on manually maintained counts. The catalog explorer uses the same generated
index.

## Pages

- `index.html`: project overview and current catalog totals.
- `catalog.html`: client-side catalog search and filters.
- `mcp.html`: local MCP installation and security boundaries.
- `releases.html`: release notes and assets loaded from the official GitHub
  Releases API.

Release metadata is rendered with DOM text APIs, not HTML injection. Asset
links are limited to HTTPS GitHub download hosts. If GitHub is unavailable, the
release page provides a canonical repository link and an explicit fallback.

## Deployment

The site is static and requires no database, server runtime, analytics, or paid
service. Generate the catalog index before deployment. The configured canonical
URL currently targets GitHub Pages; source files do not prove that Pages is
enabled or that a deployment is live.
