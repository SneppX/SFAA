---
name: network-debugging
description: Diagnose network failures by tracing name resolution, routing, transport, TLS, and application-layer behavior.
license: CC-BY-4.0
metadata:
  id: network-debugging
  version: "1.0.0"
---

# Network Debugging

1. Capture endpoint, timestamp, client/server environment, and exact error.
2. Separate DNS, routing, TCP/UDP, TLS, proxy, and application hypotheses.
3. Compare failing and known-good paths using safe diagnostic tools.
4. Inspect packet traces only where authorized and protect captured payloads.
5. Check MTU, retransmissions, connection pooling, timeouts, and certificate chains.
6. Reproduce with minimal clients and controlled conditions.
7. Document evidence and the narrowest confirmed fault domain.

Do not scan networks or capture traffic without authorization. Redact tokens and personal data from traces.
