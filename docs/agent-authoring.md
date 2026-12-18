# Agent Authoring

An agent is a role definition, not a promise that a host can execute every requested tool. Keep the canonical definition platform-neutral and place host-specific adaptations under `integrations/`.

Every agent must define:
- stable ID, name, description, and status;
- responsibilities and exclusions;
- required and optional skill IDs;
- allowed and denied tool classes;
- operating procedure and output contract;
- safety boundaries and escalation behavior;
- observable completion criteria.

Prefer narrow specialists over vague agents that claim to do everything. Agents should delegate only when the host supports delegation and the task benefits from it. Avoid recursive delegation and uncontrolled fan-out.

Never give an agent unrestricted permissions by default. Human approval is required for destructive, irreversible, external, financial, or privilege-changing actions unless a clearly documented policy says otherwise.


## Domain-specificity gate

Do not use generic role boilerplate such as "Act as a specialist in …" or copy a universal responsibility list into every agent. State the specialist's actual task boundary, domain inputs, operating procedure, safety constraints, and observable outputs. The repository validator rejects the known generic role placeholder; semantic-overlap review remains a separate manual quality gate because lexical similarity alone cannot establish duplication.

## Directories and families

Agent files live at `agents/<directory>/<agent>.md`. A directory is an authoring group. A family is the unit used for coverage targets and reports. The explicit mapping in `catalog/agent-directory-map.json` assigns every directory to exactly one family, and several directories may share a family. For example, `database` and `databases` both map to the `database` family, and `game` and `game-development` both map to `game`.

Rules for contributors:
- Put a new agent in an existing directory where its domain fits.
- A new directory requires a new entry in `catalog/agent-directory-map.json`, and its family must have a target in `catalog/targets.json`.
- `python -m skills_for_all coverage --root .` reports an error for any directory missing from the mapping or mapped to an unknown family.
- Do not move agent files only to merge directories; coverage already aggregates by family.
- Update `current_milestone` in `catalog/targets.json` whenever the total number of skills or agents changes, because the coverage report compares it with the repository inventory.
