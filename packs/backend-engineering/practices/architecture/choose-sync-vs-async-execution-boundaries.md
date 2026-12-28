---
id: backend-engineering.architecture.choose-sync-vs-async-execution-boundaries
title: Choose Synchronous vs. Asynchronous Execution by Latency, Durability, and Caller Need
stage: design
severity: warn
tech_stack: [backend]
applies_when: deciding whether a backend operation should complete synchronously inside an HTTP/RPC request or be handed off to an asynchronous background job or queue with status tracking
anti_patterns:
  - id: backend-engineering.architecture.wrong-sync-async-split
    name: Block HTTP requests on multi-second pipelines or over-async fast transactional operations
    description: Running slow exports, media transcoding, or multi-API fan-outs inline hits gateway timeouts and triggers duplicate retries, while pushing fast DB writes into queues adds needless eventual-consistency complexity.
    severity: warn
---

**Decision:** Keep operations **synchronous** when they finish fast, reliably within request budgets, and the caller needs the immediate result; move work **asynchronous** (with durable job state and progress/result polling or callbacks) when duration, external unreliability, or burst volume exceeds request timeouts or worker-slot budgets.
- **Keep fast, bounded work synchronous:** Do not introduce a queue, job table, and polling UI for a 30ms local database write just to look "scalable." Synchronous execution lets callers **observe completion and validation errors before the response returns** and simplifies error recovery—remembering that subsequent reads still depend on your read path (replicas, caches, and search indexes do not automatically grant read-your-own-writes).
- **Move slow, bursty, or multi-hop external work asynchronous with durable job state:** Bulk imports/exports, media transcoding, multi-tenant fan-outs, and slow third-party workflows routinely exceed 30–60s load-balancer/gateway timeouts—leaving clients retrying blindly while the server keeps running. Validate inputs and authorize synchronously, persist a durable job record (`pending`), return `202 Accepted` with the job ID (and idempotent creation), and execute on bounded workers.
- **Make async UX and failure recovery first-class:** Once work goes async, callers lose immediate stack feedback—define explicit job states (`pending`, `running`, `succeeded`, `failed`, `cancelled`), actionable failure reasons, cancellation semantics, and retention of job results.

**Limits:** Short streaming responses (such as progressive LLM output or live log tailing over SSE/WebSockets) intentionally keep a connection open with idle timeouts rather than polling a job endpoint. In legacy services where adding a job table or worker queue is out of scope or the caller contract is fixed synchronous, bound work with streaming chunks, explicit caps, and timeouts rather than inventing unauthorized schema or queue infrastructure.

**Example:** An endpoint builds a 100,000-row CSV/analytics archive synchronously inside a 30-second gateway timeout; large accounts always hit `504` and retry three times, pinning server CPU. Validating permissions synchronously, persisting a durable `export_jobs` row, returning `202` with a status/download URL, and bounding worker concurrency eliminates timeouts and duplicate runs.
