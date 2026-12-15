---
id: code-review.contracts.check-compatibility-and-migrations
title: Check Public Contracts, Config Defaults, and Upgrade Compatibility
stage: review
severity: warn
tech_stack: [code-review]
applies_when: reviewing a diff that changes public APIs, upstream provider adapters, CLI flags or outputs, config schemas or defaults, wire or file formats, shared types, serialized state, or database migrations
anti_patterns:
  - id: code-review.contracts.checked-only-migrated-caller
    name: Verify only migrated callers or freeze extensible upstream contracts
    description: A contract change looks consistent against updated tests while breaking unmigrated callers or persisted data, or an overly rigid adapter allowlist/hardcoded version breaks forward compatibility with upstream provider evolution.
    severity: warn
---

**Decision:** Judge contract changes against unmigrated callers, existing configs, persisted data, and upstream evolution—unannounced breaking changes to supported contracts are **Fix in this PR**.
- **Unmigrated callers & public interfaces:** Search all callers, adapters, SDKs, CLI wrappers, and docs for changed signatures, HTTP/RPC payloads, error shapes, exit codes, or stdout/JSON outputs; verify removed, renamed, or newly required fields do not break unupdated callers.
- **Forward compatibility on upstream adapters & schemas:** Separate **policy-bearing fields** (cost/model tier, entitlements, quotas, routing, security) from **benign extensible upstream options**. Flag hardcoded point-in-time upstream versions or blanket strict allowlists that silently pin or reject valid non-privileged provider fields—while equally rejecting blind passthrough that lets callers override policy-bearing fields.
- **Config schemas, persisted state & silent coercion:** Trace an existing deployment starting with its old config or without new settings (checking precedence, zero/empty vs. omitted values, fail-clear on invalid values). Check new code reading old DB rows/caches/queues/files (and old code reading new records when rolling deploys or downgrades apply), and flag shims that silently truncate or coerce unsupported values instead of failing per contract.

**Limits:** If rolling multi-replica or downgrade support is not established in repo code/docs, raise backward-read risk as an open question or non-blocking note. Intentional breaking changes matching PR scope/versioning policy—or internal symbols whose every in-repo caller updates atomically—are not defects.
