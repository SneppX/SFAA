"use strict";

const elements = {
  search: document.querySelector("#catalog-search"),
  kind: document.querySelector("#catalog-kind"),
  category: document.querySelector("#catalog-category"),
  count: document.querySelector("#catalog-count"),
  results: document.querySelector("#catalog-results")
};
const PAGE_SIZE = 60;
const state = {
  entries: [],
  query: "",
  kind: "all",
  category: "all",
  visibleLimit: PAGE_SIZE
};
const sourceBase = "https://github.com/ammar49-cyber/Skills-for-all-AI/blob/main/";

function safeSourceUrl(path) {
  if (typeof path !== "string" || path.includes("\\") || path.startsWith("/")) return null;
  const parts = path.split("/");
  if (parts.some(part => !part || part === "." || part === "..")) return null;
  if (!/^(skills|agents)\/[a-z0-9_-]+(?:\/[a-zA-Z0-9_-]+)*\.md$/.test(path)) return null;
  return new URL(path, sourceBase).href;
}

function validEntry(entry) {
  return entry && typeof entry === "object" &&
    (entry.kind === "skill" || entry.kind === "agent") &&
    ["id", "name", "description", "category"].every(key =>
      typeof entry[key] === "string" && entry[key].length > 0
    ) && safeSourceUrl(entry.path) !== null;
}

function createText(tag, className, value) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  node.textContent = value;
  return node;
}

function render() {
  const query = state.query.trim().toLowerCase();
  const matches = state.entries.filter(entry =>
    (state.kind === "all" || entry.kind === state.kind) &&
    (state.category === "all" || entry.category === state.category) &&
    (!query || [entry.id, entry.name, entry.description, entry.category]
      .join(" ").toLowerCase().includes(query))
  );
  const visible = matches.slice(0, state.visibleLimit);
  elements.count.textContent = matches.length.toLocaleString() +
    (matches.length > visible.length
      ? " matching entries (showing " + visible.length + ")"
      : " matching entries");
  elements.results.replaceChildren();

  if (!visible.length) {
    elements.results.append(
      createText("p", "catalog-empty", "No matching definitions. Try another term or remove a filter.")
    );
    return;
  }

  for (const entry of visible) {
    const card = document.createElement("article");
    card.className = "catalog-card";
    const head = document.createElement("div");
    head.className = "catalog-card-head";
    head.append(
      createText("h2", "", entry.name),
      createText("span", "catalog-type", entry.kind)
    );
    const category = createText(
      "div", "catalog-category", entry.category.replaceAll("-", " ")
    );
    const description = createText("p", "", entry.description);
    const link = document.createElement("a");
    link.href = safeSourceUrl(entry.path);
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.textContent = "View source file ↗";
    card.append(head, category, description, link);
    elements.results.append(card);
  }

  if (matches.length > visible.length) {
    const more = document.createElement("button");
    more.type = "button";
    more.className = "catalog-load-more";
    more.textContent = "Load " + Math.min(PAGE_SIZE, matches.length - visible.length) + " more";
    more.addEventListener("click", () => {
      state.visibleLimit = Math.min(matches.length, state.visibleLimit + PAGE_SIZE);
      render();
    });
    elements.results.append(more);
  }
}

elements.search.addEventListener("input", () => {
  state.query = elements.search.value;
  state.visibleLimit = PAGE_SIZE;
  render();
});
elements.kind.addEventListener("change", () => {
  state.kind = elements.kind.value;
  state.visibleLimit = PAGE_SIZE;
  render();
});
elements.category.addEventListener("change", () => {
  state.category = elements.category.value;
  state.visibleLimit = PAGE_SIZE;
  render();
});

const params = new URLSearchParams(window.location.search);
const requestedKind = params.get("kind");
const requestedCategory = params.get("category");
const requestedQuery = params.get("q");
if (requestedKind === "skill" || requestedKind === "agent") {
  state.kind = requestedKind;
  elements.kind.value = requestedKind;
}
if (requestedQuery) {
  state.query = requestedQuery;
  elements.search.value = requestedQuery;
}

fetch("data/catalog.json", { headers: { Accept: "application/json" } })
  .then(response => {
    if (!response.ok) throw new Error("Catalog index not found");
    return response.json();
  })
  .then(data => {
    if (data.schema_version !== 1 || !Array.isArray(data.entries) ||
        !data.entries.every(validEntry)) {
      throw new Error("Unsupported or malformed catalog index");
    }
    state.entries = data.entries;
    for (const value of [...new Set(state.entries.map(entry => entry.category))].sort()) {
      const option = document.createElement("option");
      option.value = value;
      option.textContent = value.replaceAll("-", " ");
      elements.category.append(option);
    }
    if (requestedCategory &&
        [...elements.category.options].some(option => option.value === requestedCategory)) {
      state.category = requestedCategory;
      elements.category.value = requestedCategory;
    }
    render();
  })
  .catch(() => {
    elements.count.textContent = "Catalog unavailable";
    elements.results.textContent =
      "The generated catalog index is not available. Browse the canonical repository instead.";
  });
