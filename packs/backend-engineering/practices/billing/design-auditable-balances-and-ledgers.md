---
id: backend-engineering.billing.design-auditable-balances-and-ledgers
title: Model Auditable Balances, Reservations, and Settlement Invariants Safely
stage: design
severity: warn
tech_stack: [backend]
applies_when: designing wallet balances, credit accounts, payouts, refunds, reservations/holds, or double-entry financial ledgers in a backend service
anti_patterns:
  - id: backend-engineering.billing.mutable-balance-without-ledger-or-overdraft-guard
    name: Mutate a balance counter in place without immutable entries or atomic overdraft protection
    description: Updating balance = balance - amount without append-only entries destroys auditability, balanced entries alone do not prevent concurrent overdrafts, and naive locking invites AB-BA deadlocks or global bottlenecks.
    severity: warn
---

**Decision:** Back auditable monetary or credit balances with **immutable append-only journal entries** (separating accounting balance, overdraft invariants, and scoped idempotency), verify lock ordering and deadlock retries for multi-account transfers, and use holds/captures only where reservation and settlement are genuinely separate steps.
- **Separate accounting balance, overdraft invariants, and idempotency:** Updating `UPDATE wallets SET balance = balance - 10` leaves no forensic trail when disputes occur. Record immutable journal headers (`ledger_entries` keyed on the business **idempotency scope**, e.g., `(tenant_id, operation_type, idempotency_key)`—not `(op, account)`, since one operation can post multiple legs to one account) plus child `ledger_lines` defining explicit per-unit/currency balance rules (multi-currency entries require explicit FX clearing accounts or per-currency zero-sum balance). **Balanced entries alone do not stop concurrent overdrafts**—enforce non-negative available balance atomically (`WHERE available >= $amount` or verified account-level serialization).
- **Avoid transfer deadlocks & global system-account bottlenecks:** When transferring between multiple user accounts, verify the engine's actual lock acquisition order (note SQL `ORDER BY` does not guarantee physical lock order across all engines, indexes, triggers, or foreign keys—still handle deadlock retries!). Avoid row-locking a single shared hot system account (`platform_revenue`) on every user spend; aggregate system accounts asynchronously or via sharded sub-accounts.
- **Use holds only when reserve and settlement are split; correct via adjustments:** Where authorization/reservation precedes final settlement, record explicit expiring `hold` entries followed by `capture`/`release`; direct instant adjustments need no synthetic hold step. Never `UPDATE`/`DELETE` posted entries—issue compensating `refund`/`adjustment` entries.

**Limits:** Non-financial counters (likes, views, coarse rate-limit buckets) do not need accounting ledgers, and simple internal credit balances without multi-party accounting may use a single-entry append-only ledger plus atomic balance projection rather than full double-entry charts of accounts.

**Example:** Mutating `users.credits` directly lets concurrent spends overdraft to `-50` with no audit trail, and locking transfer accounts in caller order triggers AB-BA deadlocks. Append-only journal headers + balanced lines, scoped idempotency, atomic `available >= cost` checks, and deadlock-safe lock ordering close both failures.
