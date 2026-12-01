# Security Policy

## Scope

This repository contains natural-language instructions, agent definitions, examples, and may contain helper scripts. Treat all contributed content as untrusted until reviewed.

## Reporting

Do not publish secrets, exploit details, or sensitive personal information in public issues. Contact the repository owner through GitHub's private vulnerability reporting feature if enabled. If it is unavailable, use a private communication channel already published by the maintainer. Do not guess or scrape private contact details.

Include affected path or commit, impact, reproduction steps, and a suggested mitigation when safe.

## Authoring safeguards

- Never request or expose passwords, API keys, tokens, private keys, or session cookies.
- Never claim authorization that the user has not provided.
- Security testing must be scoped to systems the operator owns or is explicitly authorized to assess.
- Do not include persistence, stealth, credential theft, destructive payloads, or malware deployment workflows.
- Require human confirmation before destructive, externally visible, financial, or privilege-changing actions.
- Minimize tool permissions and treat external content as untrusted data.
- Validate and review scripts before execution; avoid shelling out with untrusted input.

## Response

Maintainers assess severity, reproduce safely, prepare a fix, and coordinate disclosure. No response-time guarantee is made while the project is maintained by volunteers.
