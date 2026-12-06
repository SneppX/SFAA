import { McpServer } from "@modelcontextprotocol/server";
import { getMcpAuthContext } from "agents/mcp/server";
import { z } from "zod";
import {
  composeAgentContext,
  findById,
  searchEntries,
  toSearchResult,
  type CatalogArtifact,
} from "./catalog";

interface AuthProps {
  userId: string;
  githubLogin: string;
  displayName: string;
}

function jsonResult(value: unknown) {
  return { content: [{ type: "text" as const, text: JSON.stringify(value, null, 2) }] };
}

function errorResult(message: string) {
  return { isError: true, content: [{ type: "text" as const, text: message }] };
}

const readOnly = {
  readOnlyHint: true,
  destructiveHint: false,
  idempotentHint: true,
  openWorldHint: false,
};

export function createSFAAServer(catalog: CatalogArtifact): McpServer {
  const props = getMcpAuthContext()?.props as AuthProps | undefined;
  if (!props || typeof props.userId !== "string" || typeof props.githubLogin !== "string") {
    throw new Error("Authenticated SFAA account context is missing.");
  }

  const server = new McpServer({ name: "SFAA Remote Catalog", version: catalog.catalog_version });

  server.registerTool(
    "search_skills",
    {
      description: "Search SFAA's validated skill catalog. Returns metadata and stable IDs.",
      inputSchema: z.object({
        query: z.string().min(1).max(200),
        category: z.string().max(80).optional(),
        limit: z.number().int().min(1).max(50).optional(),
      }),
      annotations: readOnly,
    },
    async ({ query, category, limit }) =>
      jsonResult(searchEntries(catalog.skills, query, category, limit).map(toSearchResult)),
  );

  server.registerTool(
    "get_skill",
    {
      description: "Retrieve the complete Markdown source for one skill by stable ID.",
      inputSchema: z.object({ skill_id: z.string().min(1).max(120) }),
      annotations: readOnly,
    },
    async ({ skill_id }) => {
      const skill = findById(catalog.skills, skill_id);
      return skill ? jsonResult(skill) : errorResult("Skill not found.");
    },
  );

  server.registerTool(
    "search_agents",
    {
      description: "Search SFAA specialist agents. Returns metadata, status, and stable IDs.",
      inputSchema: z.object({
        query: z.string().min(1).max(200),
        category: z.string().max(80).optional(),
        limit: z.number().int().min(1).max(50).optional(),
      }),
      annotations: readOnly,
    },
    async ({ query, category, limit }) =>
      jsonResult(searchEntries(catalog.agents, query, category, limit).map(toSearchResult)),
  );

  server.registerTool(
    "get_agent",
    {
      description: "Retrieve one specialist agent's Markdown source and skill dependencies.",
      inputSchema: z.object({ agent_id: z.string().min(1).max(120) }),
      annotations: readOnly,
    },
    async ({ agent_id }) => {
      const agent = findById(catalog.agents, agent_id);
      return agent ? jsonResult(agent) : errorResult("Agent not found.");
    },
  );

  server.registerTool(
    "get_agent_skills",
    {
      description: "List required and optional skill dependencies for a specialist agent.",
      inputSchema: z.object({ agent_id: z.string().min(1).max(120) }),
      annotations: readOnly,
    },
    async ({ agent_id }) => {
      const agent = findById(catalog.agents, agent_id);
      return agent
        ? jsonResult({ agent_id: agent.id, required: agent.required_skills, optional: agent.optional_skills })
        : errorResult("Agent not found.");
    },
  );

  server.registerTool(
    "compose_agent_context",
    {
      description: "Compose an agent and its required skills into bounded Markdown context.",
      inputSchema: z.object({
        agent_id: z.string().min(1).max(120),
        include_optional: z.boolean().optional(),
      }),
      annotations: readOnly,
    },
    async ({ agent_id, include_optional }) => {
      const agent = findById(catalog.agents, agent_id);
      if (!agent) return errorResult("Agent not found.");
      try {
        return {
          content: [{ type: "text" as const, text: composeAgentContext(agent, catalog.skills, include_optional).content }],
        };
      } catch (error) {
        return errorResult(error instanceof Error ? error.message : "Unable to compose context.");
      }
    },
  );

  server.registerTool(
    "list_categories",
    {
      description: "List SFAA catalog categories.",
      inputSchema: z.object({}),
      annotations: readOnly,
    },
    async () => jsonResult(catalog.categories),
  );

  server.registerTool(
    "get_catalog_summary",
    {
      description: "Return SFAA catalog counts, version, and integrity digest.",
      inputSchema: z.object({}),
      annotations: readOnly,
    },
    async () =>
      jsonResult({
        catalog_version: catalog.catalog_version,
        counts: catalog.counts,
        sha256: catalog.sha256,
        read_only: true,
        authenticated_account: true,
      }),
  );

  server.registerTool(
    "get_my_account",
    {
      description: "Return the authenticated SFAA account identity for this MCP connection.",
      inputSchema: z.object({}),
      annotations: readOnly,
    },
    async () => jsonResult({
      user_id: props.userId,
      github_login: props.githubLogin,
      display_name: props.displayName,
    }),
  );

  return server;
}
