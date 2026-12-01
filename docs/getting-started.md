# Getting Started

## Use a skill

A skill is a focused package of reusable instructions. Read its `SKILL.md` and any referenced files. A host agent must support the Agent Skills convention to load it automatically; otherwise, follow the host's documented manual import process.

## Use an agent

An agent definition describes a specialist role. Copy or adapt it into the format supported by your host. Check the host's current documentation for supported frontmatter, tools, and invocation behavior.

## Compatibility

A Markdown file is not automatically executable by every AI product. This project distinguishes:
- **Format-compatible:** structure follows a documented format.
- **Import-tested:** successfully loaded by a named host/version.
- **Behavior-tested:** evaluated on representative tasks in that host.

Never assume that a platform supports tools, subagents, or permissions merely because an agent file names them.

## Local validation

Install Python 3.10 or newer, then run the commands in the root README. No network access is required for validation.
