import { MAX_COMPOSED_CONTEXT_CHARS } from "../shared/constants";

export interface CatalogEntry {
  id: string;
  name: string;
  description: string;
  category: string;
  path: string;
  content: string;
}

export interface AgentEntry extends CatalogEntry {
  status: "experimental" | "stable" | "deprecated";
  required_skills: string[];
  optional_skills: string[];
}

export interface CatalogArtifact {
  schema_version: 1;
  catalog_version: string;
  counts: { skills: number; agents: number; categories: number };
  categories: Array<{ id: string; label: string }>;
  skills: CatalogEntry[];
  agents: AgentEntry[];
  sha256: string;
}

export interface SearchResult {
  id: string;
  name: string;
  description: string;
  category: string;
  status?: string;
}

const ID_PATTERN = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

export function isValidCatalogId(value: string): boolean {
  return ID_PATTERN.test(value);
}

export function findById<T extends CatalogEntry>(entries: T[], id: string): T | undefined {
  if (!isValidCatalogId(id)) return undefined;
  return entries.find((entry) => entry.id === id);
}

export function searchEntries<T extends CatalogEntry>(
  entries: T[],
  query: string,
  category?: string,
  limit = 20,
): Array<T & { score: number }> {
  const normalized = query.trim().toLowerCase();
  if (!normalized) return [];
  const terms = normalized.split(/\s+/).slice(0, 12);
  const normalizedCategory = category?.trim().toLowerCase();
  const matches: Array<T & { score: number }> = [];

  for (const entry of entries) {
    if (normalizedCategory && entry.category.toLowerCase() !== normalizedCategory) continue;
    const id = entry.id.toLowerCase();
    const name = entry.name.toLowerCase();
    const description = entry.description.toLowerCase();
    const content = entry.content.toLowerCase();
    const searchable = `${id} ${name} ${description} ${content}`;
    if (!terms.every((term) => searchable.includes(term))) continue;

    let score = 0;
    if (id === normalized) score += 100;
    if (name === normalized) score += 90;
    if (id.includes(normalized)) score += 50;
    if (name.includes(normalized)) score += 40;
    if (description.includes(normalized)) score += 20;
    for (const term of terms) {
      if (name.includes(term)) score += 8;
      else if (description.includes(term)) score += 4;
      else if (id.includes(term)) score += 6;
    }
    matches.push({ ...entry, score });
  }

  const boundedLimit = Math.max(1, Math.min(50, Math.trunc(limit)));
  return matches
    .sort((left, right) => right.score - left.score || (left.id < right.id ? -1 : left.id > right.id ? 1 : 0))
    .slice(0, boundedLimit);
}

export function composeAgentContext(
  agent: AgentEntry,
  skills: CatalogEntry[],
  includeOptional = false,
): { agent_id: string; skill_ids: string[]; content: string } {
  const requested = [
    ...agent.required_skills,
    ...(includeOptional ? agent.optional_skills : []),
  ];
  const uniqueIds = [...new Set(requested)];
  const byId = new Map(skills.map((skill) => [skill.id, skill]));
  const missing = uniqueIds.filter((id) => !byId.has(id));
  if (missing.length) {
    throw new Error(`Catalog integrity error: missing skill dependencies: ${missing.join(", ")}`);
  }

  const sections = [
    `# Specialist agent: ${agent.name}\n\n${agent.content}`,
    ...uniqueIds.map((id) => {
      const skill = byId.get(id)!;
      return `\n\n---\n\n# Required skill: ${skill.name}\n\n${skill.content}`;
    }),
  ];
  const content = sections.join("");
  if (content.length > MAX_COMPOSED_CONTEXT_CHARS) {
    throw new Error(
      `Composed context exceeds the ${MAX_COMPOSED_CONTEXT_CHARS}-character safety limit.`,
    );
  }
  return { agent_id: agent.id, skill_ids: uniqueIds, content };
}

export function toSearchResult(entry: CatalogEntry & { status?: string }): SearchResult {
  return {
    id: entry.id,
    name: entry.name,
    description: entry.description,
    category: entry.category,
    ...(entry.status ? { status: entry.status } : {}),
  };
}
