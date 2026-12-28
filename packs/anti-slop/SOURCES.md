# Sources and provenance

`anti-slop@0.1.2` synthesizes durable structural engineering judgment for preventing code decay across multi-PR evolution, designed to complement `agentic-coding` (single-task execution discipline) and `code-review` (diff review) without overlapping their decision boundaries.

## Synthesis grounding

- **Legacy modification and seams:** Draws on established working-with-legacy-code principles (Michael Feathers's seam model and characterization tests, and Chesterton's Fence for understanding before altering unexplained code) distilled into concrete coding-moment decisions.
- **Modular evolution and change alignment:** Draws on software design fundamentals on isolating hard-to-reverse boundaries, aligning shared abstractions to shared reasons to change (David Parnas's information hiding and Sandi Metz's cost-of-wrong-abstraction lens), avoiding boolean-flag control coupling, and requiring real semantic jobs for layers rather than cosmetic helper fragmentation (John Ousterhout's deep-module perspective).
- **State authority, semantic fidelity, and root-cause repair:** Draws on single-source-of-truth state modeling, parse-don't-validate / make-illegal-states-unrepresentable principles, and upstream invariant repair over symptom suppression.
- **Migration and patch lifecycle:** Draws on strangler/parallel-change migration discipline (explicit authority during overlap and observable exit conditions), deleting dead internal shims while honoring real external contracts, and resetting patch shape after iterative debugging.
- **Companion-Pack boundary separation:** Every Practice was explicitly checked against `agentic-coding`, `code-review`, and `react-web-craft` in this repository so overlapping concerns route to their owning Pack rather than duplicating rules.

## Practice map

| Practice ID | Primary decision focus | Distinct from companion Packs |
| --- | --- | --- |
| `anti-slop.triage.choose-change-posture` | Structural posture & scope cap before tangled legacy or cross-file edits (typos, copy, and single-constant edits exempt) | Task scope/stop conditions (`agentic-coding.planning.decide-scope-and-stop-conditions`) |
| `anti-slop.legacy.isolate-new-behavior-with-a-seam` | Narrow clean seam at dirty legacy edges | PR scope/complexity review (`code-review.maintainability.weigh-complexity-and-scope`) |
| `anti-slop.legacy.contain-inherited-representations` | One-time boundary translation of legacy fields & sentinel values | Incoming-fact validation ownership (`agentic-coding.implementation.validate-at-the-owning-boundary`) |
| `anti-slop.legacy.characterize-uncertain-behavior-before-changing` | Pin observable legacy behavior before modifying confusing code | Choosing assertions for known requirements (`agentic-coding.testing.assert-observable-behavior`) |
| `anti-slop.evolution.anchor-greenfield-on-durable-boundaries` | Rigor on hard-to-reverse 0→1 boundaries, flat replaceable internals | Comparing candidate end-to-end designs (`agentic-coding.implementation.choose-smallest-sufficient-design`) |
| `anti-slop.evolution.share-rules-that-change-together` | Bidirectional share-vs-separate rule by shared business decision | Checking existing helpers (`agentic-coding.implementation.inspect-and-reuse-existing-capability`) & component ownership (`agentic-coding.implementation.place-shared-cross-boundary-rules-in-owning-component`) |
| `anti-slop.evolution.split-diverging-flows-instead-of-flag-soup` | Split diverging semantics into entry points instead of mode/flag branching | PR maintainability review (`code-review.maintainability.weigh-complexity-and-scope`) |
| `anti-slop.evolution.require-real-job-for-layers-and-splits` | Require a concrete boundary job for wrappers, interfaces, and helper splits | Candidate design minimalism (`agentic-coding.implementation.choose-smallest-sufficient-design`) |
| `anti-slop.semantics.keep-one-authority-for-state` | Compute derived state by default; declare write authority & sync when caching | React-specific state rules (`react-web-craft`) |
| `anti-slop.semantics.preserve-failure-and-state-distinctions` | Keep failure, unknown, absent, and valid-empty distinct in types and returns | Recovery ownership (`agentic-coding.implementation.make-recovery-behavior-explicit`) & diff fallback review (`code-review.correctness.check-control-flow-and-fallbacks`) |
| `anti-slop.semantics.fix-the-broken-assumption-not-the-symptom` | Trace and fix upstream broken invariants instead of silencing crash sites | Test failure diagnosis (`agentic-coding.testing.classify-failure-before-changing-test`) |
| `anti-slop.lifecycle.bound-temporary-paths-and-dual-worlds` | Single authority during overlap, feature freeze on retiring path, observable Exit Test | Reviewing migration diffs (`code-review.contracts.check-compatibility-and-migrations`) |
| `anti-slop.lifecycle.retire-superseded-code-and-fake-shims` | Delete superseded internal paths, uncontracted shims, code graveyards, and what-comments | Auditing newly added diff items (`agentic-coding.review.run-subtractive-review-before-commit`) |
| `anti-slop.lifecycle.reset-shape-after-trial-and-error-fixes` | Reset final patch shape after multi-round trial-and-error debugging | Auditing added diff items before commit (`agentic-coding.review.run-subtractive-review-before-commit`) |

## Provenance boundary

Provenance records the engineering ideas and repository boundaries behind these Practices. It does not by itself prove retrieval accuracy or downstream behavioral improvement; see `fixtures/anti-slop/` for evaluation fixtures and recorded keyword baselines.
