export interface GitHubAuthorizeOptions {
  clientId: string;
  callbackUrl: string;
  state: string;
  codeChallenge: string;
  authorizationUrl?: string;
}

export async function createPkceChallenge(verifier: string): Promise<string> {
  const digest = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(verifier));
  const bytes = new Uint8Array(digest);
  let binary = "";
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

export function buildGitHubAuthorizeUrl(options: GitHubAuthorizeOptions): string {
  const url = new URL(options.authorizationUrl ?? "https://github.com/login/oauth/authorize");
  url.searchParams.set("client_id", options.clientId);
  url.searchParams.set("redirect_uri", options.callbackUrl);
  url.searchParams.set("scope", "read:user");
  url.searchParams.set("state", options.state);
  url.searchParams.set("code_challenge", options.codeChallenge);
  url.searchParams.set("code_challenge_method", "S256");
  return url.toString();
}
