---
id: backend-engineering.billing.preserve-numeric-and-monetary-precision
title: Preserve Precision, Units, and Bounds for Money, Quotas, and Large IDs
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: computing money, prices, taxes, splits, ledger balances, usage quotas, unit conversions, or handling 64-bit integer IDs across database drivers, JSON, or JavaScript boundaries
anti_patterns:
  - id: backend-engineering.billing.float-money-or-precision-loss
    name: Use binary floats for exact decimals or lose precision across intermediate math and JSON
    description: Computing currency with IEEE-754 floats, ignoring Decimal scale/rounding or intermediate overflow, or letting >2^53-1 integer IDs pass through JS Numbers silently corrupts amounts and identifiers.
    severity: warn
---

**Decision:** Keep money and exact quotas in integer minor units or properly configured fixed-point `Decimal`/`NUMERIC` types end to end (DB driver, intermediate math, wire format), protect 64-bit IDs exceeding JS safe-integer guarantees, and make units and sign rules explicit.
- **Exact decimals end to end—including `Decimal` scale & driver decoding:** Binary floats (`float`/`f64`/non-integer JS `number`) cannot represent `0.1` exactly. Use integer minor units (accounting for zero-decimal JPY and 3-decimal KWD) or exact decimals (`NUMERIC`, Python `Decimal`, `rust_decimal`) paired with the ISO currency code—and explicitly configure `Decimal` precision, scale, and rounding context (merely switching to `Decimal` does not prevent truncation or wrong intermediate rounding). Check DB driver decoding (string vs. float) across storage and JSON.
- **Intermediate overflow & split remainders:** Even when final amounts fit safe integers, intermediate products (`amount * bps`, `price * qty * tax`) can overflow `i32`/`u64` or exceed `2^53 - 1`. Define rounding mode (`HALF_EVEN`/`HALF_UP` per contract) and allocate split remainders deterministically so parts sum to the exact total.
- **64-bit IDs across JSON/JS & explicit units/signs:** Outside `±(2^53 - 1)` (`9007199254740991`), JavaScript `Number` no longer guarantees every integer is uniquely representable or reliably comparable (even though specific powers like `2^53` happen to be exact)—serialize Snowflake IDs, 64-bit `BIGINT` keys, and nanosecond timestamps as JSON strings whenever values can exceed the safe-integer range. Name units explicitly (`timeoutMs`, `amountCents`), reject `NaN`/`Infinity`/zero-division, and allow negative amounts where refunds/credits/reversals are contracted while rejecting negative order quantities.

**Limits:** JS `number` integers whose intermediate and final math stay within `±(2^53 - 1)` are exact; approximate metrics, latency percentiles, ML scores, and coordinates legitimately use floats.

**Example:** Computing `price * qty * (1 + tax)` in floats drifts by 1 cent on reconciliation, and sending 64-bit Snowflake `invoice_id` as a JSON number silently rounds adjacent IDs above `2^53 - 1` in browsers. Minor-unit/configured-Decimal math with deterministic remainder allocation and string-serialized 64-bit IDs prevent both.
