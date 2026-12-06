import { describe, expect, it } from "vitest";
import {
  composeAgentContext,
  findById,
  isValidCatalogId,
  searchEntries,
  type AgentEntry,
  type CatalogEntry,
} from "../mcp/catalog";

const skills: CatalogEntry[] = [
  {
    id: "memory-safety",
    name: "Memory Safety",
    description: "Review ownership and bounds.",
    category: "systems-programming",
    path: "skills/systems-programming/memory-safety/SKILL.md",
    content: "# Memory safety",
  },
  {
    id: "network-protocols",
    name: "Network Protocols",
    description: "Design secure network protocols.",
    category: "networking",
    path: "skills/networking/network-protocols/SKILL.md",
    content: "# Network protocols",
  },
];

const agent: AgentEntry = {
  id: "systems-engineer",
  name: "Systems Engineer",
  description: "Design and verify systems software.",
  category: "systems",
  path: "agents/systems/systems-engineer.md",
  content: "# Systems engineer",
  status: "experimental",
  required_skills: ["memory-safety"],
  optional_skills: ["network-protocols"],
};

describe("remote catalog queries", () => {
  it("rejects malformed catalog identifiers", () => {
    expect(isValidCatalogId("memory-safety")).toBe(true);
    expect(isValidCatalogId("../secrets")).toBe(false);
    expect(isValidCatalogId("a/b")).toBe(false);
    expect(findById(skills, "../secrets")).toBeUndefined();
  });

  it("searches every term, filters categories, and bounds results", () => {
    expect(searchEntries(skills, "memory bounds")[0]?.id).toBe("memory-safety");
    expect(searchEntries(skills, "memory", "networking")).toHaveLength(0);
    expect(searchEntries(skills, "protocol", undefined, 500)).toHaveLength(1);
    expect(searchEntries(skills, "   ")).toHaveLength(0);
  });

  it("composes required skills and excludes optional skills by default", () => {
    const result = composeAgentContext(agent, skills);
    expect(result.skill_ids).toEqual(["memory-safety"]);
    expect(result.content).toContain("Memory safety");
    expect(result.content).not.toContain("Network protocols");
  });

  it("includes optional skills only when explicitly requested", () => {
    const result = composeAgentContext(agent, skills, true);
    expect(result.skill_ids).toEqual(["memory-safety", "network-protocols"]);
    expect(result.content).toContain("Network protocols");
  });

  it("fails closed when a declared dependency is missing", () => {
    expect(() => composeAgentContext(agent, [])).toThrow("missing skill dependencies");
  });
});
