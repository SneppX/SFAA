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

## Deployment

GitHub Pages or another free static host can serve this directory. Configure
the hosting source and verify the deployed URL before describing the website
as live. Update canonical URLs and the sitemap if the hosting URL changes.
