---
id: code-review.contracts.check-compatibility-and-migrations
title: Check Public Contracts, Config Defaults, and Upgrade Compatibility
stage: review
severity: warn
tech_stack: [code-review]
applies_when: reviewing a diff that changes public APIs, CLI flags or outputs, config schemas or defaults, wire or file formats, shared types, serialized state, or database migrations
anti_patterns:
  - id: code-review.contracts.checked-only-migrated-caller
    name: Verify only the callers updated in this diff
    description: A contract, default, wire format, or schema change looks consistent against the diff's own updated callers and tests while silently breaking unmigrated callers, persisted data, or rolling deployments.
    severity: warn
---

**Decision:** Never judge a contract change solely against callers updated in the same diff—check unmigrated callers, existing configs, and persisted data; unannounced breaking changes to supported contracts are **Fix in this PR**.
- **Unmigrated callers & public interfaces:** Search all callers, adapters, SDKs, CLI wrappers, and docs for changed signatures, HTTP/RPC payloads, error shapes, exit codes, or stdout/JSON outputs; verify removed, renamed, or newly required fields do not break unupdated callers.
- **Config schemas, env vars & defaults:** Trace an existing deployment starting with its old config or without the new setting; check precedence, zero/empty vs. omitted values, and whether invalid settings fail clearly instead of silently falling back.
- **Persisted state & wire formats:** Check new code reading old DB rows, cache entries, queued messages, lockfiles, or local files; where the repo supports rolling deploys or downgrades, check old code reading new records too.
- **Silent coercion:** Watch parsers or shims that silently truncate, coerce, or drop unsupported values and report success when the contract requires rejecting them or preserving exact semantics.

**Limits:** If rolling multi-replica or downgrade support is not established in repo code/docs, raise backward-read risk as an open question or non-blocking note rather than blocking. Intentional breaking changes matching PR scope/versioning policy—or internal symbols whose every in-repo caller is updated atomically—are not defects.
