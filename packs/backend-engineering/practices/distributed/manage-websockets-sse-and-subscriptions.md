---
id: backend-engineering.distributed.manage-websockets-sse-and-subscriptions
title: Bound Slow Consumers, Lifecycle Cleanup, and Sync State on Long-Lived Streams
stage: design
severity: warn
tech_stack: [backend]
applies_when: managing persistent client-subscribed WebSockets, Server-Sent Events (SSE), gRPC streams, or GraphQL subscriptions with slow-consumer backpressure, dead-socket cleanup, or snapshot-to-delta resync
anti_patterns:
  - id: backend-engineering.distributed.unbounded-slow-consumer-or-sync-gap
    name: Broadcast into unbounded per-client buffers, leak dead streams, or miss snapshot-to-delta events
    description: Awaiting slow subscribers in a shared broadcast loop, accumulating unbounded send queues, leaking half-open streams, or fetching a snapshot before subscribing causes OOMs, stalled channels, or lost updates.
    severity: warn
---

**Decision:** Isolate slow subscribers with bounded per-client send queues and guaranteed disconnect cleanup across any long-lived push or streaming channel, close the snapshot-to-delta gap on load/reconnect, detect dead peers, and enforce authorization plus cross-node routing on protected multi-replica channels.
- **Isolate slow consumers from rooms and memory:** Never push events into unbounded per-client buffers or `await` one subscriber's write inside a shared broadcast loop. Give each stream/client a bounded outbound buffer or write deadline (respecting flow-control/backpressure on HTTP/2 and gRPC streams too) and pick an explicit policy—coalesce/drop ephemeral ticks (cursors/metrics) or disconnect lagging subscribers to resync.
- **Close the snapshot-to-delta gap & align watermarks:** Never leave an unrecorded window between loading an initial snapshot and receiving live deltas. Either **(a)** subscribe and buffer sequenced deltas before fetching the snapshot, **or (b)** fetch snapshot + cursor/version and then subscribe to a **replayable log** starting at that cursor—applying **only** deltas strictly newer than the snapshot watermark and resyncing if a sequence gap appears. Verify the snapshot's watermark is truly comparable to the delta stream (reading a snapshot from a lagging replica against a primary delta stream still drops/reorders updates). SSE `Last-Event-ID` only echoes the client's last ID—replay still requires server retention + full-resync fallback when expired.
- **Detect dead peers & clean up every registry:** Use protocol heartbeats/ping-pong with timeouts (WebSocket ping/pong, gRPC keepalive). For unidirectional server-push streams without client pong, match the wire format: **SSE** supports `: keep-alive` comment lines, whereas **chunked NDJSON** requires every line to be valid JSON (use a contracted JSON heartbeat record or transport-level keepalive, never SSE comments)—paired with write timeouts and client-disconnect signals. Remove closed streams from every room map, listener, and presence set in one cleanup path.
- **Auth, browser `Origin`, & multi-replica routing:** Authenticate protected handshakes, authorize every subscription against current tenant/resource permissions, and plan revocation on long-lived connections. Validate `Origin` on browser cookie-authenticated WebSocket handshakes (do not reject non-browser clients solely for lacking `Origin`). Across replicas, fan out via pub/sub (Redis/NATS/Postgres `LISTEN`) or **topic/room-sharded routing** (per-client sticky sessions still split one topic across pods).

**Limits:** Public unauthenticated feeds (status tickers, public build logs) need no auth or historical replay; single-instance tools or one-shot streams need no multi-replica brokers or presence registries.

**Example:** Fetching doc rev 40 via HTTP then opening a subscription misses rev 41, while `for (const c of room) await c.send(msg)` stalls rooms across pods. Subscribing/buffering before snapshot, bounded per-client queues, and pub/sub or room-sharded routing fix all three.
