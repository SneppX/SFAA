# SFAA Website

The website is a static HTML, CSS, and JavaScript application with no server
runtime, database, analytics, or paid-service dependency.

## Local preview

From the repository root, generate the catalog index:

```bash
python scripts/build_website_catalog.py --root . --output website/data/catalog.json
```

Then serve the `website/` directory with any static HTTP server or open
`index.html` directly. The catalog explorer uses the generated local JSON
index. The release page reads public release metadata from the canonical GitHub
repository and shows an explicit fallback when that service is unavailable.

## Pages

- `index.html`: overview, engineering domains, and live catalog counts.
- `catalog.html`: searchable skill and agent catalog.
- `mcp.html`: MCP installation and security guidance.
- `releases.html`: release history and release assets.
- `404.html`: branded not-found page.
- `favicon.svg`: lightweight site icon.

## Deployment

The `Deploy website to GitHub Pages` workflow validates and deploys this
folder after the repository Quality workflow passes. Enable GitHub Pages once
under Settings → Pages → Source → GitHub Actions. Verify the published URL and
workflow result before describing the site as live.
