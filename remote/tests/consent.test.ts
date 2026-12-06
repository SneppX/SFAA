import { describe, expect, it } from "vitest";
import { escapeHtml, renderConsentPage } from "../auth/consent";
import { buildGitHubAuthorizeUrl, createPkceChallenge } from "../auth/github";

describe("SFAA OAuth consent page", () => {
  it("escapes every client-controlled value", () => {
    const html = renderConsentPage(
      {
        clientName: '<script>alert("x")</script>',
        clientDomain: "evil.example",
        redirectHost: "localhost",
        redirectIsLoopback: true,
        scope: ["mcp:read", "offline_access"],
      },
      '" onfocus="alert(1)',
    );
    expect(html).not.toContain("<script>");
    expect(html).toContain("&lt;script&gt;");
    expect(html).toContain("evil.example");
    expect(html).toContain("localhost");
    expect(html).toContain("application on your computer");
    expect(html).toContain('value="mcp:read"');
    expect(html).toContain('value="offline_access"');
    expect(html).toContain("&quot; onfocus=&quot;alert(1)");
  });

  it("does not offer approval if the client omitted the required read scope", () => {
    const html = renderConsentPage(
      {
        clientName: "Test client",
        redirectHost: "client.example",
        redirectIsLoopback: false,
        scope: ["offline_access"],
      },
      "one-time-handle",
    );
    expect(html).toContain("did not request the required mcp:read permission");
    expect(html).toContain('value="approve" disabled');
    expect(html).not.toContain('name="scope" value="mcp:read"');
  });

  it("escapes standalone HTML text", () => {
    expect(escapeHtml("&<>'\"")).toBe("&amp;&lt;&gt;&#39;&quot;");
  });

  it("builds a GitHub authorization URL with state and PKCE", () => {
    const url = new URL(buildGitHubAuthorizeUrl({
      clientId: "client-id",
      callbackUrl: "https://sfaa-auth.sneppx.workers.dev/callback",
      state: "one-time-state",
      codeChallenge: "challenge",
    }));
    expect(url.origin).toBe("https://github.com");
    expect(url.searchParams.get("state")).toBe("one-time-state");
    expect(url.searchParams.get("code_challenge")).toBe("challenge");
    expect(url.searchParams.get("code_challenge_method")).toBe("S256");
    expect(url.searchParams.get("scope")).toBe("read:user");
  });

  it("creates an RFC 7636 base64url SHA-256 challenge", async () => {
    const challenge = await createPkceChallenge("known-verifier");
    expect(challenge).toMatch(/^[A-Za-z0-9_-]{43}$/);
    expect(challenge).not.toMatch(/[+/=]/);
  });
});
