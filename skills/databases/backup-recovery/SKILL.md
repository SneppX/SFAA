---
name: backup-recovery
description: Design and verify database backup and recovery processes against explicit recovery objectives.
license: CC-BY-4.0
metadata:
  id: backup-recovery
  version: "1.0.0"
---

# Backup and Recovery

1. Define RPO, RTO, retention, legal requirements, and threat model.
2. Choose full, incremental, snapshot, or point-in-time recovery mechanisms.
3. Encrypt backups and restrict access independently from production credentials.
4. Monitor backup completion, integrity, age, and storage availability.
5. Perform restore drills in isolated environments.
6. Validate restored data consistency and application-level invariants.
7. Document recovery steps, dependencies, and escalation contacts.
8. Track restore duration and close gaps against objectives.

A backup is not proven until a restore has been tested.
