# Search Discoverability and SEO Strategy

This document defines how Skills for All AI should be presented and discovered without keyword stuffing, misleading claims, or fabricated compatibility signals.

## Current search status

The GitHub repository is public. Its contents are now accessible to unauthenticated visitors and eligible crawlers. Public visibility does not guarantee indexing, ranking, or traffic; search engines control their own crawl and indexing schedules and policies.

The website is intentionally deferred. Therefore, this phase covers GitHub repository discovery and documentation quality, not full website SEO. A future website will need its own page titles, meta descriptions, canonical URLs, sitemap, robots policy, structured data, and social metadata.

## Audience and search intent

Primary audiences:

- Developers looking for reusable AI skills for coding assistants and engineering workflows.
- AI engineers building or evaluating LLM-powered agents.
- Maintainers looking for portable specialist agent definitions and skill libraries.
- Contributors seeking clear authoring, compatibility, safety, and licensing rules.

Search intent clusters to address naturally in useful pages:

| Search intent | Natural topic language | Best destination |
|---|---|---|
| Find reusable task instructions | AI skills, agent skills, reusable AI workflows | [Skills library](../skills/) |
| Find role-based assistants | AI agents, specialist agents, coding agents | [Agent library](../agents/) |
| Find engineering workflows | software engineering skills, systems programming, compiler engineering | Relevant skill category |
| Build AI systems | LLM inference, model serving, RAG, agent orchestration | AI skill category and agents |
| Apply secure AI practices | prompt injection defense, AI security, secure code review | Cybersecurity skills |
| Create or adapt entries | skill authoring, agent definitions, metadata validation | Authoring guides |
| Assess portability | agent compatibility, import testing, behavior evaluation | [Compatibility policy](compatibility.md) |

Use these phrases only where they accurately describe the content. Do not repeat keyword lists in every entry or add unrelated tags to attract traffic.

## GitHub repository metadata

Recommended About description (within GitHub's description limit):

> A curated library of reusable AI skills and specialist agent definitions for coding assistants, LLM workflows, software engineering, systems programming, cybersecurity, and more.

Recommended repository topics (all are directly relevant; GitHub allows up to 20):

- `ai-agents`
- `agent-skills`
- `ai-skills`
- `coding-agents`
- `llm`
- `developer-tools`
- `software-engineering`
- `agentic-ai`
- `prompt-engineering`
- `cybersecurity`
- `systems-programming`
- `compiler`
- `machine-learning`
- `devops`
- `python`

The About description and 15 relevant topics have been saved and verified in GitHub repository settings. Do not set a homepage URL until a real documentation website or maintained project page exists. Do not describe the project as a marketplace or claim that all entries are production-ready.

## Frequently asked questions

The [FAQ](faq.md) answers common questions about AI skills, specialist agents, host compatibility, safety, licensing, evaluation status, and contribution. Keep answers concise, accurate, and linked to the canonical policy or implementation pages. Add questions only when they represent real user intent; avoid keyword stuffing.

## Searchable content inventories

The repository maintains complete, human-readable inventories at [AI skills library](../skills/README.md) and [specialist AI agents library](agents-catalog.md). Each entry links directly to its source file, grouped by category. Keep these indexes synchronized with the actual repository tree whenever entries are added, renamed, or removed. Prefer useful category and entry names over repeated keyword blocks.

## README and documentation requirements

- Keep the repository name and README H1 recognizably aligned.
- Explain the project, audience, use cases, and current maturity in the opening paragraph.
- Link directly to the skills, agents, category folders, and documentation index.
- Use descriptive headings and link text that make sense out of context.
- Keep one primary topic per documentation page and answer the reader's task early.
- Distinguish implemented content, long-term targets, planned work, and tested integrations.
- Keep examples and commands accurate; run the validator and tests when content or tooling changes.
- Add meaningful alt text to any future screenshots or diagrams.
- Review external links and third-party attribution periodically.

## AI-oriented repository navigation

A root-level [llms.txt](../llms.txt) provides a concise map of the canonical source files, catalogs, policies, and evaluation guidance. This is an optional navigation convention for AI crawlers and assistants; it is not a formal search-engine sitemap, does not guarantee crawler access, and should not be described as a ranking signal.

## Social sharing

A custom GitHub social preview should be created and configured in repository settings after the public identity and visual direction are finalized. Recommended canvas: 1280 × 640 pixels. It should identify Skills for All AI, communicate “AI skills and specialist agents,” and remain legible at small preview sizes. Do not use a generic stock image or imply a live marketplace.

## Measurement after public release

1. Confirm the repository is public and the README, license, and topics render correctly.
2. Review GitHub repository traffic (views and clones) over comparable 14-day windows.
3. Record referral sources and the most visited paths where GitHub provides them.
4. Track search impressions and queries only after a public website is deployed and verified in the relevant search tools.
5. Improve pages based on actual user questions and observed search intent, not guessed traffic multipliers.

## Release gates

- [x] Repository visibility is Public.
- [x] About description and relevant topics are saved in GitHub repository settings.
- [ ] A truthful social preview image is configured.
- [x] Public README and license files are accessible.
- [x] Catalog provenance assessment is documented in [provenance-audit.md](provenance-audit.md); future third-party submissions still require per-contribution review.
- [ ] Search and traffic baselines are recorded after public release.

SEO improves relevance and discoverability; it cannot guarantee rankings, traffic, stars, or adoption.
