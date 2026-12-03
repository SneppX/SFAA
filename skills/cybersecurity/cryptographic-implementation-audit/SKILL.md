---
name: cryptographic-implementation-audit
description: Review cryptographic code and protocol integration for misuse, unsafe randomness, key lifecycle defects, and side-channel exposure.
license: CC-BY-4.0
metadata:
  id: cryptographic-implementation-audit
  version: "0.1.0"
---

# Cryptographic Implementation Audit

## Purpose
Identify implementation and integration defects while distinguishing algorithm weaknesses from application-level misuse.

## Inputs
Collect source, protocol specifications, library versions, threat model, key-management design, and public test vectors. Never request production keys.

## Workflow
1. Identify algorithms, modes, parameters, libraries, and trust boundaries.
2. Verify use of maintained, vetted libraries instead of custom primitives.
3. Review randomness, nonce uniqueness, key derivation, authentication, padding, and error handling.
4. Trace key generation, storage, rotation, backup, revocation, and destruction.
5. Check constant-time requirements, secret-dependent branches, memory exposure, and logging.
6. Compare protocol behavior against authoritative specifications and safe profiles.
7. Recommend tests using public vectors and non-production keys.

## Deliverables
Code references, misuse patterns, severity rationale, safe alternatives, and regression tests.

## Safety boundaries
Do not recover private keys, attack third-party services, or expose secrets. Treat timing observations as hypotheses unless safely measured.
