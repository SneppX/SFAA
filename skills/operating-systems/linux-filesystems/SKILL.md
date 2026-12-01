---
name: linux-filesystems
description: Analyze Linux filesystem behavior, metadata, journaling, caching, permissions, and crash consistency.
license: CC-BY-4.0
metadata:
  id: linux-filesystems
  version: "1.0.0"
---

# Linux Filesystem Engineering

## Workflow
1. Identify filesystem type, kernel version, mount options, storage device, and workload.
2. Define required durability, atomicity, metadata, and permission semantics.
3. Trace VFS operations and filesystem-specific paths relevant to the issue.
4. Analyze journaling or copy-on-write behavior and ordering guarantees.
5. Test crash consistency in disposable images or virtual machines.
6. Measure metadata and I/O workloads independently.
7. Document recovery and compatibility assumptions.

## Safety
Never perform destructive filesystem experiments on production volumes. Preserve test images and verify backups before fault injection.
