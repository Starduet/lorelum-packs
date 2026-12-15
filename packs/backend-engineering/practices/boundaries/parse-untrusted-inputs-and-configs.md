---
id: backend-engineering.boundaries.parse-untrusted-inputs-and-configs
title: Parse Untrusted Inputs, Configs, Patch Intent, and Signed Webhooks Safely
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: parsing external API payloads, PATCH updates, signed webhooks, environment variables, or YAML/JSON/TOML configuration files at a backend ingress boundary before routing, verifying, or mutating state
anti_patterns:
  - id: backend-engineering.boundaries.trust-unvalidated-cast-or-altered-signed-input
    name: Trust unvalidated casts, alter signed inputs before verification, or lose sparse-update intent
    description: Relying on static casts, letting framework parsers alter signed webhook bytes before verification, or conflating omitted, null, and falsy fields causes silent rule matches, broken verification, or overwritten data.
    severity: warn
---

**Decision:** Validate untrusted payloads and configs at runtime against exported type contracts, preserve exact signed webhook inputs before body parsing alters them, and keep omitted, `null`, and falsy values distinct per endpoint contract.
- **Preserve exact signed webhook inputs before parsing:** Providers sign different inputs (e.g., `timestamp + "." + rawBody` or URL + sorted form params) with HMACs or asymmetric keys. Never let body-parsing middleware, JSON re-serialization, or proxies alter the signed input before verification; verify with the protocol's verifier (constant-time compare for MACs; library verify for public keys) plus freshness/replay checks before acting on the payload.
- **Fail closed on malformed configs:** Never rely on compile-time casts (`as Config`) or unchecked deserialization. Keep exported types and runtime schemas aligned, and reject missing, `null`, or wrong-typed rules/allowlists/selectors instead of falling through to match-all defaults.
- **Keep omitted, `null`, and falsy values distinct:** Avoid truthy fallbacks (`cfg.limit || DEFAULT`) that clobber explicit `0`, `false`, or `""`. On `PATCH`, follow the API contract (RFC 7396 Merge Patch deletes on `null`; RFC 6902 separates `remove` from `null`; custom APIs may forbid/reset `null`) and never deserialize sparse edits into zero-defaulted structs that overwrite untouched columns.
- **Unknown fields & dialect quirks:** Decide explicitly whether unknown keys reject (config typos) or ignore (forward compat), and watch YAML 1.1 unquoted `on`/`off`/`no` booleans and Go zero-value structs.

**Limits:** Internal helpers behind one verified ingress boundary need no second schema pass; preserve optional query filters (`?status=` omitted) and provider SDKs that legitimately parse params before verifying URL+param signatures.

**Example:** Loading YAML rules via `as RuleConfig` lets an empty matcher match everything, while global JSON middleware forces `JSON.stringify(req.body)` before HMAC verification, breaking valid webhooks. Runtime schema validation and route-level raw-byte capture fix both.
