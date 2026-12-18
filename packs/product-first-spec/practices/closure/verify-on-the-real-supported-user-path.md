---
anti_patterns:
  - description: Closing a spec-driven change and promoting change-scoped delta specs into canonical specs on the strength of mocked unit tests or schema linters alone leaves real packaging, permissions, and end-to-end UX defects hidden until users hit them.
    id: product-first-spec.closure.unit-tests-substituted-for-real-path-acceptance
    name: Unit tests or schema checks substituted for real-path acceptance
    severity: warn
applies_when: implementation and automated unit suites for a spec-driven change are green, and the author must decide what end-to-end verification on a real built artifact or supported runtime environment is required before closing the change and promoting change-scoped specs
id: product-first-spec.closure.verify-on-the-real-supported-user-path
severity: warn
stage: closure
tech_stack:
  - spec-driven-development
title: Verify Product and Failure Paths on a Real Supported Environment Before Closure
---

**Decision:** Before closing a change or merging spec deltas into living capability specs, run the
real built artifact end to end on a supported environment across happy paths, distinct supported
situations, and key realistic failures—never treat mocked unit tests or schema checks as sufficient
acceptance.

- **Exercise the real built artifact end to end:** On the actual compiled binary, staging service,
  or built app in a real supported runtime/install layout (not mocked unit harnesses), verify:
  - the full normal path from `product.md` (exact outputs, status/exit codes, resulting state);
  - each reachable distinct supported user situation declared in the product plan; and
  - key realistic failure/recovery paths (confirming authoritative user data and prior working state
    survive intact and the single documented next step works).
- **Back every spec scenario appropriately:** Cover every `WHEN`/`THEN` scenario via real-path
  execution or targeted automated tests matching its boundary, with real-path execution proving the
  integrated user flow.
- **Promote specs only after verification closes:** Merge deltas into living specs and retire the
  temporary change plan only after real-path checks pass; explicitly record any unverified boundary
  rather than claiming full acceptance.

**Limits:** When a target OS or external integration is unavailable locally (e.g., macOS signing
from Linux), run every reachable real path locally, delegate the remaining target to CI or a real
host, and state that split explicitly—never claim cross-OS or external-service verification from
mocks.
