export interface ConsentDetails {
  clientName: string;
  clientDomain?: string;
  redirectHost: string;
  redirectIsLoopback: boolean;
  scope: string[];
}

export function escapeHtml(value: string): string {
  return value.replace(/[&<>"']/g, (character) => {
    const entities: Record<string, string> = {
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#39;",
    };
    return entities[character] ?? character;
  });
}

export function renderConsentPage(details: ConsentDetails, handle: string): string {
  const clientName = escapeHtml(details.clientName);
  const clientOrigin = details.clientDomain
    ? `Published by <strong>${escapeHtml(details.clientDomain)}</strong>.`
    : "This client name is self-asserted and its publisher is not verified.";
  const requestedRead = details.scope.includes("mcp:read");
  const optionalOffline = details.scope.includes("offline_access");
  const scopeFields = [
    requestedRead
      ? '<label><input type="checkbox" checked disabled> Read the public SFAA catalog (required)</label><input type="hidden" name="scope" value="mcp:read">'
      : '<p class="warning">This client did not request the required mcp:read permission.</p>',
    optionalOffline
      ? '<label><input type="checkbox" name="scope" value="offline_access"> Allow refresh tokens (optional)</label>'
      : "",
  ].join("\n");
  const loopbackWarning = details.redirectIsLoopback
    ? "<p class=\"warning\"><strong>This sends access to an application on your computer.</strong> Continue only if you just started signing in from that application.</p>"
    : "";

  return `<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <title>Authorize ${clientName} — SFAA</title>
  <style>
    body{font:16px/1.55 system-ui,sans-serif;max-width:42rem;margin:4rem auto;padding:0 1.25rem}
    main{border:1px solid #8886;border-radius:1rem;padding:1.5rem}
    .warning{background:#b4530918;border-left:4px solid #b45309;padding:.75rem}
    label{display:block;margin:1rem 0}
    button{padding:.7rem 1.1rem;margin-right:.5rem}
    .muted{opacity:.75}
  </style>
</head>
<body>
<main>
  <h1>Authorize ${clientName}</h1>
  <p>${clientOrigin}</p>
  <p>SFAA will send the authorization result to <strong>${escapeHtml(details.redirectHost)}</strong>.</p>
  ${loopbackWarning}
  <h2>Requested permissions</h2>
  ${scopeFields}
  <form method="post">
    <input type="hidden" name="handle" value="${escapeHtml(handle)}">
    <p class="muted">SFAA provides read-only catalog access. It does not execute agents or grant access to your repositories.</p>
    <button type="submit" name="decision" value="approve" ${requestedRead ? "" : "disabled"}>Continue with GitHub</button>
    <button type="submit" name="decision" value="deny">Deny</button>
  </form>
</main>
</body>
</html>`;
}
