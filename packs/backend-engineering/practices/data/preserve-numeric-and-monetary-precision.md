---
id: backend-engineering.data.preserve-numeric-and-monetary-precision
title: Preserve Precision, Units, and Bounds for Money, Quotas, and Large IDs
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: computing money, prices, taxes, splits, ledger balances, usage quotas, unit conversions, or handling 64-bit integer IDs across database drivers, JSON, or JavaScript boundaries
anti_patterns:
  - id: backend-engineering.data.float-money-or-precision-loss
    name: Use binary floats for exact decimals or lose precision across intermediate math and JSON
    description: Computing currency with IEEE-754 floats, ignoring intermediate overflow or split remainders, or letting >2^53-1 integer IDs pass through JS Numbers silently corrupts amounts and identifiers.
    severity: warn
---

**Decision:** Keep money and exact quotas in integer minor units or fixed-point `Decimal`/`NUMERIC` end to end (DB driver, intermediate math, wire format), protect 64-bit IDs exceeding JS safe range, and make units and sign rules explicit.
- **Exact decimals end to end:** Binary floats (`float`/`f64`/non-integer JS `number`) cannot represent `0.1` exactly. Use integer minor units (handling zero-decimal JPY and 3-decimal KWD) or exact decimals (`NUMERIC`, Python `Decimal`, `rust_decimal`) with ISO currency code, and check DB driver decoding (string vs. float).
- **Intermediate overflow & split remainders:** Even when final amounts fit safe integers, intermediate products (`amount * bps`, `price * qty * tax`) can overflow `i32`/`u64` or exceed `2^53 - 1`. Define rounding mode (`HALF_EVEN`/`HALF_UP`) and allocate split remainders deterministically so parts sum to the exact total.
- **64-bit IDs across JSON/JS & explicit units/signs:** JS `Number` is exact only within `±(2^53 - 1)`—serialize Snowflake IDs, 64-bit `BIGINT` keys, and nanosecond timestamps as JSON strings when values can exceed safe range. Name units explicitly (`timeoutMs`, `amountCents`), reject `NaN`/`Infinity`/zero-division, and allow negative amounts where refunds/credits/reversals are contracted while rejecting negative order quantities.

**Limits:** JS `number` integers whose intermediate and final math stay within `±(2^53 - 1)` are exact; approximate metrics, latency percentiles, ML scores, and coordinates legitimately use floats.

**Example:** Computing `price * qty * (1 + tax)` in floats drifts by 1 cent on reconciliation, and sending 64-bit Snowflake `invoice_id` as a JSON number silently rounds it in browsers. Minor-unit/Decimal math with deterministic remainder allocation and string-serialized 64-bit IDs prevent both.
