---
anti_patterns:
  - description: Writing automatic retry loops, self-healing daemons, background pollers, extra confirmation gates, or test-sandbox degraded modes into a behavioral spec turns temporary harness limits or hypothetical faults into permanent product complexity.
    id: product-first-spec.spec.speculative-defenses-and-sandbox-requirements
    name: Speculative defenses or sandbox workarounds written into the spec
    severity: warn
applies_when: an author or reviewer is considering adding automatic retries, self-healing loops, background polling, extra persisted state machines, redundant confirmation gates, or restricted test-sandbox fallback modes into a behavioral specification, and must decide what to cut without weakening core data or privacy safety
id: product-first-spec.spec.restrain-speculative-defenses-and-sandbox-workarounds
severity: warn
stage: spec
tech_stack:
  - spec-driven-development
title: Keep Specs Free of Speculative Defenses and Sandbox Workarounds
---

**Decision:** Specify for normal supported operating environments, reject speculative
retry/polling/self-healing machinery and test-sandbox fallbacks from behavioral specs, and prefer
clean bounded failures—while holding core data-integrity and privacy safety floors intact.

- **Target normal supported environments:** Base contracts on the real runtime users and Agents
  operate in. Never turn locked-down CI or agent-sandbox restrictions (blocked loopback sockets,
  read-only `$HOME`, disabled network) into product requirements, `sandbox-degraded` modes, or
  acceptance criteria.
- **Cut preemptive defensive machinery:** Reject automatic recovery loops, multi-attempt retries,
  background watchers/pollers, extra persisted state machines, and redundant confirmation gates
  unless a realistic fault reachable in normal environments causes material harm that explicit error
  handling cannot contain.
- **Prefer bounded failure over hidden self-healing:** For rare or non-critical failures (e.g., disk
  error appending a best-effort log), specify a clean bounded error or isolated skip instead of
  permanent background repair machinery.

**Limits:** Restraint never trims core safety floors—keep requirements defending: (1)
**authoritative data integrity** (realistic errors preserve configs/DBs/saved records with atomic
replacement, zero half-written state); (2) **no silent risky guesses** when guessing could lose
data, weaken security, or break contracts; and (3) **default privacy boundary** (local logs, state,
and queries never transmit user privacy or project contents externally without explicit user
action). If offline or locked-down enterprise operation is an explicit product requirement, treat it
as a supported user situation rather than a test sandbox.
