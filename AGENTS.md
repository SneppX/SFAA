# Agent Instructions

This repository uses a CI-gated pull request workflow. Read `docs/WORKFLOW.md` before making changes.

- Never push to `main`; open a pull request from a dedicated branch.
- Merge only when every required check is green; otherwise log the cause in `docs/ci-failures.md`, close the pull request, delete the branch, and fix it in a new pull request.
- Do not disable, weaken, or skip checks.
- Do not publish packages, images, tags, or releases without explicit maintainer approval.
