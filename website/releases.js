"use strict";

const statusNode = document.querySelector("#release-status");
const listNode = document.querySelector("#release-list");
const endpoint = "https://api.github.com/repos/ammar49-cyber/Skills-for-all-AI/releases?per_page=20";
const releasePath = "/ammar49-cyber/Skills-for-all-AI/releases/";

function addText(parent, tag, className, value) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  node.textContent = value;
  parent.append(node);
  return node;
}

function safeReleaseUrl(value) {
  try {
    const url = new URL(value);
    return url.protocol === "https:" && url.hostname === "github.com" &&
      url.pathname.startsWith(releasePath) ? url.href : null;
  } catch {
    return null;
  }
}

function safeAssetUrl(value) {
  try {
    const url = new URL(value);
    return url.protocol === "https:" && url.hostname === "github.com" &&
      url.pathname.startsWith(releasePath + "download/") ? url.href : null;
  } catch {
    return null;
  }
}

function releaseCard(release) {
  const card = document.createElement("article");
  card.className = "catalog-card";
  const title = addText(card, "h2", "", release.name || release.tag_name || "SFAA release");
  title.id = "release-" + String(release.tag_name || "").replace(/[^a-zA-Z0-9_-]/g, "");
  addText(card, "div", "catalog-category", [
    release.tag_name || "Unversioned",
    release.prerelease ? "Prerelease" : "Stable",
    release.published_at ? new Date(release.published_at).toLocaleDateString() : "Date unavailable"
  ].join(" · "));
  addText(card, "p", "", release.body || "No release notes were provided.");

  const links = document.createElement("p");
  const releaseHref = safeReleaseUrl(release.html_url);
  if (releaseHref) {
    const notes = document.createElement("a");
    notes.href = releaseHref;
    notes.target = "_blank";
    notes.rel = "noopener noreferrer";
    notes.textContent = "Open release notes ↗";
    links.append(notes);
  }

  for (const asset of Array.isArray(release.assets) ? release.assets : []) {
    if (!asset || typeof asset.name !== "string") continue;
    const href = safeAssetUrl(asset.browser_download_url);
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
    const response = await fetch(endpoint, {
      headers: { Accept: "application/vnd.github+json" },
      cache: "no-cache"
    });
    if (!response.ok) throw new Error("Release metadata unavailable");
    const releases = await response.json();
    if (!Array.isArray(releases)) throw new Error("Malformed release response");

    listNode.replaceChildren();
    if (releases.length === 0) {
      addText(listNode, "p", "catalog-empty", "No public SFAA releases have been published yet.");
      statusNode.textContent = "No releases published yet.";
      return;
    }

    for (const release of releases) listNode.append(releaseCard(release));
    statusNode.textContent = releases.length + " recent release(s) loaded from the official repository.";
  } catch {
    statusNode.textContent = "Live release metadata is temporarily unavailable.";
    listNode.replaceChildren();
    addText(listNode, "p", "catalog-empty", "Open the canonical GitHub Releases page to view release information.");
  }
}

loadReleases();
