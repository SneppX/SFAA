---
name: rust-ownership
description: Design and review Rust code using ownership, borrowing, lifetimes, error handling, and safe concurrency.
license: CC-BY-4.0
metadata:
  id: rust-ownership
  version: "1.0.0"
---

# Rust Ownership and Borrowing

## Workflow

1. Model the data and identify its owner, borrowers, and lifetime boundaries.
2. Prefer borrowing over cloning when ownership transfer is unnecessary.
3. Use explicit lifetimes only when elision cannot express the relationship clearly.
4. Use enums and Result types to model recoverable errors.
5. Keep unsafe blocks small, justified, and documented with their invariants.
6. Use Send and Sync constraints deliberately when designing concurrent APIs.
7. Test boundary conditions and run clippy and formatting checks where available.

## Review questions

Can ownership be made clearer? Are references valid for their full use? Are shared mutable states synchronized? Is unsafe code actually required? Are error paths observable and recoverable?
