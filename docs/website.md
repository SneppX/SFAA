# SFAA Website

The website is a dependency-light static application in the website directory. It reads a generated JSON catalog rather than maintaining a second manually curated inventory.

## Build the catalog

~~~bash
python scripts/build_website_catalog.py --root . --output website/data/catalog.json
~~~

Serve the website directory with any static file server. The website has no required backend, database, analytics service, or paid API.

## Hosting

The initial hosting target is GitHub Pages. Enable Pages from repository settings using GitHub Actions after reviewing the generated static output and repository Pages configuration. The website build and catalog generation are tested in CI; deployment is intentionally separate until Pages is enabled.

The canonical catalog remains the repository content. Website search metadata is generated from the same source entries.
