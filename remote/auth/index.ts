import {
  AuthorizationError,
  authorizationErrorRedirect,
  OAuthAuthorizationServer,
} from "@cloudflare/workers-oauth-provider";
import { WorkerEntrypoint } from "cloudflare:workers";
import { renderConsentPage } from "./consent";
import { buildGitHubAuthorizeUrl, createPkceChallenge } from "./github";
import { AUTH_ISSUER, MCP_RESOURCE, SUPPORTED_SCOPES } from "../shared/constants";

interface Env {
  OAUTH_KV: KVNamespace;
  GITHUB_CLIENT_ID: string;
  GITHUB_CLIENT_SECRET: string;
  GITHUB_CALLBACK_URL: string;
  GITHUB_TOKEN_URL?: string;
  GITHUB_USER_URL?: string;
}

interface UpstreamState {
  verifier: string;
}

const authorizationServer = new OAuthAuthorizationServer<Env>({
  issuer: AUTH_ISSUER,
  resources: [MCP_RESOURCE],
  scopesSupported: [...SUPPORTED_SCOPES],
  clientIdMetadataDocumentEnabled: true,
  clientRegistrationEndpoint: "/oauth/register",
});

function textResponse(message: string, status: number): Response {
  return new Response(message, {
    status,
    headers: {
      "Content-Type": "text/plain; charset=utf-8",
      "Cache-Control": "no-store",
      "X-Content-Type-Options": "nosniff",
    },
  });
}

async function authorize(request: Request, env: Env): Promise<Response> {
  const oauth = authorizationServer.getOAuthApi(env);
  try {
    if (request.method === "GET") {
      if (!env.GITHUB_CLIENT_ID || !env.GITHUB_CLIENT_SECRET || !env.GITHUB_CALLBACK_URL) {
        return textResponse("SFAA GitHub sign-in is not configured yet.", 503);
      }
      const authRequest = await oauth.parseAuthRequest(request);
      const details = await oauth.describeConsent(authRequest);
      const consent = await oauth.beginConsent(authRequest);
      const headers = new Headers(consent.headers);
      headers.set("Content-Type", "text/html; charset=utf-8");
      headers.set("Cache-Control", "no-store");
      headers.set("X-Content-Type-Options", "nosniff");
      return new Response(renderConsentPage(details, consent.handle), { headers });
    }

    if (request.method === "POST") {
      const form = await request.formData();
      const handle = String(form.get("handle") ?? "");
      if (form.get("decision") !== "approve") {
        const denied = await oauth.denyConsent(request, handle);
        return new Response(null, { status: 302, headers: denied.headers });
      }

      const scope = form.getAll("scope").map(String);
      if (!scope.includes("mcp:read")) {
        return textResponse("The required mcp:read permission was not approved.", 400);
      }
      if (!env.GITHUB_CLIENT_ID || !env.GITHUB_CLIENT_SECRET || !env.GITHUB_CALLBACK_URL) {
        return textResponse("SFAA GitHub sign-in is not configured yet.", 503);
      }

      const approved = await oauth.approveConsent(request, handle, { scope });
      const verifier = crypto.randomUUID() + crypto.randomUUID();
      const upstream = await oauth.beginUpstream(approved.request, {
        data: { verifier } satisfies UpstreamState,
        headers: approved.headers,
      });
      const authorizeUrl = buildGitHubAuthorizeUrl({
        clientId: env.GITHUB_CLIENT_ID,
        callbackUrl: env.GITHUB_CALLBACK_URL,
        state: upstream.state,
        codeChallenge: await createPkceChallenge(verifier),
      });
      upstream.headers.set("Location", authorizeUrl);
      return new Response(null, { status: 302, headers: upstream.headers });
    }

    return new Response("Method not allowed", {
      status: 405,
      headers: { Allow: "GET, POST" },
    });
  } catch (error) {
    if (error instanceof AuthorizationError && error.redirectTo) {
      return Response.redirect(error.redirectTo, 302);
    }
    if (error instanceof AuthorizationError) return textResponse(error.description, 400);
    throw error;
  }
}

async function callback(request: Request, env: Env): Promise<Response> {
  const oauth = authorizationServer.getOAuthApi(env);
  try {
    const { request: original, data, headers } =
      await oauth.finishUpstream<UpstreamState>(request);
    const callbackUrl = new URL(request.url);
    if (callbackUrl.searchParams.has("error")) {
      headers.set("Location", authorizationErrorRedirect(original, "access_denied"));
      return new Response(null, { status: 302, headers });
    }

    const code = callbackUrl.searchParams.get("code");
    if (!code || !data?.verifier) return textResponse("Invalid GitHub callback.", 400);
    if (!env.GITHUB_CLIENT_ID || !env.GITHUB_CLIENT_SECRET || !env.GITHUB_CALLBACK_URL) {
      return textResponse("SFAA GitHub sign-in is not configured yet.", 503);
    }

    const tokenResponse = await fetch(
      env.GITHUB_TOKEN_URL ?? "https://github.com/login/oauth/access_token",
      {
        method: "POST",
        headers: { Accept: "application/json", "Content-Type": "application/json" },
        body: JSON.stringify({
          client_id: env.GITHUB_CLIENT_ID,
          client_secret: env.GITHUB_CLIENT_SECRET,
          code,
          redirect_uri: env.GITHUB_CALLBACK_URL,
          code_verifier: data.verifier,
        }),
      },
    );
    if (!tokenResponse.ok) return textResponse("GitHub token exchange failed.", 502);
    const tokenPayload = (await tokenResponse.json()) as { access_token?: string };
    if (!tokenPayload.access_token) return textResponse("GitHub did not issue an access token.", 502);

    const userResponse = await fetch(env.GITHUB_USER_URL ?? "https://api.github.com/user", {
      headers: {
        Accept: "application/vnd.github+json",
        Authorization: `Bearer ${tokenPayload.access_token}`,
        "User-Agent": "SFAA-Remote-MCP",
        "X-GitHub-Api-Version": "2022-11-28",
      },
    });
    if (!userResponse.ok) return textResponse("GitHub identity verification failed.", 502);
    const user = (await userResponse.json()) as {
      id?: number;
      login?: string;
      name?: string | null;
    };
    if (!Number.isSafeInteger(user.id) || typeof user.login !== "string" || !user.login) {
      return textResponse("GitHub returned an invalid user identity.", 502);
    }

    const userId = String(user.id);
    const { redirectTo } = await oauth.completeAuthorization({
      request: original,
      userId,
      metadata: { provider: "github", githubLogin: user.login },
      scope: original.scope,
      props: {
        userId,
        githubLogin: user.login,
        displayName: user.name || user.login,
      },
    });
    headers.set("Location", redirectTo);
    headers.set("Cache-Control", "no-store");
    return new Response(null, { status: 302, headers });
  } catch (error) {
    if (error instanceof AuthorizationError && error.redirectTo) {
      return Response.redirect(error.redirectTo, 302);
    }
    if (error instanceof AuthorizationError) return textResponse(error.description, 400);
    throw error;
  }
}

export default class SFAAAuthServer extends WorkerEntrypoint<Env> {
  async fetch(request: Request): Promise<Response> {
    const pathname = new URL(request.url).pathname;
    if (pathname === "/healthz") {
      return Response.json({ ok: true, service: "sfaa-auth" });
    }
    if (pathname === "/authorize") return authorize(request, this.env);
    if (pathname === "/callback") return callback(request, this.env);
    return authorizationServer.fetch(request, this.env, this.ctx);
  }

  validateToken(resource: string, token: string) {
    return authorizationServer.validateToken(resource, token, this.env);
  }
}
