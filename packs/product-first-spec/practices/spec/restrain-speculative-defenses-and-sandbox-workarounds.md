---
anti_patterns:
  - description: Writing automatic retry loops, self-healing daemons, background pollers, redundant cross-layer checks, extra confirmation gates, or test-sandbox degraded modes into behavioral contracts turns temporary harness limits or hypothetical faults into permanent product complexity.
    id: product-first-spec.spec.speculative-defenses-and-sandbox-requirements
    name: Speculative defenses or sandbox workarounds written into the contract
    severity: warn
applies_when: considering adding automatic retries, self-healing loops, background polling, extra persisted state machines, redundant confirmation gates, or restricted test-sandbox fallback modes into a behavioral contract and deciding what to cut without weakening data or privacy safety
id: product-first-spec.spec.restrain-speculative-defenses-and-sandbox-workarounds
severity: warn
stage: spec
tech_stack:
  - spec-driven-development
title: Keep Contracts Free of Speculative Defenses and Sandbox Workarounds
---

**Decision:** Specify for normal supported operating environments, require concrete evidence before
adding retries/pollers/self-healing/extra state machines, reject test-sandbox workarounds from
product behavior, and prefer clean bounded failures—while holding core data-integrity and privacy
safety floors intact.

- **Target normal supported environments:** Base contracts on the real runtime users and Agents
  operate in. Never turn locked-down CI or agent-sandbox restrictions (blocked loopback sockets,
  read-only `$HOME`, disabled network) into product requirements, `sandbox-degraded` modes, or
  acceptance criteria.
- **Demand evidence before adding defensive machinery:** Reject automatic recovery loops,
  multi-attempt retries, background watchers/pollers, extra persisted state machines, redundant
  cross-boundary re-validation, and extra confirmation gates unless an observed or realistic
  high-impact failure in normal environments causes material harm that explicit error handling
  cannot contain. Otherwise park under `Deferred` with the evidence threshold that would justify
  adding it later.
- **Prefer bounded failure over hidden self-healing:** For rare or non-critical failures (e.g., disk
  error appending a best-effort log), specify a clean bounded error or isolated skip instead of
  permanent background repair machinery.

**Limits:** Restraint never trims core safety floors—keep obligations defending: (1) **authoritative
data integrity** (realistic errors preserve configs, DBs, and saved records with atomic replacement,
zero half-written state); (2) **no silent risky guesses** when guessing could lose data, weaken
security, or break contracts; and (3) **default privacy boundary** (local logs, state, and queries
never transmit user privacy or project contents externally without explicit user action). If offline
or air-gapped operation is an explicit product requirement, treat it as a supported user situation
rather than a test sandbox.
