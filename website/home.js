"use strict";

(async () => {
  const fields = ["skills", "agents", "categories"];
  try {
    const response = await fetch("data/catalog.json", {
      headers: { Accept: "application/json" }
    });
    if (!response.ok) throw new Error("Catalog index unavailable");
    const catalog = await response.json();
    if (catalog.schema_version !== 1) throw new Error("Unsupported catalog schema");
    for (const field of fields) {
      const value = catalog[field];
      if (!Number.isSafeInteger(value) || value < 0) continue;
      for (const node of document.querySelectorAll(
        '[data-catalog-count="' + field + '"]'
      )) {
        node.textContent = value.toLocaleString();
      }
    }
  } catch {
    // The page remains usable when the generated catalog index is unavailable.
  }
})();
