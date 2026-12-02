"use strict";
const statusNode = document.querySelector("#release-status");
const listNode = document.querySelector("#release-list");
const releasesEndpoint = "https://api.github.com/repos/ammar49-cyber/Skills-for-all-AI/releases?per_page=20";

function addText(parent, tag, className, value) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  node.textContent = value;
  parent.append(node);
  return node;
}

function safeReleaseAssetUrl(value) {
  try {
    const url = new URL(value);
    return url.protocol === "https:" && ["github.com", "objects.githubusercontent.com"].includes(url.hostname)
      ? url.href : null;
  } catch {
    return null;
  }
}

function renderRelease(release) {
  const card = document.createElement("article");
  card.className = "catalog-card";
  const heading = addText(card, "h2", "", release.name || release.tag_name || "SFAA release");
  heading.id = "release-" + String(release.tag_name || "").replace(/[^a-zA-Z0-9_-]/g, "");
  addText(card, "div", "catalog-category", [
    release.tag_name || "Unversioned",
    release.prerelease ? "Prerelease" : "Stable",
    release.published_at ? new Date(release.published_at).toLocaleDateString() : "Publication date unavailable"
  ].join(" · "));
  addText(card, "p", "", release.body || "No release notes were provided.");
  const links = document.createElement("p");
  const notes = document.createElement("a");
  notes.href = release.html_url;
  notes.target = "_blank";
  notes.rel = "noopener noreferrer";
  notes.textContent = "Open release notes ↗";
  links.append(notes);
  for (const asset of Array.isArray(release.assets) ? release.assets : []) {
    const href = safeReleaseAssetUrl(asset.browser_download_url);
    if (!href) continue;
    const link = document.createElement("a");
    link.href = href;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.textContent = " · " + asset.name;
    links.append(link);
  }
  card.append(links);
  return card;
}

async function loadReleases() {
  try {
    const response = await fetch(releasesEndpoint, {
      headers: { Accept: "application/vnd.github+json" },
      cache: "no-cache"
    });
    if (!response.ok) throw new Error("GitHub returned HTTP " + response.status);
    const releases = await response.json();
    if (!Array.isArray(releases)) throw new Error("Release response was malformed");
    listNode.replaceChildren();
    if (releases.length === 0) {
      addText(listNode, "p", "catalog-empty", "No public SFAA releases have been published yet.");
      statusNode.textContent = "No releases published yet.";
      return;
    }
    for (const release of releases) listNode.append(renderRelease(release));
    statusNode.textContent = releases.length + " recent release(s) loaded from the official repository.";
  } catch {
    statusNode.textContent = "Live release metadata is temporarily unavailable.";
    listNode.replaceChildren();
    addText(listNode, "p", "catalog-empty", "Open the canonical GitHub Releases page to view the latest release information.");
  }
}

loadReleases();
