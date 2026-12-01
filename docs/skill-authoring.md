# Skill Authoring

Skills follow the open Agent Skills folder convention. Each skill has its own directory containing `SKILL.md`; supporting scripts, references, and assets are optional.

## Metadata

Use YAML frontmatter with:
- `name`: required, lowercase kebab-case, at most 64 characters.
- `description`: required, concise, at most 1,024 characters; explain capability and activation context.
- `license`: recommended.
- `metadata.id` and `metadata.version`: recommended stable project metadata.

Keep the directory name aligned with `name`. Avoid vendor-specific fields in the portable source.

## Content design

Write instructions that are actionable, bounded, and testable. Use progressive disclosure: keep the main file focused and move substantial reference material into separate files. Explain assumptions, inputs, outputs, failure modes, and safety constraints.

A skill should not:
- claim access to unavailable tools or private data;
- override host safety policies or higher-priority instructions;
- encourage unauthorized access or harmful activity;
- include secrets or opaque executable payloads;
- duplicate another skill without a clearly distinct scope.

## References

Prefer primary documentation and standards. Attribute quotations and third-party material. Do not copy entire books, repositories, or proprietary prompts.
