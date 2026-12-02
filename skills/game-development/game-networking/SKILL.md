---
name: game-networking
description: Design multiplayer networking for latency, authoritative state, synchronization, cheating resistance, and graceful degradation.
license: CC-BY-4.0
metadata:
  id: game-networking
  version: "1.0.0"
---

# Game Networking

## Workflow
1. Define genre, player count, session model, authoritative state, tick rate, and latency budget.
2. Choose client-server, peer-to-peer, relay, or hybrid topology based on trust, scale, cost, and gameplay.
3. Keep authoritative validation server-side for competitive or shared persistent state.
4. Classify messages by reliability, ordering, frequency, and freshness; avoid reliable delivery for disposable high-rate state.
5. Design snapshot, delta, interpolation, prediction, and reconciliation around measured conditions.
6. Bound packet size, input rate, queues, entity counts, and per-client resource use.
7. Protect sessions against spoofing, replay, malformed packets, amplification, and unauthorized state transitions.
8. Test latency, jitter, loss, reordering, duplication, reconnects, and server overload.
9. Instrument tick time, bandwidth, correction magnitude, queue depth, disconnects, and authority violations.

## Guardrails
- Do not trust client-reported outcomes for valuable or competitive state.
- Avoid transmitting secrets or unnecessary personal data.
- Do not assume LAN tests represent real internet conditions.

## Output
Provide topology, protocol/message model, authority boundaries, synchronization strategy, abuse controls, network test matrix, and operational metrics.
