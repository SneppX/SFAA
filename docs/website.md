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
service. The `Deploy website to GitHub Pages` workflow runs only after the
`Quality` workflow succeeds on `main` (or by an explicit workflow dispatch). It
generates the catalog JSON, validates all local page and asset references, and
deploys the `website/` directory as a Pages artifact. GitHub Actions permissions
are scoped to the build and deployment jobs, and third-party actions are pinned
to immutable commit SHAs.

The repository's Pages source is configured for **GitHub Actions**.
The deployment workflow completed successfully on 2026-12-06 for the current
`main` snapshot, publishing the static site at
`https://sneppx.github.io/SFAA/`. The successful run is recorded in GitHub
Actions as deployment run [#47606787226](https://github.com/SneppX/SFAA/actions/runs/47606787226).
Future deployment claims must be based on the workflow result for the exact
commit being described.
