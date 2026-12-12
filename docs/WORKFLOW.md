# Development Workflow

Every change reaches `main` through a pull request that passes CI. The goal is that every commit on `main` is green.

## Rules

1. Never push directly to `main`. Use one branch and one pull request per unit of work, for example `fix/w1-roadmap-sync`.
2. Describe what changed, why, the phase and task ID, and how it was verified.
3. Audit the diff before merging: no secrets, no unrelated changes, scope matches the task.
4. Wait for CI. Every required check must conclude successfully on the head commit. Skipped or cancelled checks do not count.
5. If all required checks pass, squash-merge with a conventional-commit message, for example `fix(docs): reconcile roadmap with remote MCP status (#12)`, then delete the branch.
6. If any check fails, record the root cause in `docs/ci-failures.md`, close the pull request without merging, delete the branch, and fix the cause in a new pull request.
7. Never bypass, weaken, or skip checks to obtain a green result.
8. Publishing a package, image, tag, or release always requires explicit maintainer approval of the exact version.

## Commit message format

`type(scope): summary`, where type is one of feat, fix, docs, test, ci, chore, refactor, security.
