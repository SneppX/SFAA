# SFAA Website

The website is a static HTML, CSS, and JavaScript application. It has no server runtime, database, analytics, remote font dependency, or paid-service requirement.

## Local preview

From the repository root, generate the catalog index:

\`\`\`bash
python scripts/build_website_catalog.py --root . --output website/data/catalog.json
\`\`\`

Serve the \`website/\` directory with any static HTTP server. The catalog explorer reads the generated JSON index and performs filtering in the browser.

## Pages

- \`index.html\`: project overview and catalog totals.
- \`catalog.html\`: searchable skill and agent definitions.
- \`install.html\`: PyPI and OCI container installation instructions.
- \`mcp.html\`: optional MCP server setup and security boundary.
- \`releases.html\`: release metadata from GitHub.
- \`404.html\`: not-found page.

## Deployment

The \`Deploy website to GitHub Pages\` workflow deploys this directory after the repository Quality workflow passes. The separate legacy Pages workflow was removed so only the validated website artifact is deployed.
