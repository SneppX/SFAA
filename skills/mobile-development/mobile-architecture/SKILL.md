---
name: mobile-architecture
description: Design mobile application architecture for lifecycle correctness, offline behavior, secure storage, and maintainable state management.
license: CC-BY-4.0
metadata:
  id: mobile-architecture
  version: "1.0.0"
---

# Mobile Application Architecture

1. Define supported OS versions, device classes, offline needs, and lifecycle constraints.
2. Separate presentation, domain logic, persistence, and platform integration.
3. Model loading, success, empty, error, and retry states explicitly.
4. Handle process death, background execution, permissions, and deep links.
5. Store secrets using platform-provided secure storage.
6. Design migrations and backward compatibility for persisted data.
7. Test on constrained devices, flaky networks, and accessibility settings.

Core business logic should be testable without UI instrumentation where practical.
