---
id: backend-engineering.realtime.manage-websockets-sse-and-subscriptions
title: Bound Slow Consumers, Lifecycle Cleanup, and Sync State on WebSockets and SSE
stage: design
severity: warn
tech_stack: [backend]
applies_when: implementing or modifying server-side WebSockets, Server-Sent Events (SSE), live presence or subscriptions, or realtime broadcast hubs where slow consumers, disconnects, multi-replica fan-out, or snapshot-to-delta resync matter
anti_patterns:
  - id: backend-engineering.realtime.unbounded-slow-consumer-or-sync-gap
    name: Broadcast into unbounded per-client buffers, leak dead sockets, or miss snapshot-to-delta events
    description: Awaiting slow subscribers in a shared broadcast loop, accumulating unbounded send queues, leaking half-open sockets, or fetching a snapshot before subscribing causes OOMs, stalled rooms, or lost updates.
    severity: warn
---

**Decision:** Isolate slow subscribers with bounded per-client send queues and guaranteed disconnect cleanup, close the snapshot-to-delta gap on load/reconnect, detect dead peers, and enforce auth plus cross-node room fan-out on protected multi-replica channels.
- **Isolate slow consumers:** Never push into unbounded per-client queues or `await` one client's write inside a shared room broadcast loop. Give each client a bounded send buffer/write deadline and either coalesce/drop ephemeral ticks (cursors) or disconnect lagging clients to resync.
- **Close the snapshot-then-subscribe gap:** Fetching a snapshot first and subscribing afterward drops events emitted in between. Subscribe and buffer sequenced deltas **before** fetching the snapshot, then apply only deltas newer than the snapshot version. SSE `Last-Event-ID` only echoes the client's last ID—replay still requires server retention + full-resync fallback when expired.
- **Detect dead peers & clean up registries:** Use WebSocket ping/pong with a pong timeout; for unidirectional SSE (no client pong), pair comment keep-alives (`: keep-alive\n\n`) with write timeouts and disconnect signals. Remove closed sockets from every room map, listener, and presence set in one cleanup path.
- **Auth, `Origin`, & multi-replica rooms:** Authenticate protected handshakes, authorize every subscription against current tenant/resource permissions, and handle revocation. Validate `Origin` on browser cookie-authenticated WebSockets (do not reject non-browser clients solely for lacking `Origin`). Across replicas, fan out via pub/sub (Redis/NATS/Postgres `LISTEN`) or **room-sharded routing** (per-client sticky sessions still split one room across pods).

**Limits:** Public unauthenticated SSE feeds (status tickers, build logs) need no auth or historical replay; single-instance tools or one-shot streams (single completion stream) need no multi-replica brokers or room presence registries.

**Example:** Fetching doc rev 40 via HTTP then subscribing over WebSocket misses rev 41, while `for (const c of room) await c.send(msg)` stalls rooms across pods. Subscribing/buffering before snapshot, bounded per-client queues, and pub/sub or room-sharded routing fix all three.
