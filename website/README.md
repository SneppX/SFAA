# SFAA Website

Initial static website source. It uses HTML and CSS without a runtime backend.

Open `index.html` in a browser or serve this directory with a static file server.

Configure GitHub Pages or another free static host before enabling deployment automation. The canonical URL in the metadata must be updated if the final hosting URL differs. Source code is not evidence of a live deployment.

The current landing page displays a repository catalog snapshot. The searchable catalog explorer is available in catalog.html. Generate its index from canonical catalog data before hosting.


Generate the catalog index with `python scripts/build_website_catalog.py --root . --output website/data/catalog.json`.


The searchable catalog explorer is catalog.html; its generated index is created by scripts/build_website_catalog.py. The optional MCP integration guide is mcp.html.
