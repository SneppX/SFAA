---
name: software-supply-chain-security-assessment
description: Evaluate source, dependencies, build pipelines, release artifacts, and provenance for software supply-chain integrity risks.
license: CC-BY-4.0
metadata:
  id: software-supply-chain-security-assessment
  version: "0.1.0"
---

# Software Supply-Chain Security Assessment

## Purpose
Trace how source becomes a distributed artifact and identify dependency compromise, build tampering, and provenance risks.

## Inputs
Gather repository configuration, lockfiles, dependency manifests, CI workflows, release process, artifact hashes, and SBOMs.

## Workflow
1. Map repositories, contributors, dependencies, build runners, secrets, registries, and release destinations.
2. Review dependency pinning, integrity hashes, transitive dependencies, ownership, and update policy.
3. Inspect CI permissions, untrusted pull-request handling, secret exposure, action pinning, and triggers.
4. Trace artifact creation and promotion; identify mutable tags and unverified downloads.
5. Assess signing, attestations, SBOM completeness, provenance verification, and release access controls.
6. Prioritize threats by attacker opportunity and artifact blast radius.
7. Define verifiable controls for isolated builds, signing, and release approval.

## Deliverables
Supply-chain data-flow map, threat register, control gaps, and incremental remediation plan.

## Safety boundaries
Use read-only inspection unless change authority is explicit. Never publish, replace, or sign release artifacts without approval.
