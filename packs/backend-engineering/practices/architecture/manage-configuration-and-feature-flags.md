---
id: backend-engineering.architecture.manage-configuration-and-feature-flags
title: Separate Static Config, Dynamic Settings, and Expiring Feature Flags
stage: design
severity: warn
tech_stack: [backend]
applies_when: adding environment variables, service configuration loaders, runtime feature flags, gradual rollouts, or kill switches in a backend service
anti_patterns:
  - id: backend-engineering.architecture.unvalidated-config-or-permanent-flag-rot
    name: Read raw env vars lazily in business logic or let temporary rollout flags accumulate forever
    description: Scattered process.env reads fail at runtime hours after deploy, and unowned feature flags create untested combinatorial branch explosions and accidental stale defaults.
    severity: warn
---

**Decision:** Parse and validate all deploy-time configuration once at startup into a typed config object, keep dynamic feature flags distinct from static infra config, design every flag with a safe default on store outage, and enforce an explicit cleanup lifecycle for temporary rollout flags.
- **Validate active startup config once and fail fast:** Read environment variables and config files in one bootstrap module (never scattered `process.env.X` / `os.Getenv` inside request handlers), validating types, ranges, URLs, and production secrets **required by the active process role or enabled features** before accepting traffic—without requiring unrelated optional integration secrets on multi-mode binaries (`api`/`worker`/`migrate`).
- **Separate temporary rollout flags from permanent operational switches:** Tag every feature flag with its type—**temporary release/experiment flag** (must have an owner and removal target once 100% rolled out) vs. **permanent kill switch / plan entitlement** (explicitly maintained and tested in both states). Keep flag checks at clean entry/composition points rather than scattering `if (flag)` deep across 15 helpers.
- **Match flag evaluation consistency & outage behavior to risk:** For **UX rollout flags and experiments**, evaluate against a local cached snapshot (never blocking hot paths on a remote flag service) with an explicit safe default (fail-closed for privileged features, fail-open only for safe non-critical UX) and record the evaluated variant for debugging. For **strong-consistency authorization, billing entitlement, or compliance kill switches**, do not rely on a loosely cached rollout flag—read from the authoritative policy/entitlement store (or fail closed when freshness cannot be guaranteed).

**Limits:** Small local scripts with 2–3 CLI flags do not need a flag platform; simple boolean operational kill switches backed by env config do not need a remote flag service.

**Example:** A handler checks `process.env.BILLING_V2 === "true"` in six files while three expired rollout flags remain nested inside checkout logic, leaving an untested 8-branch matrix and causing silent fallback when a typo sets `BILLING_V2=1`. Centralizing validated config at boot and deleting rolled-out flags keeps behavior predictable.
