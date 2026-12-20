# Structural Probes and Symptom Index

Consult this reference **after** choosing your immediate change posture in `anti-slop.triage.choose-change-posture`, when you need to compare engineering regimes, run a quick structural check, or map a concrete coding symptom to one exact Practice ID.

## 1. Four Engineering Regimes

| Regime | Typical situation | Primary decay risk | Default structural posture | Permitted shortcut | Mandatory exit or follow-up |
| --- | --- | --- | --- | --- | --- |
| **0→1 Greenfield** | New service, module, or product slice with no existing callers | Sloppy durable boundaries (schema, state transitions, public API) or premature internal framework | Invest rigor in durable boundaries; keep internal code flat and easy to delete | Inline helpers, simple data structures, deferring internal plugin layers | Strip hardcoded fixtures and prototype bypasses out of the main path before shipping |
| **1→100 Evolution** | Growing codebase with real callers and recurring feature requests | Flag soup, accidental DRY coupling, hollow passthrough layers, duplicated derived state | Share only rules that change together; split diverging flows; require real boundary jobs | Keep two similar blocks separate until their shared decision is proven | Retire superseded internal paths and shims in the same change once replacement lands |
| **Tangled Legacy** | Messy, lightly tested module with historical quirks and unclear callers | Stuffing new branches into god functions, leaking sentinel values, or starting an unauthorized rewrite | Pin uncertain behavior first; open one narrow seam at the dirty edge; translate legacy quirks once | Leave untouched rot outside your seam alone | Keep new logic clean behind the seam; separate behavior-preserving cleanup from behavior change |
| **Live Incident** | Active production outage, crash loop, or data-corruption emergency | Silencing failure signals permanently or turning a hotfix band-aid into permanent architecture | Repair the upstream invariant within the recovery budget; otherwise contain only the affected path while preserving alerting and visibility | Only when root-cause repair exceeds the recovery budget, guard or circuit-break the affected path temporarily | Attach a tracked root-cause follow-up and concrete Exit Test to remove the temporary containment |

## 2. Six Change Probes, Maintenance Obligation, and Exit Test

Use only the probes relevant to the decision in front of you:

1. **Boundary Reversibility Probe:** Which parts of this edit are expensive to change later (persisted schema, state transitions, wire/public contracts) versus cheap to rewrite (internal helpers)? Spend design rigor on the first; keep the second flat.
2. **Reason-to-Change Probe:** If the business policy behind block A changes next quarter, MUST block B change in lockstep? If yes, share one rule; if they can diverge independently, keep them separate.
3. **Flag-Semantics Probe:** Does adding this boolean flag or mode enum merely tune a parameter (e.g., page size, sort direction), or does it alter invariants, side effects, or return contracts? If it alters semantics, split into separate entry points.
4. **Indirection-Job Probe:** What concrete job does this wrapper, interface, or extracted helper perform—translation, policy enforcement, isolation, or multi-caller reuse? If it only forwards arguments or hides five lines for visual tidiness, delete the layer.
5. **Authority & Fidelity Probe:** Does every piece of state have one authoritative writer, and can callers still tell failure, unknown, absent, and valid-empty apart without guessing?
6. **Fresh-Rewrite Shape Probe:** Knowing the true cause now, if you rewrote this patch from a clean slate, which trial-and-error branches, fallback flags, or compatibility shims would vanish? Remove them before finishing.

- **Maintenance Obligation:** Whenever you keep a non-authoritative copy (cache, denormalized column, mirror flag) or a temporary compatibility path, state **who owns synchronization/invalidation** and **what breaks if a future PR edits only one side**.
- **Exit Test:** Every temporary workaround, rollout switch, dual-write/dual-read bridge, or incident containment needs a **concrete observable condition** (metric, date/release milestone, backfill completion + zero legacy reads) that proves the temporary path is ready to delete.

## 3. Symptom-to-Practice Lookup Table

Retrieve only the 1–3 exact Practice IDs matching the decision in front of you:

| Concrete coding symptom or decision fork | Exact Practice ID |
| --- | --- |
| High-risk structural edit, messy legacy entry, greenfield slice, or explicit structural self-check | `anti-slop.triage.choose-change-posture` |
| Adding a new feature/branch inside a giant tangled function or god module | `anti-slop.legacy.isolate-new-behavior-with-a-seam` |
| Legacy `-1`/magic sentinel values, bitmasks, or quirk checks spreading into downstream callers | `anti-slop.legacy.contain-inherited-representations` |
| Editing ugly, lightly tested legacy code whose callers or side effects are unclear | `anti-slop.legacy.characterize-uncertain-behavior-before-changing` |
| Building a 0→1 module—deciding where to be strict vs. flat, and cleaning prototype shortcuts | `anti-slop.evolution.anchor-greenfield-on-durable-boundaries` |
| Two code paths look alike—deciding whether to unify a shared business rule or keep accidental lookalikes separate | `anti-slop.evolution.share-rules-that-change-together` |
| Adding `isDryRun`, `mode`, or `skipValidation` flags to an existing function whose core behavior is diverging | `anti-slop.evolution.split-diverging-flows-instead-of-flag-soup` |
| Adding a passthrough service/interface wrapper or chopping a linear function into single-use micro-helpers | `anti-slop.evolution.require-real-job-for-layers-and-splits` |
| Storing a cached flag, derived total, or mirrored field alongside its source data | `anti-slop.semantics.keep-one-authority-for-state` |
| Coercing errors or unknown states into `[]`, `""`, `0`, `false`, or mutually exclusive boolean flags | `anti-slop.semantics.preserve-failure-and-state-distinctions` |
| Silencing a null dereference, invalid state, or flaky race with `if (!x) return`, `sleep`, or blind retries | `anti-slop.semantics.fix-the-broken-assumption-not-the-symptom` |
| Adding a temporary workaround, rollout flag, or dual-write/dual-read migration bridge | `anti-slop.lifecycle.bound-temporary-paths-and-dual-worlds` |
| Finishing an internal replacement while leaving `_legacy` aliases, commented-out blocks, or what-restating comments | `anti-slop.lifecycle.retire-superseded-code-and-fake-shims` |
| Tests finally pass after several trial-and-error debug rounds, leaving stacked guards and dead attempts in the diff | `anti-slop.lifecycle.reset-shape-after-trial-and-error-fixes` |
