# SFAA Remote MCP Platform

This directory contains two Cloudflare Workers:

- **`sfaa-auth`** — OAuth 2.1 authorization server. GitHub is the upstream identity provider. OAuth client consent is required before redirecting to GitHub.
- **`sfaa-mcp`** — authenticated, read-only Streamable HTTP MCP resource server. It validates access tokens through a Cloudflare Service Binding to `sfaa-auth`.

## Endpoints

- MCP endpoint: `https://sfaa-mcp.sneppx.workers.dev/mcp`
- Authorization issuer: `https://sfaa-auth.sneppx.workers.dev`
- GitHub OAuth callback: `https://sfaa-auth.sneppx.workers.dev/callback`

The endpoint is shared, but access tokens and grants are per user and OAuth client. Share the endpoint URL, never a bearer token. The initial server exposes read-only catalog tools only.

## Identity setup

The Cloudflare OAuth KV namespace `sfaa-oauth` has been created for this service and is bound only to the authorization Worker.

Before enabling sign-in, create a GitHub OAuth App:

1. Open GitHub Settings → Developer settings → OAuth Apps.
2. Application name: `SFAA Remote MCP`.
3. Homepage URL: `https://sneppx.github.io/SFAA/`.
4. Authorization callback URL: `https://sfaa-auth.sneppx.workers.dev/callback`.
5. Keep the client secret private.

Set the credentials as Cloudflare Worker secrets; never commit them:

~~~bash
npx wrangler secret put GITHUB_CLIENT_ID --config auth/wrangler.jsonc
npx wrangler secret put GITHUB_CLIENT_SECRET --config auth/wrangler.jsonc
~~~

The Worker requests only GitHub's `read:user` scope. It stores the GitHub numeric user ID and public login in encrypted OAuth grant properties; it does not retain the GitHub access token or request repository access.

## Build and test

From this directory:

~~~bash
npm install
npm run catalog:build
npm run typecheck
npm test
npm run build:auth
npm run build:mcp
~~~

The catalog artifact is generated from the validated canonical repository and is intentionally ignored by Git. Build it before running Wrangler.

## Deploy

Deploy the authorization Worker first, then the MCP Worker:

~~~bash
npm run catalog:build
npx wrangler deploy --config auth/wrangler.jsonc
npx wrangler deploy --config mcp/wrangler.jsonc
~~~

The MCP Worker calls the authorization Worker through a Service Binding; token validation stays within Cloudflare. The Workers are configured for the existing `sneppx.workers.dev` subdomain and free-tier resources. Free-tier limits still apply.

## Security boundaries

- OAuth 2.1 authorization code flow with PKCE.
- Dynamic Client Registration and Client ID Metadata Documents supported by the OAuth provider.
- Per-client consent page with HTML escaping, anti-framing, browser-bound single-use consent handle, and upstream state binding supplied by the OAuth provider.
- Exact resource audience and `mcp:read` scope enforcement.
- No bearer tokens in URL query parameters.
- No shell, filesystem, repository write, agent execution, or model inference tools.
- No GitHub repository permission is requested.
- GitHub OAuth secrets are Cloudflare secrets, not source files.
- Query strings are redacted in Worker invocation logs.

The account identity and MCP connection flow are implemented here. A self-service web dashboard, private collections, token-management UI, and broader account settings are separate follow-on work; do not describe them as shipped until implemented and tested.
