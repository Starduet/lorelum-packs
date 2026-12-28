# Anti-Slop

`anti-slop@0.1.2` (unreleased candidate; latest Registry release `0.1.1`) is a cross-language Knowledge Pack for preventing **structural code decay across time** while writing and editing software—keeping changes that pass today's tests from rotting over the next 5–50 PRs.

Canonical English · [简体中文 companion](./i18n/zh-CN/README.md) · [Probes & symptom index](./references/probes-and-symptom-index.md)

## Boundary with Companion Packs

- **`anti-slop` (this Pack):** Structural judgment during coding and editing—legacy seams, greenfield boundaries, coupling vs. duplication, diverging flows, layer justification, state authority, failure fidelity, root-cause repair, bounded migrations, dead-path retirement, and post-debug patch shape.
- **`agentic-coding`:** Single-task execution discipline—goals, scope/stop conditions, comparing candidate end-to-end designs, incoming validation ownership, recovery ownership, testing, verification evidence, and pre-commit subtractive diff review.
- **`code-review`:** Reviewing existing diffs and PRs in repository context.

## Scenario Navigation

- **Designing or coding a feature, bugfix, or refactor in existing non-trivial code (especially messy, long, multi-concern, flag-heavy, or lightly tested modules):** Run `lore get anti-slop.triage.choose-change-posture` ([Choose a Structural Change Posture and Cap Scope](practices/triage/choose-change-posture.md); skip only typos, copy, or single-constant edits), then fetch only the 1–3 Practices that match your active decision.
- **Touching a tangled module without triggering a rewrite:** [Isolate New Behavior at a Narrow Legacy Seam](practices/legacy/isolate-new-behavior-with-a-seam.md), [Translate Inherited Quirks Once at the Boundary](practices/legacy/contain-inherited-representations.md), [Characterize Uncertain Legacy Behavior Before Changing It](practices/legacy/characterize-uncertain-behavior-before-changing.md).
- **Building 0→1 or evolving growing modules:** [Anchor Greenfield Code on Durable Boundaries and Flat Internals](practices/evolution/anchor-greenfield-on-durable-boundaries.md), [Share Rules That Change Together, Separate Accidental Similarity](practices/evolution/share-rules-that-change-together.md), [Split Diverging Flows Instead of Growing Flag Soup](practices/evolution/split-diverging-flows-instead-of-flag-soup.md), [Require a Real Boundary Job for Every Layer and Helper Split](practices/evolution/require-real-job-for-layers-and-splits.md).
- **Modeling state, errors, or debugging invariants:** [Keep One Authoritative Source for State](practices/semantics/keep-one-authority-for-state.md), [Preserve Failure, Unknown, Absent, and Valid-Empty Distinctions](practices/semantics/preserve-failure-and-state-distinctions.md), [Fix the Broken Assumption, Not the Symptom Site](practices/semantics/fix-the-broken-assumption-not-the-symptom.md).
- **Managing migrations, replacements, and messy debug diffs:** [Bound Temporary Paths and Dual Worlds with an Exit Test](practices/lifecycle/bound-temporary-paths-and-dual-worlds.md), [Retire Superseded Code, Fake Shims, and Restating Comments](practices/lifecycle/retire-superseded-code-and-fake-shims.md), [Reset Patch Shape After Trial-and-Error Debugging](practices/lifecycle/reset-shape-after-trial-and-error-fixes.md).

## Structure (14 Practices across 5 stages)

- `triage/` (1): Change-posture selection, structural scope cap, and direct pass-through exemption for typos, copy, or single-constant edits in clean code.
- `legacy/` (3): Narrow seams at dirty edges, boundary translation for inherited quirks, and characterization tests before changing uncertain code.
- `evolution/` (4): Durable 0→1 boundaries with flat internals, bidirectional change-together sharing, splitting diverging flag-driven flows, and real boundary jobs for layers/helpers.
- `semantics/` (3): Single authoritative state source, explicit failure/unknown/absent/empty distinctions, and upstream invariant repair over crash-site suppression.
- `lifecycle/` (3): Bounded temporary paths and dual-world migrations with Exit Tests, retiring superseded paths/fake shims/what-comments, and resetting patch shape after multi-round debugging.

## Use

Install from the Registry and browse exact IDs:

```sh
lore pack install anti-slop@0.1.1
lore pack list anti-slop
```

Before designing or coding a feature, bugfix, or refactor in existing non-trivial code—especially messy, long, multi-concern, flag-heavy, or lightly tested modules (skip only typos, copy, or single-constant edits):

```sh
lore get anti-slop.triage.choose-change-posture
```

Fetch only the 1–3 targeted follow-up Practices by exact ID, running each `lore get <id>` as its own standalone command (in parallel when supported; never chain with `;` or mix with file dumps):

```sh
lore get anti-slop.legacy.isolate-new-behavior-with-a-seam
```

```sh
lore get anti-slop.legacy.contain-inherited-representations
```

## Repository-Local Layering

Keep universal structural rules in the installed `anti-slop` Pack, and layer repository-specific legacy quarantine zones, forbidden touch areas, or active migration rules locally under `.lorelum/packs/anti-slop/`. Leave `base` omitted (or set to `user`) in `.lorelum/config.yaml` so Lorelum inherits the installed `anti-slop` Pack automatically—do not write `base: anti-slop` in `.lorelum/config.yaml`.

```text
repository/
├── .lorelum/
│   ├── config.yaml            # omit `base` (inherits user Store) so installed anti-slop stays active
│   └── packs/
│       └── anti-slop/
│           ├── pack.yaml      # local overlay for repo-specific quarantine zones & active migrations
│           └── practices/
│               └── legacy/
│                   └── isolate-new-behavior-with-a-seam.md  # optional same-ID local refinement
```

Only override or add what is unique to the repository (for example, naming frozen legacy billing modules or active dual-write cutover Exit Tests); unaffected Practices from the installed `anti-slop` Pack remain active automatically, and derived index caches stay outside `.lorelum/`.

## Non-goals

This Pack does not prescribe language syntax, formatting rules, line-count or cyclomatic-complexity thresholds, framework idioms (use framework Packs such as `react-web-craft`), or PR review workflows (use `code-review`).

See [SOURCES.md](./SOURCES.md) for provenance and synthesis boundaries.

## Release history

- `0.1.2` (unreleased candidate): strengthens the Catalog routing trigger in `pack.yaml` for features, bugfixes, and refactors in existing non-trivial/messy modules (exempting typos, copy, and single-constant edits), adds an inline symptom-to-ID routing list in `anti-slop.triage.choose-change-posture`, enriches `legacy/*` symptom vocabulary, and removes `;`-chained `lore get` commands in favor of standalone reads (issue #73); all 14 `anti-slop` Practice IDs remain unchanged.
- `0.1.1` (immutable release ref `anti-slop-v0.1.1`): updates the companion cross-reference in `anti-slop.evolution.share-rules-that-change-together` from `agentic-coding.implementation.preserve-responsibility-boundaries` to `agentic-coding.implementation.place-shared-cross-boundary-rules-in-owning-component` (issue #70); all 14 `anti-slop` Practice IDs remain unchanged.
- `0.1.0`: initial release (`anti-slop-v0.1.0`).
