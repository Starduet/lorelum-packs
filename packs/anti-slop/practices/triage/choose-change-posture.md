---
anti_patterns:
  - description: Entering tangled legacy code or a high-risk refactor without choosing a posture—either stuffing new branches directly into rot or launching an unauthorized rewrite while burdening simple local edits with unnecessary ceremony.
    id: anti-slop.triage.unbounded-rewrite-or-blind-patch
    name: Unbounded rewrite or blind patching
    severity: warn
applies_when: about to modify a tangled legacy module, an overgrown handler mixing auth, persistence, and side effects, or a cross-file structural boundary, start a 0-to-1 greenfield slice, contain a live incident, or run an explicit structural self-check, and needing to pick a change posture without expanding scope
id: anti-slop.triage.choose-change-posture
severity: warn
stage: triage
tech_stack:
  - software-engineering
title: Choose a Structural Change Posture and Cap Scope
---

**Decision:** Before designing or coding a non-trivial feature, bugfix, or refactor in existing
code—especially messy, long, multi-concern, flag-heavy, or lightly tested modules—choose one change
posture, cap scope to the requested change, and fetch the 1–3 matching follow-up Practices below
(skip only typos, copy, or single-constant edits).

- **Pick one posture:**
  - **0->1 greenfield -> anchor durable boundaries:** Invest rigor in schemas, state transitions,
    and external contracts; keep internals flat and replaceable.
  - **1->100 evolution -> reshape active boundaries:** Keep existing contracts while splitting
    diverging flows, unifying lockstep rules, or retiring superseded paths in the active area.
  - **Tangled legacy -> isolate via seam:** Open a narrow seam at the dirty edge for new behavior
    and leave untouched rot alone.
  - **Live incident -> minimal containment:** Fix the upstream invariant within recovery budget;
    otherwise stabilize only the affected path with alerting intact plus a tracked follow-up and
    Exit Test.
- **Exempt trivial edits & cap scope:** Skip triage for typos, copy edits, or single-constant tweaks
  in clean code. Seeing decay nearby never authorizes rewriting unrelated modules.
- **Fetch 1–3 matching follow-up Practices by exact ID** (each `lore get <id>` standalone—in
  parallel when supported; never chain with `;`, mix with file dumps, or truncate):
  - _Messy/coupled code:_ `anti-slop.legacy.isolate-new-behavior-with-a-seam` (dirty-edge seam),
    `anti-slop.legacy.contain-inherited-representations` (`-1`/magic/flag quirks),
    `anti-slop.legacy.characterize-uncertain-behavior-before-changing` (unclear callers/fallbacks).
  - _Flows, rules, layers, 0->1:_ `anti-slop.evolution.split-diverging-flows-instead-of-flag-soup`,
    `anti-slop.evolution.share-rules-that-change-together`,
    `anti-slop.evolution.require-real-job-for-layers-and-splits`,
    `anti-slop.evolution.anchor-greenfield-on-durable-boundaries`.
  - _State, errors, root cause:_ `anti-slop.semantics.keep-one-authority-for-state`,
    `anti-slop.semantics.preserve-failure-and-state-distinctions`,
    `anti-slop.semantics.fix-the-broken-assumption-not-the-symptom`.
  - _Migrations, shims, debug cleanup:_ `anti-slop.lifecycle.bound-temporary-paths-and-dual-worlds`,
    `anti-slop.lifecycle.retire-superseded-code-and-fake-shims`,
    `anti-slop.lifecycle.reset-shape-after-trial-and-error-fixes`. Consult
    [probes and symptom index](resource:references/probes-and-symptom-index.md) only for the
    4-regime table or 6 Change Probes.

**Limits:** Distinct from `agentic-coding.planning.decide-scope-and-stop-conditions` (task admission
and delivery stop criteria); this Practice governs structural posture. Do not require triage for
trivial edits, and do not use scope caps to excuse new decay in code you write. Stop once one
posture, a structural boundary, and 1–3 follow-up IDs are chosen.
