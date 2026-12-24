# Product-First Spec

`product-first-spec@0.2.1` (unreleased candidate; latest Registry release `0.2.0`) is a zero-ceremony, tool-free, legacy-ready Knowledge Pack for engineers and AI Agents who define, implement, and verify software changes starting from externally observable user behavior. Instead of imitating heavy spec-CLI frameworks (`proposal.md` / `specs/` / `design.md` / `tasks.md` five-file scaffolds and delta-merge rituals), it anchors changes in one lightweight **Behavior Brief** grounded in observed runtime reality.

Canonical English · [简体中文 companion](./i18n/zh-CN/README.md)

## Why Product-First Spec (vs. Heavy Spec Workflows)

Heavy spec-driven frameworks (such as OpenSpec-style multi-file workflows) break down in two recurring ways—especially inside messy legacy codebases:

- **Ceremony hijacks judgment:** Detailed five-file templates and CLI checklists pull Agents toward writing abstract proposals, speculative edge-case matrices, and internal design prose while concrete user outputs, frozen legacy boundaries, and failure recovery stay vague.
- **Greenfield assumptions collapse in legacy repos:** Assuming every repository maintains clean living `specs/` trees and effortless local staging pushes Agents either to trust stale proposals over real code or to abandon product discipline altogether and fall back to defensive guesswork.

**Product-First Spec replaces file ceremony with concrete judgment moves:**

1. **Clear authority hierarchy:** Current user authorization > observed code/runtime and active contracts > stale `openspec/` folders, old templates, or archived proposals. Never let a more detailed process template quietly become mandatory ceremony.
2. **Trace one real chain & tag four states:** In messy or undocumented repositories, trace one end-to-end call chain from the real entry point and separate **Observed**, **Required**, **Proposed**, and **Deferred**—never pause to backfill living specs for an entire legacy module.
3. **One lightweight Behavior Brief, question-driven:** Put the brief in a PR body, conversation block, or single temporary Markdown file. Lock concrete Before→After verbatim outputs, frozen legacy contracts, realistic failure recovery, and the realest reachable verification path before touching internal design or code—then delete temporary drafts once shipped.

## Scope

The 13 Practices span five stages:

- **`planning/` (3):** Gate behavior-changing work and resist heavy spec ceremony; ground discovery on one real entry-point trace with `Observed`/`Required`/`Proposed`/`Deferred` tags; keep external behavior promises and internal design notes distinct, bidirectionally synced, and start fresh on intent pivot.
- **`product/` (3):** Trace end-to-end user paths with concrete Before→After verbatim outputs; specify realistic user failures, data safety, auxiliary isolation, and one actionable next step; declare defaults, explicit consent, state ownership, frozen legacy behavior, and `Deferred` non-goals with reopening thresholds.
- **`spec/` (4):** Classify and justify every behavior clause (`Now` / `Hold boundary` / `Deferred`) from product expectations instead of vacuum speculation; specify strictly black-box observable behavior without internal implementation leakage; write decidable `SHALL`/`MUST` obligations backed by concrete `WHEN`/`THEN` scenarios without delta-merge DSL ceremony; restrain speculative defenses and test-sandbox workarounds while holding data and privacy floors.
- **`execution/` (1):** Protect agreed behavior during implementation instead of silently narrowing, deferring, or bypassing it when legacy entanglement or coding friction hits.
- **`closure/` (2):** Verify happy and key failure paths along a realest-reachable verification ladder (full built artifact > real entry point + minimal boundary double > explicit unverified gap); keep unshipped plans out of live user docs, sync maintained docs after shipping, and delete temporary briefs on closure.

A single lean starter outline (`assets/behavior-brief-starter.md`) covers both focused brownfield changes and optional 0→1 expansions.

## Ecosystem Fit

- **`product-first-spec`** owns external observable behavior, frozen legacy contracts, execution fidelity, and real-path verification.
- Pair with architectural design guidance when internal module boundaries, data flows, or phased technical evolution are non-obvious, and with **`anti-slop`** when isolating legacy seams or characterizing tangled internal code.

## Use

Install `product-first-spec@0.2.0` from the official Registry:

```sh
lore pack install product-first-spec@0.2.0
```

Upgrade an existing `0.1.1` installation:

```sh
lore pack update product-first-spec
```

Browse all 13 Practices or start directly from the gate entry:

```sh
lore pack list product-first-spec
lore get product-first-spec.planning.decide-spec-and-product-plan-gate
```

## Non-goals

This Pack does not require any spec CLI, `openspec/` directory, `specs/` living-spec tree, delta-merge ritual, or multi-file change scaffold. Repository-private architectural redlines and site paths belong in each repository's own guidance or project-local Pack.

## Release history

- `0.1.0` (`product-first-spec-v0.1.0`): initial official Registry release (14 Practices).
- `0.1.1` (`product-first-spec-v0.1.1`): trimmed Practice bodies and added per-phase retrieval budgets while preserving all 14 IDs.
- `0.2.0` (immutable release ref `product-first-spec-v0.2.0`): breaks cleanly from OpenSpec file/DSL ceremony for stronger legacy-repo compliance—retires `closure.merge-deltas-into-living-specs-and-retire-change-plans` (14 → 13 Practices), renames `planning.explore-current-specs-before-proposing` to `planning.explore-observed-behavior-before-proposing`, embeds an explicit authority hierarchy and anti-ceremony gate, adopts `Observed`/`Required`/`Proposed`/`Deferred` framing, adds a brownfield single-chain trace and realest-reachable verification ladder, replaces the two legacy templates with one lean `assets/behavior-brief-starter.md`, and aligns `lore get` guidance with standalone reads.
- `0.2.1` (unreleased candidate): renames two Practice IDs after cross-model ID-only (`L0`) and retrieval regression gating (issue #70), preserving all 13 Practices and their decision guidance:
  - `product-first-spec.planning.keep-change-layers-distinct-and-synced` → `product-first-spec.planning.sync-behavior-and-design-notes-or-restart-on-pivot`
  - `product-first-spec.product.state-defaults-consent-ownership-and-invariants` → `product-first-spec.product.specify-defaults-consent-state-ownership-and-unchanged-contracts`

See [SOURCES.md](./SOURCES.md) for provenance and distillation boundaries.
