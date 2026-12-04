"""Validate the static website and its generated catalog before deployment."""

from __future__ import annotations

import argparse
import json
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.ids: set[str] = set()
        self.title_seen = False
        self.lang_seen = False
        self.description_seen = False
        self.viewport_seen = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"] or "")
        if tag == "title":
            self.title_seen = True
        if tag == "html" and values.get("lang"):
            self.lang_seen = True
        if tag == "meta" and values.get("name") == "description" and values.get("content"):
            self.description_seen = True
        if tag == "meta" and values.get("name") == "viewport":
            self.viewport_seen = True
        for key in ("href", "src"):
            value = values.get(key)
            if value:
                self.links.append(value)


def verify(root: Path) -> list[str]:
    errors: list[str] = []
    site = root / "website"
    pages = ("index.html", "catalog.html", "install.html", "mcp.html", "releases.html", "404.html")
    for page in pages:
        path = site / page
        if not path.is_file():
            errors.append(f"Missing website page: {path.relative_to(root)}")
            continue
        parser = PageParser()
        parser.feed(path.read_text(encoding="utf-8"))
        if not parser.lang_seen:
            errors.append(f"{page}: missing html lang")
        if not parser.description_seen:
            errors.append(f"{page}: missing meta description")
        if not parser.viewport_seen:
            errors.append(f"{page}: missing viewport metadata")
        if not parser.title_seen:
            errors.append(f"{page}: missing title element")
        for link in parser.links:
            if link.startswith("#") and link[1:] not in parser.ids:
                errors.append(f"{page}: broken in-page anchor: {link}")
                continue
            parsed = urlparse(link)
            if parsed.scheme or link.startswith(("#", "mailto:", "tel:")):
                continue
            target = (site / parsed.path).resolve()
            if not target.is_relative_to(site.resolve()):
                errors.append(f"{page}: local path escapes website root: {link}")
            elif target.is_dir():
                if not (target / "index.html").is_file():
                    errors.append(f"{page}: local directory link has no index: {link}")
            elif not target.is_file():
                errors.append(f"{page}: broken local asset or page link: {link}")

    catalog_path = site / "data" / "catalog.json"
    if not catalog_path.is_file():
        errors.append("Missing generated website/data/catalog.json")
    else:
        try:
            catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
            entries = catalog["entries"]
            if catalog.get("schema_version") != 1 or not isinstance(entries, list):
                raise ValueError("unsupported schema or entries type")
            skill_count = sum(entry.get("kind") == "skill" for entry in entries)
            agent_count = sum(entry.get("kind") == "agent" for entry in entries)
            if catalog.get("skills") != skill_count or catalog.get("agents") != agent_count:
                errors.append("Catalog totals do not match the generated entries")
            if skill_count < 1 or agent_count < 1:
                errors.append("Catalog must contain at least one skill and one agent")
            seen: set[tuple[str, str]] = set()
            for entry in entries:
                key = (entry.get("kind", ""), entry.get("id", ""))
                if not all(key) or key in seen:
                    errors.append(f"Missing or duplicate catalog identity: {key}")
                seen.add(key)
                relative = entry.get("path", "")
                source = (root / relative).resolve()
                if not source.is_relative_to(root.resolve()) or not source.is_file():
                    errors.append(f"Catalog source path is invalid or missing: {relative}")
        except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
            errors.append(f"Malformed generated catalog: {exc}")

    sitemap = site / "sitemap.xml"
    try:
        tree = ET.parse(sitemap)
        namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        urls = {node.text for node in tree.findall(".//sm:loc", namespace)}
        expected = {
            "https://ammar49-cyber.github.io/Skills-for-all-AI/",
            *(f"https://ammar49-cyber.github.io/Skills-for-all-AI/{page}" for page in pages[1:5]),
        }
        if not expected.issubset(urls):
            errors.append("Sitemap is missing one or more canonical website pages")
    except (ET.ParseError, OSError) as exc:
        errors.append(f"Invalid sitemap.xml: {exc}")

    robots = site / "robots.txt"
    if not robots.is_file() or "Sitemap: https://ammar49-cyber.github.io/Skills-for-all-AI/sitemap.xml" not in robots.read_text(encoding="utf-8"):
        errors.append("robots.txt is missing the canonical sitemap declaration")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    root = args.root.resolve()
    errors = verify(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    catalog = json.loads((root / "website/data/catalog.json").read_text(encoding="utf-8"))
    print(
        f"Website verified: 6 pages, {catalog['skills']} skills, "
        f"{catalog['agents']} agents, {catalog['categories']} categories."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
