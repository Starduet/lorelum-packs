---
id: code-review.contracts.check-compatibility-and-migrations
title: Check Public Contracts, Config Defaults, and Upgrade Compatibility
stage: review
severity: warn
tech_stack: [code-review]
applies_when: reviewing a diff that changes public APIs, response or event payloads, enums, serialization, upstream provider adapters, CLI flags or outputs, config schemas or defaults, wire or file formats, shared types, serialized state, or database migrations
anti_patterns:
  - id: code-review.contracts.checked-only-migrated-caller
    name: Assume additive changes are safe or lock consumers to rigid schemas
    description: Treating added fields, new enum values, or wire-format tweaks as non-breaking without checking strict/unmigrated consumers or persisted readers, or locking consumers/adapters to unknown-field rejections or hardcoded upstream versions.
    severity: warn
---

**Decision:** Judge contract changes against unmigrated callers, existing configs, persisted data, and upstream evolution—proven unannounced breaks or overly strict external-response decoders are **Fix in this PR**.
- **Breaking & additive-looking wire changes:** Trace callers, SDKs, schemas, and CLI wrappers across changed signatures, payloads, error codes/shapes, exit codes, and structured `stdout` (send logs/warnings to `stderr`). Beyond removed, renamed, or newly required fields, check **additive-looking breaks**: new response/event fields or enum values hitting strict/closed decoders (e.g., `deny_unknown_fields`, `additionalProperties: false`, exhaustive switches, payload signatures), `null`-vs-omitted flips (`omitempty`), numeric-precision/timestamp shifts, and unversioned cursor or ordering changes.
- **Consumer & adapter forward compatibility:** Separate **own-API input validation** and **policy-bearing fields** (tier, entitlements, quotas, routing, auth) from **external responses and benign upstream options**. Flag strict unknown-field rejection, blanket allowlists, or hardcoded upstream versions on external payload consumers—and closed enum decoders unless failing closed on unknown critical enum states (e.g., billing/auth) is explicitly required—while rejecting blind passthrough of policy-bearing fields.
- **Configs, persisted state & silent coercion:** Trace existing deployments starting with old configs or omitted settings (precedence, zero/empty vs. omitted, fail-clear on invalid values). Check new code reading old DB rows/caches/queues/files—and old decoders reading new records or configs during rolling deploys or downgrades—and flag shims silently truncating or coercing unsupported values.

**Limits:** When our additive output has unseen external consumers (without a contract promising unknown-field/enum tolerance) or rolling/downgrade support is unestablished, raise consumer-break or backward-read risk as a **non-blocking note or open question** rather than blocking. Intentional breaking changes matching PR scope/versioning policy—or internal symbols updated atomically with every in-repo caller—are not defects.
