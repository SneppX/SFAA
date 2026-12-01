# Skill Authoring

Skills follow the open Agent Skills folder convention: one directory per skill with a `SKILL.md`; supporting scripts, references, and assets are optional.

## Metadata

- `name`: required, lowercase kebab-case, at most 64 characters.
- `description`: required, concise, at most 1,024 characters; explain capability and activation context.
- `license`: recommended.
- `metadata.id` and `metadata.version`: recommended stable project metadata.

Keep the directory name aligned with `name`. Use valid YAML frontmatter and avoid vendor-specific fields in portable source.

## Content design

Write actionable, bounded, testable instructions. Use progressive disclosure: keep the main file focused and move substantial reference material into separate files. Explain assumptions, inputs, outputs, failure modes, and safety constraints.

Do not claim unavailable tools or private data, override host policies, encourage unauthorized access, include secrets, or duplicate another skill without a distinct scope. Prefer primary references, attribute third-party material, and never copy entire proprietary works.

## Validation

Run `python -m skills_for_all validate` and the full test suite. The validator checks structure, metadata, dependencies, symlinks, and exact normalized duplicate bodies. Human review must still assess technical accuracy, distinctness, and task usefulness.
