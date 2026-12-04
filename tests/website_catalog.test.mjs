import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import test from "node:test";
import vm from "node:vm";

const source = await readFile(new URL("../website/catalog.js", import.meta.url), "utf8");
const catalog = JSON.parse(
  await readFile(new URL("../website/data/catalog.json", import.meta.url), "utf8")
);

class Element {
  constructor(tag = "div") {
    this.tagName = tag.toUpperCase();
    this.children = [];
    this.listeners = new Map();
    this.className = "";
    this.textContent = "";
    this.value = "";
    this.href = "";
    this.type = "";
    this.rel = "";
    this.target = "";
  }

  get options() {
    return this.children;
  }

  append(...nodes) {
    this.children.push(...nodes);
  }

  replaceChildren(...nodes) {
    this.children = [...nodes];
    this.textContent = "";
  }

  addEventListener(name, callback) {
    this.listeners.set(name, callback);
  }

  dispatch(name) {
    const callback = this.listeners.get(name);
    assert.ok(callback, `Expected a ${name} event listener`);
    callback();
  }
}

async function boot(data = catalog, search = "") {
  const nodes = {
    "#catalog-search": new Element("input"),
    "#catalog-kind": new Element("select"),
    "#catalog-category": new Element("select"),
    "#catalog-count": new Element("span"),
    "#catalog-results": new Element("section")
  };
  const document = {
    querySelector(selector) {
      assert.ok(nodes[selector], `Unexpected selector: ${selector}`);
      return nodes[selector];
    },
    createElement(tag) {
      return new Element(tag);
    }
  };
  const context = {
    document,
    window: { location: { search } },
    URL,
    URLSearchParams,
    fetch: async () => ({ ok: true, json: async () => data })
  };
  vm.runInNewContext(source, context, { filename: "website/catalog.js" });
  await new Promise(resolve => setImmediate(resolve));
  return nodes;
}

function cards(results) {
  return results.children.filter(child => child.className === "catalog-card");
}

function loadMore(results) {
  const button = results.children.find(child => child.className === "catalog-load-more");
  assert.ok(button, "Expected a Load more button");
  button.dispatch("click");
}

test("catalog progressively exposes every entry instead of truncating at an arbitrary limit", async () => {
  const nodes = await boot();
  assert.equal(cards(nodes["#catalog-results"]).length, 60);
  assert.match(nodes["#catalog-count"].textContent, /showing 60/);
  for (let expected = 120; expected < catalog.entries.length; expected += 60) {
    loadMore(nodes["#catalog-results"]);
    assert.equal(cards(nodes["#catalog-results"]).length, Math.min(expected, catalog.entries.length));
  }
  while (nodes["#catalog-results"].children.some(child => child.className === "catalog-load-more")) {
    loadMore(nodes["#catalog-results"]);
  }
  assert.equal(cards(nodes["#catalog-results"]).length, catalog.entries.length);
  assert.equal(nodes["#catalog-results"].children.some(child => child.className === "catalog-load-more"), false);
});

test("homepage deep links preselect skill and agent catalog filters", async () => {
  const skills = await boot(catalog, "?kind=skill");
  assert.equal(skills["#catalog-kind"].value, "skill");
  assert.equal(cards(skills["#catalog-results"]).length, 60);
  assert.match(skills["#catalog-count"].textContent, new RegExp(catalog.skills.toString()));

  const agents = await boot(catalog, "?kind=agent");
  assert.equal(agents["#catalog-kind"].value, "agent");
  assert.equal(cards(agents["#catalog-results"]).length, 60);
  assert.match(agents["#catalog-count"].textContent, new RegExp(catalog.agents.toString()));
});

test("category deep links select a category and constrain catalog results", async () => {
  const category = catalog.entries.find(entry => entry.kind === "skill").category;
  const nodes = await boot(catalog, "?category=" + encodeURIComponent(category));
  assert.equal(nodes["#catalog-category"].value, category);
  const results = cards(nodes["#catalog-results"]);
  assert.ok(results.length > 0);
  assert.ok(results.every(card =>
    card.children[1].textContent === category.replaceAll("-", " ")
  ));
});

test("search and filters reset pagination and update visible results", async () => {
  const nodes = await boot();
  loadMore(nodes["#catalog-results"]);
  assert.equal(cards(nodes["#catalog-results"]).length, 120);

  nodes["#catalog-kind"].value = "agent";
  nodes["#catalog-kind"].dispatch("change");
  assert.equal(cards(nodes["#catalog-results"]).length, 60);
  assert.match(nodes["#catalog-count"].textContent, new RegExp(catalog.agents.toString()));

  nodes["#catalog-search"].value = "compiler";
  nodes["#catalog-search"].dispatch("input");
  assert.equal(cards(nodes["#catalog-results"]).length <= 60, true);
  assert.doesNotMatch(nodes["#catalog-count"].textContent, new RegExp(catalog.agents.toString()));
});

test("catalog content is rendered as text, not interpreted as markup", async () => {
  const data = structuredClone(catalog);
  data.entries[0].description = '<img src=x onerror="alert(1)">';
  const nodes = await boot(data);
  const description = cards(nodes["#catalog-results"])[0].children[2];
  assert.equal(description.textContent, '<img src=x onerror="alert(1)">');
  assert.equal(Object.hasOwn(description, "innerHTML"), false);
});

test("malformed or unsafe catalog paths fail closed", async () => {
  const data = structuredClone(catalog);
  data.entries[0].path = "../../README.md";
  const nodes = await boot(data);
  assert.equal(nodes["#catalog-count"].textContent, "Catalog unavailable");
  assert.match(nodes["#catalog-results"].textContent, /generated catalog index is not available/);
});
