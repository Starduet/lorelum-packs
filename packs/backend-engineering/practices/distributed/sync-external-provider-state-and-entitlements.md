---
id: backend-engineering.distributed.sync-external-provider-state-and-entitlements
title: Synchronize Externally Owned Provider State and Entitlements Safely
stage: design
severity: warn
tech_stack: [backend]
applies_when: syncing local database projections or user entitlements with state owned by an external provider (billing subscriptions like Stripe/Paddle/App Store, cloud resources, identity directories, OAuth grants, or third-party licenses)
anti_patterns:
  - id: backend-engineering.distributed.client-redirect-or-unordered-provider-sync
    name: Trust client return URLs or let unordered provider webhooks and fetches overwrite newer state
    description: Unlocking entitlements only on checkout redirects drops users who close tabs, and unordered webhook deliveries or concurrent provider GET refreshes let stale responses downgrade current state.
    severity: warn
---

**Decision:** When an external provider owns authoritative state (subscriptions, licenses, cloud resource status, IdP group membership), treat local storage as a **reconciled projection**—driven by verified webhooks or polling, guarded against out-of-order writes even across concurrent provider fetches, and backed by periodic reconciliation.
- **Never treat client browser redirects as authoritative state transitions:** Unlocking a paid subscription or license solely in `/checkout/success` fails whenever the user closes the tab before redirect (paid but no access) or replays/forges redirect params. Drive local state from authenticated server-to-server provider signals (signed webhooks or server-verified checkout/receipt APIs).
- **Guard the final write against out-of-order webhooks AND out-of-order fetches:** Different provider webhook types (`invoice.paid` vs. `subscription.updated`) rarely share one global monotonic clock. Even if your webhook handler fetches the latest resource via `GET /subscriptions/:id`, **two concurrent webhook handlers can both call `GET` and finish out of order**, letting the earlier `GET` response overwrite the newer state in your DB! Guard the write using a **provider-guaranteed monotonic version/sequence** if one exists—note that opaque HTTP `ETag`s (RFC 9110 §8.8.3) prove inequality/change, **not** newer-vs-older ordering. When no strictly orderable provider version exists, **serialize fetch + local DB commit per `(provider, external_id)`** (lock/queue/serialized reconciler) so stale fetches cannot regress state.
- **Pair event-driven sync with periodic reconciliation & bounded staleness:** Webhooks can be delayed, dropped, or misconfigured. Deduplicate inbound webhooks by provider event ID, run periodic reconciliation (or on-demand refresh on critical access transitions) to heal drift, and define clear grace-period / fail-closed behavior while local state is unconfirmed.

**Limits:** Single-shot payment confirmations or internal services where your own database is the source of truth do not need external-authority projection pipelines.

**Example:** Two Stripe webhooks arrive 50ms apart during an upgrade; Handler 1 fetches the old `free` state slowly while Handler 2 fetches `pro` and commits first, then Handler 1 finishes and overwrites `pro` back to `free`. Serializing sync per `(provider, external_id)` with version-guarded writes and periodic reconciliation prevents stale regressions.
