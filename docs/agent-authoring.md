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
