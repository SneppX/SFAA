# VS Code and GitHub Copilot Custom-Agent Adapter

This adapter targets the documented custom-agent Markdown format used by the Copilot harness in VS Code. Save exported agents under `.github/agents/<name>.agent.md`.

## Mapping

- Canonical `id` becomes a stable filename.
- Canonical `name` and `description` map to the supported frontmatter fields.
- The canonical instruction body becomes the Markdown prompt.
- Canonical tool classes are not copied as if they were actual host tool names. Choose the minimum supported host tools manually for each export.

The examples in this directory are deliberately read-only and use the documented `read` and `search` tool names. Review the tool list against the actual selected harness before use.

## Verification status

The export shape is aligned with the official documented format. Repository validation checks file syntax and content structure, but does not launch VS Code or Copilot. Therefore import and behavior testing remain unverified until a maintainer tests the files in a real host session.

Official references:
- https://code.visualstudio.com/docs/agent-customization/custom-agents
- https://docs.github.com/en/copilot/how-tos/copilot-in-the-ide/use-copilot-agents/use-custom-agents
