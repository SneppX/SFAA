# Frequently Asked Questions

## What is an AI skill?

An AI skill is a reusable package of task-specific instructions, guidance, and optional supporting resources. A skill helps an AI assistant follow a repeatable workflow for a defined task. In this repository, each skill lives in its own directory and uses a `SKILL.md` entry point.

Browse the [complete skills library](../skills/README.md) or read the [skill authoring guide](skill-authoring.md).

## What is a specialist AI agent?

An agent definition describes a specialist role, its responsibilities, boundaries, required or optional skills, permitted tools, and expected outputs. It is a reusable configuration or instruction artifact, not a guarantee that a host will execute it autonomously.

Browse the [complete specialist agents library](agents-catalog.md) or read the [agent authoring guide](agent-authoring.md).

## What is the difference between a skill and an agent?

A skill packages reusable knowledge and a workflow for a task. An agent defines a role that can use one or more skills to complete a broader class of work. Agents in this repository reference skills by stable IDs rather than copying their full instructions.

## How do I use a skill or agent?

Start with the relevant `SKILL.md` or agent Markdown file. Then follow the import or customization process documented by the AI host you use. Hosts differ in supported file formats, metadata, tool permissions, and execution behavior; there is no universal installer for every platform.

See [Getting Started](getting-started.md) and the [compatibility policy](compatibility.md).

## Which AI platforms are supported?

Compatibility is recorded conservatively. The project distinguishes:
- **Format-compatible:** the artifact follows a documented format.
- **Import-tested:** it has been loaded successfully by a named host and version.
- **Behavior-tested:** it has been evaluated on representative tasks in that host.

See [integration compatibility records](../integrations/compatibility.json). Do not infer import or behavioral support from a Markdown file alone.

## Are all skills and agents production-ready?

No. The current 100 skills and 100 agents are experimental. Static validation checks repository structure and metadata, but it does not prove that an entry performs well across models and hosts. Stable promotion requires representative task evaluations, documented evidence, and human review.

Read the [quality standards](quality-standards.md) and [evaluation process](../evaluations/README.md).

## Are the skills and agents safe to run?

No instruction set is automatically safe in every environment. Review the content before use, provide only the minimum tools and permissions needed, avoid exposing secrets, and keep human approval for consequential actions. Follow your host's security controls and your organization's policies.

See [security guidance](security.md) and the repository [security policy](../SECURITY.md).

## Can an agent definition grant itself additional tools or permissions?

No. A Markdown definition can describe desired tool boundaries, but the host application controls which tools, credentials, and permissions are actually available. Never treat instructions as a substitute for access control.

## What licenses apply?

Unless a file states otherwise, written skill and agent content is licensed under [CC BY 4.0](../LICENSE-CONTENT). Original software and tooling are licensed under [Apache-2.0](../LICENSE). Third-party material retains its original license and attribution requirements. See the [licensing guide](licensing.md).

## How can I contribute a skill or agent?

Read [CONTRIBUTING.md](../CONTRIBUTING.md), use the appropriate authoring template, ensure the entry is specific and non-duplicative, document sources and licensing, and run the repository validator and test suite before submitting.

## How are entries evaluated?

The project maintains representative evaluation cases under `evaluations/cases.json`. A meaningful evaluation records the host, model and version, tool configuration, rubric, evidence, limitations, and any safety failures. Static validation alone is not a behavioral evaluation.

## Is there a website or hosted marketplace?

Not yet. The website is intentionally deferred. The GitHub repository and its categorized indexes are the canonical project source for now. The project does not claim to be a hosted marketplace or universal agent runtime.
