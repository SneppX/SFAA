---
name: ci-cd-design
description: Design CI/CD pipelines with deterministic checks, least privilege, protected releases, and traceable artifacts.
license: CC-BY-4.0
metadata:
  id: ci-cd-design
  version: "1.0.0"
---

# CI/CD Design

1. Define required quality gates and which changes trigger them.
2. Separate untrusted pull-request validation from privileged release workflows.
3. Pin third-party actions to immutable commit SHAs.
4. Grant minimum workflow token permissions per job.
5. Cache only safe, non-secret build artifacts.
6. Verify tests, lint, package builds, licenses, and security checks.
7. Protect signing and publishing credentials behind explicit release gates.
8. Preserve logs, provenance, and rollback instructions.

Never expose secrets to forked or untrusted code or publish unverified commits.
