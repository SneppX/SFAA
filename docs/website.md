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

One-time repository setup is required: open **Settings → Pages** and set
**Build and deployment → Source** to **GitHub Actions**. The repository did not
have a Pages site configured when this deployment workflow was prepared. The
workflow safely skips deployment while Pages is disabled; it does not turn a
missing Pages configuration into a failed quality run. After the source setting
is enabled, the next successful Quality run on `main` deploys to
`https://ammar49-cyber.github.io/Skills-for-all-AI/`. The workflow must complete
successfully before the site can be described as live.
