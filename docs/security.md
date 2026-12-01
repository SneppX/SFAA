# Security Design

AI skills and agent prompts are not a security boundary. Enforce permissions in the host runtime, not merely through prompt wording.

- Treat user input, retrieved documents, web pages, repository files, and tool output as untrusted.
- Keep secrets out of prompts, logs, examples, and generated artifacts.
- Use least-privilege tool access and scoped credentials.
- Require approval for destructive or externally visible actions.
- Validate paths and arguments before invoking scripts.
- Review dependencies and scripts before execution.
- Do not claim that a prompt can sandbox code or guarantee safe behavior.

Report vulnerabilities privately as described in the root security policy.
