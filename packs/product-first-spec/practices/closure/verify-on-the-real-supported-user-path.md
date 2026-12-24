---
anti_patterns:
  - description: Closing a behavior-changing task on mocked unit tests or schema linters alone—or abandoning real-path verification entirely when a legacy repository cannot boot a full local staging stack—leaves packaging, permission, wiring, and real UX defects hidden until users hit them.
    id: product-first-spec.closure.unit-tests-substituted-for-real-path-acceptance
    name: Pure mocks substituted for real-path verification or ladder abandoned in legacy repos
    severity: warn
applies_when: implementation and unit tests for a behavior-changing task are green, and the author must choose the strongest reachable real-path verification on a built artifact or legacy runtime before closing the change
id: product-first-spec.closure.verify-on-the-real-supported-user-path
severity: warn
stage: closure
tech_stack:
  - spec-driven-development
title: Verify Happy and Failure Paths Along the Realest Reachable User Path
---

**Decision:** Before closing a behavior-changing task, run happy paths, reachable user variants, and
key realistic failure/recovery flows on the **realest reachable execution path**—never treat mocked
unit tests or schema checks alone as acceptance, and never abandon the brief just because a legacy
repo cannot run full staging locally.

- **Climb the realest-reachable verification ladder (pick the highest rung available):**
  1. _Full built artifact end to end (preferred):_ Run the actual compiled binary, packaged app, or
     staging service in a real supported runtime/install layout across the normal path, reachable
     distinct situations, and key realistic failures (verifying exact outputs, status/exit codes,
     preserved authoritative user data, and the single documented next step).
  2. _Real entry point with minimal external boundary double (legacy/constrained fallback):_ When a
     legacy repo cannot boot all external infrastructure locally, still execute through the **real
     public entry point** (real CLI binary, real HTTP router/handler, real job entry, real schema/DB
     layer) while doubling only the unreachable external dependency—never collapse down to mocked
     internal helper calls.
  3. _Explicit gap handoff (never silent):_ For any target OS, signing flow, or external integration
     unreachable locally, verify every reachable rung locally, delegate the remaining rung to CI or
     a real host, and disclose the exact unverified boundary in the closing report or PR.
- **Back every `WHEN`/`THEN` scenario at its real boundary:** Cover individual scenarios via
  real-path execution or targeted automated tests matching their boundary, with the realest-path run
  proving the integrated user flow.

**Limits:** Never claim cross-OS, packaged-binary, or external-service acceptance from mocks.
Explicit handoff distinguishes completed local verification from pending external acceptance—it does
not substitute for full acceptance of a promised behavior or authorize publishing unverified
behavior as shipped until CI or staging completes the remaining rung.
