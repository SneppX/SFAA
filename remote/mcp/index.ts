import {
  insufficientScope,
  OAuthResourceServer,
  type AuthorizationServerBinding,
} from "@cloudflare/workers-oauth-provider";
import { createMcpHandler } from "agents/mcp/server";
import catalogJson from "./catalog.json";
import { AUTH_ISSUER, MCP_RESOURCE } from "../shared/constants";
import { createSFAAServer } from "./server";
import type { CatalogArtifact } from "./catalog";

interface AuthProps {
  userId: string;
  githubLogin: string;
  displayName: string;
}

interface Env {
  AUTH_SERVER: AuthorizationServerBinding<AuthProps>;
}

const catalog = catalogJson as CatalogArtifact;
const mcpHandler = createMcpHandler(() => createSFAAServer(catalog));

export default new OAuthResourceServer<Env, AuthProps>({
  resourceMetadata: {
    resource: MCP_RESOURCE,
    authorization_servers: [AUTH_ISSUER],
  },
  requiredScopes: ["mcp:read"],
  validateToken: (env) => env.AUTH_SERVER.validateToken,
  handler: {
    fetch(request, env, ctx) {
      if (!ctx.auth.scope.includes("mcp:read")) {
        return insufficientScope(ctx.auth, ["mcp:read"]);
      }
      return mcpHandler(request, env, ctx);
    },
  },
});
