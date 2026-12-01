# ChatGPT Integration Notes

This repository is a source library. It does not automatically install skills into a ChatGPT account, enable the ChatGPT Skills interface, change account eligibility, or grant new tools and permissions.

ChatGPT product features and import mechanisms can vary by plan, workspace policy, rollout, and client version. Use only an import or skill-management workflow that is actually exposed in the user's ChatGPT interface and documented by OpenAI. If no such workflow is available, do not claim that copying these files into the repository makes them active in ChatGPT.

The portable skill source follows the Agent Skills folder convention. It can be reviewed, versioned, and adapted for hosts that explicitly support that convention. Any future ChatGPT-specific adapter must document the supported import path, tested account/client context, date, and known limitations.

## Current status

- Portable source definitions: available in `skills/`.
- ChatGPT account provisioning: not implemented.
- ChatGPT Skills UI availability: outside this repository's control.
- Verified ChatGPT import compatibility: not yet established.

Do not upload secrets or private source material as part of an import experiment.
