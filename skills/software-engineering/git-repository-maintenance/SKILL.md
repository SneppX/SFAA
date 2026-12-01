---
name: git-repository-maintenance
description: Maintain Git repositories safely with disciplined branching, history inspection, atomic commits, and recovery-aware workflows.
license: CC-BY-4.0
metadata:
  id: git-repository-maintenance
  version: "1.0.0"
---

# Git Repository Maintenance

## Workflow
1. Inspect working tree, branch, remotes, upstream, and recent history before acting.
2. Identify staged, unstaged, untracked, ignored, and generated files separately.
3. Preserve user changes; never use destructive reset, clean, or force-push without explicit approval.
4. Make focused commits with meaningful messages and review the staged diff before committing.
5. Verify commit identity, parent, changed paths, and resulting status.
6. For shared branches, fetch and reconcile remote changes before pushing.
7. Document recovery options before any history rewrite.

## Quality checks
Use status, diff, log, and relevant tests to verify the final repository state. Never claim a push or commit succeeded without returned evidence.
