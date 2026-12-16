---
id: backend-engineering.modeling.model-explicit-state-machines-and-invariants
title: Model Domain Lifecycles with Explicit State Machines Instead of Tangled Flags
stage: design
severity: warn
tech_stack: [backend]
applies_when: designing database schemas or domain models for entities with lifecycles (orders, subscriptions, jobs, approvals, documents, payouts) and defining allowed state transitions and invariants
anti_patterns:
  - id: backend-engineering.modeling.boolean-flag-soup
    name: Represent an entity lifecycle with overlapping booleans and nullable timestamps
    description: Combining independent flags like is_paid, is_cancelled, is_shipped, and is_refunded permits contradictory states and forces every caller to guess precedence rules.
    severity: warn
---

**Decision:** Represent every multi-stage entity lifecycle with an explicit **state enum**, a centralized **legal transition table**, and database constraints matching state-dependent fields—never an uncoordinated cluster of booleans that allows impossible states.
- **Replace tangled flags with explicit state(s) & centralized transitions:** Four mutually interacting booleans create 16 combinations even when only 5 stages are valid (what does `is_paid=true, is_cancelled=true, shipped_at!=null` mean?). Model each **mutually exclusive** lifecycle dimension with its own explicit `status` enum (for example, separating independent `payment_status`, `fulfillment_status`, and `refund_status` sub-lifecycles rather than forcing a Cartesian explosion into one global enum), centralize legal `(from -> to)` transitions in one domain module, and enforce `WHERE status = expected_from` atomically on update.
- **Align nullable fields and timestamps to states with DB checks:** If `status = 'completed'` requires `completed_at IS NOT NULL` (or `status = 'failed'` requires `error_code IS NOT NULL`), encode that invariant with a `CHECK` constraint or typed discriminated union so partial half-updated rows cannot exist.
- **Make terminal states explicit and idempotent:** Distinguish terminal states (`cancelled`, `expired`, `refunded`) from retryable/reopenable states, and define clearly whether repeating the same transition (`cancel` on an already-cancelled order) is an idempotent no-op or a `409 Conflict`.

**Limits:** Genuinely orthogonal attributes (e.g., `email_verified` and `mfa_enabled`) or parallel independent sub-lifecycles (payment vs. fulfillment) should remain separate fields/enums rather than being forced into one bloated global state enum.

**Example:** An order table tracks `paid`, `cancelled`, `refunded`, and `fulfilled` as four tangled booleans; a race between capture and user cancel sets contradictory flags and three services disagree on precedence. Separating independent `payment_status` and `fulfillment_status` enums—each with its own transition map, while atomically checking both dimensions in the same `UPDATE ... WHERE` for any business-forbidden cross-dimension combination—eliminates contradictions without one bloated global enum.
