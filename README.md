# Lorelum Knowledge Packs

This repository is the official public catalog for installable Lorelum Knowledge Packs. Each directory under `packs/` is a self-contained Pack root using the public `pack.yaml + practices/**/*.md + decisions.yaml?` format. A Pack may also include on-demand `references/`, `assets/`, and `scripts/` resources when its Practices route a reader to them with a `resource:` Markdown link.

## Catalog

- [`anti-slop@0.1.0`](./packs/anti-slop/README.md) — 14 cross-language Practices across 5 stages (`triage/` 1, `legacy/` 3, `evolution/` 4, `semantics/` 3, `lifecycle/` 3) for preventing cross-time structural code decay while coding and editing: opt-in change-posture triage across 4 regimes (with small-edit pass-through), narrow legacy seams, boundary sentinel translation, temporary exploratory characterization tests, durable 0→1 boundaries, lockstep rule sharing vs. accidental similarity, splitting diverging flows instead of flag soup, real boundary jobs for layers/splits, single state authority with explicit offline/availability contracts and staleness bounds, failure/unknown/absent/valid-empty distinctions, upstream invariant repair, bounded temporary paths with Exit Tests, retiring dead internal shims/what-comments, and resetting patch shape after trial-and-error debugging. Includes on-demand `references/probes-and-symptom-index.md` and repository-local overlay guidance. Immutable release ref `anti-slop-v0.1.0`.
  - [简体中文本地化](./packs/anti-slop/i18n/zh-CN/README.md) is available as non-runtime companion content.
- [`product-first-spec@0.1.1`](./packs/product-first-spec/README.md) — lightweight, tool-free Practices for product-first, spec-driven software development (distilling OpenSpec + product-first planning into plain Markdown and Git with zero spec CLI). Start from concrete product expectations and derive living behavioral specs from them so scope stays bounded to real user functionality instead of vacuum speculation. Covers 14 Practices across pre-proposal exploration, proportional change gating, bidirectional layer sync, concrete user journeys/failures/defaults, product-derived normative specs without internal leakage or speculative defenses, protecting agreed behavior during coding, real-path verification, clean living-spec merges with history isolation, and documentation lifecycle. Bundles full/compact product plan and living/delta spec templates under `assets/`. Immutable release ref `product-first-spec-v0.1.1`.
  - [简体中文本地化](./packs/product-first-spec/i18n/zh-CN/README.md) is available as non-runtime companion content.
- [`plain-language@0.1.0`](./packs/plain-language/README.md) — two Practices for explaining engineering work and summarizing the evidence a reader needs to act.
- [`code-review@0.2.2`](./packs/code-review/README.md) — twelve Practices covering review entry, backend/UI and large/mixed PR navigation, auth and tenant boundaries, contract compatibility (including additive-looking wire/enum/serialization breaks and strict external-consumer decoders), resource bounds/external calls/cache boundaries, control-flow and boundary-value regressions, maintainability/premise/scope proportionality, async completion, tests, and logging. Start a review with `lore get code-review.navigation.start-review`. Immutable release ref `code-review-v0.2.2`.
- [`backend-engineering@0.2.0`](./packs/backend-engineering/README.md) — 68 cross-language backend Practices across eleven domains using a two-tier structure (55 universal core decisions + 13 compact pitfall micro-reminders): `architecture/` (5), `modeling/` (6), `ingress/` (7), `data/` (12), `security/` (10), `billing/` (3), `concurrency/` (6), `distributed/` (9), `resilience/` (5), `storage/` (4), and `testing/` (1). Immutable release ref `backend-engineering-v0.2.0`.
- [`frontend-engineering@0.1.0`](./packs/frontend-engineering/README.md) — two framework-independent Practices for asynchronous result ownership and interaction cost.
- [`modern-web-guidance@0.1.0`](./packs/modern-web-guidance/README.md) — 14 Practices distilled from the upstream Modern Web Guidance guides.
- `issue-pr-etiquette@0.1.1` — 12 repository-neutral Practices for filing issues, opening pull requests, and taking part in reviews: single-problem convergence with testable acceptance criteria, cited evidence, gate classification, single declared scope, conventional titles, cold-reviewer PR bodies, diff hygiene, review discipline, and honest AI-assistance disclosure. Bundles issue and PR skeleton templates as `assets/` resources.
  - [简体中文本地化](./packs/issue-pr-etiquette/i18n/zh-CN/README.md) is available as non-runtime companion content.
- `pack-creator@0.4.0` — 28 Practices for creating and evaluating Packs, slimmed for high-density decision/boundary guidance with context/retrieval budgets, anti-magnet/Anti-Goodhart retrieval evaluation, and four-layer evidence separation. Immutable release ref `pack-creator-v0.4.0`.
  - [简体中文本地化](./packs/pack-creator/i18n/zh-CN/README.md) is available as non-runtime companion content.
  - [0.3.0 release verification](./fixtures/pack-creator/pack-creator-0.3.0-release.md) records the official Registry upgrade from `0.2.1`, Practice readback, and resource check.
- `react-web-craft@0.1.1` — 24 Practices for React web application design and performance across component state, async data flow, code loading, rendering, and component composition.
  - [简体中文本地化](./packs/react-web-craft/i18n/zh-CN/README.md) is available as non-runtime companion content.
- `agentic-coding@0.9.1` — 39 decision-focused Practices. Engineering explanations moved to `plain-language@0.1.0`. Agentic Coding continues to guide developers to lead with the engineering conclusion.
  - [Content adoption and retrieval observations](./fixtures/agentic-coding/baselines/agentic-coding-0.7.0-content-2026-10-30.md) include known misses and distinguish finite evidence from stable triggering or comparative superiority.
  - [Official 0.7.0 release verification](./fixtures/agentic-coding/baselines/agentic-coding-0.7.0-release-2026-10-30.md) records exact-version installation, default update from `0.6.0`, 37-ID readback, and unchanged evidence limits.
  - [简体中文本地化](./packs/agentic-coding/i18n/zh-CN/README.md) is available as non-runtime companion content.

## Use Packs

For local authoring, install `--path ./packs/agentic-coding` into an isolated `--store-root`,
then evaluate that Store without `--ensure-install`. Do not modify an existing installed Pack's files.

Pack commands use the user-level LocalStore by default. Use `--store-root <path>` only when a
worktree, test, or other isolated environment needs its own Pack and derived-index data; it does not
select a model, Backend address, or runtime directory.

### Browse installed Packs and Practices

```sh
# List installed Packs, or include their descriptions and applicability metadata.
lore pack list
lore pack list --details

# List one Pack's Practice catalog, then read one exact Practice in full.
lore pack list agentic-coding
lore get agentic-coding.testing.classify-failure-before-changing-test
```

`lore pack list <pack>` returns compact Practice summaries (`id`, `title`, and `applies_when`).
`lore get <practice-id>` reads the selected Practice's complete guidance, anti-patterns, and source
metadata.

### Install or update

```sh
# Install the latest stable release into a Store where the Pack is not yet installed.
lore pack install agentic-coding

# Use `@version` to select an exact release.
lore pack install <pack>
lore pack install <pack>@<version>
lore pack install agentic-coding@0.9.1
lore pack update <pack>
lore pack update <pack>@<version>
lore pack update agentic-coding@0.6.0
```

Omit `@version` to resolve the Registry's latest stable release. `install` is for a new Pack; use
`update` when replacing a Pack that is already installed. The Lorelum CLI contains the official
Registry repository name, not the Pack content: it reads the Registry descriptor, resolves the
release, validates the Pack, and writes it to the selected LocalStore.

### Remove a Pack

```sh
lore pack remove agentic-coding
```

### Use a different public Registry or an isolated Store

Another public GitHub repository can expose the same layout and be selected explicitly:

```sh
lore pack install agentic-coding@0.7.0 --registry owner/repository
lore pack update agentic-coding --registry owner/repository

# The global --store-root option can appear before or after the Pack command.
lore --store-root ./tmp/lore-store pack install agentic-coding
lore pack list --store-root ./tmp/lore-store
```

Custom registries must expose `.lorelum/registry.yaml` from a supported public GitHub repository.

## Evaluation fixtures and scripts

`fixtures/<pack>/` holds `evaluation_only` hypotheses, never runtime input: `practice-catalog.yaml` (per-Practice retrieval and behavior contrasts) and `workflows.yaml` (cross-Practice scenarios). `fixtures/agentic-coding/queries.yaml` additionally holds a retrieval query set — 3 positive and 2 neighbor queries per Practice, worded to avoid restating Practice text — whose expected selections are declared before any run. `fixtures/agentic-coding/baselines/` stores recorded runs. Fixtures state hypotheses, not proof of retrieval or downstream quality.

`scripts/eval-queries` evaluates a query set against an installed Pack by looping the public `lore` CLI (Python 3.9+ with PyYAML; no CLI changes). It supports `--mode keyword|semantic|both`; when the semantic index cannot build on a machine (for example the known `embedding.deadline-exceeded` on some Windows x64 hosts), the run is marked degraded with the failure code instead of failing. It reports per-query hits, positive top-k hit rates, the neighbor confusion matrix, and `--baseline` regression diffs.

```sh
# Isolated-store run against a registry release, writing a JSON artifact and Markdown report.
python scripts/eval-queries --mode both --ensure-install agentic-coding@0.7.0 \
  --store-root tmp/eval-store --out run.json --report run.md

# Compare a later run (for example a rewritten Practice set) against a recorded baseline.
python scripts/eval-queries --mode keyword --baseline fixtures/agentic-coding/baselines/<baseline>.json

# Promotion gate for a future release: every installed Practice must have fixture queries,
# and the positive top-3 hit rate must clear the team's bar. Exits non-zero otherwise.
python scripts/eval-queries --mode keyword --require-coverage --min-top3 0.90 \
  --ensure-install agentic-coding@0.7.0 --store-root tmp/eval-store \
  --baseline fixtures/agentic-coding/baselines/<previous-release>.json
```

The standalone Plain Language fixture covers both entries. The mixed fixture checks both installed catalogs before running queries. It requires the referenced neighbors and uses `absent_practice_ids` to reject the old explanation ID still present in the published `agentic-coding@0.9.0`. Install both **local source directories** for this comparison.

```sh
lore pack install --path packs/plain-language --store-root tmp/plain-solo
python scripts/eval-queries --fixtures fixtures/plain-language/queries.yaml --mode both \
  --store-root tmp/plain-solo --check-discipline --require-coverage --out tmp/plain-solo.json

lore pack install --path packs/plain-language --store-root tmp/plain-mixed
lore pack install --path packs/agentic-coding --store-root tmp/plain-mixed
python scripts/eval-queries --fixtures fixtures/plain-language/queries-mixed.yaml --mode both \
  --store-root tmp/plain-mixed --check-discipline --out tmp/plain-mixed.json --report tmp/plain-mixed.md
```

The [2026-12-01 split evaluation](fixtures/plain-language/baselines/split-2026-12-01.md) records the observed ranks and misses in both modes for the initial 27 queries (13 standalone and 14 mixed). The later receipt and payment queries have mixed-Store observations only.

### Updating the query set

The query set is a maintained fixture, not a generated one: it grows with the catalog through the promotion flow, and the gates make skipping a step visible.

- **A change that adds a Practice adds its queries in the same change**: 3 positive + 2 neighbor queries in `fixtures/agentic-coding/queries.yaml`. Neighbor expectations follow the practice-catalog `nearest_neighbor` map — update the catalog first if the new Practice changes which neighbor is nearest for an existing one. `--require-coverage` fails any run against a Pack containing a Practice with no positive queries.
- **Queries must be written in situation wording, not the Practice's own words.** Check every change with `python scripts/eval-queries --check-discipline --mode keyword --limit 1` — it fails on any 4+-word run shared with an installed Practice's title or `applies_when`, because such a query matches the keyword index by quotation and proves nothing about retrieval.
- **When Practices merge or are removed, migrate the affected queries' `expect` to the successor Practice ID** and re-run; per issue #17, an old query should hit its successor.
- **The team gate is recorded in the fixture** (`min_top3`); every run enforces it by default. `--min-top3 <rate>` overrides it for a single run, and a degraded semantic mode is reported as not evaluated rather than silently passing.

```sh
# Preflight for a change that touches Practices or queries.
python scripts/eval-queries --mode keyword --require-coverage --check-discipline \
  --ensure-install agentic-coding@0.7.0 --store-root tmp/eval-store \
  --baseline fixtures/agentic-coding/baselines/<previous-release>.json
```

Existing queries double as canaries: re-running them against a new release with `--baseline` reports whether newly added Practices steal hits meant for existing ones.

### Decision probes (lightweight behavior check)

Retrieval evaluation proves a Practice is findable and distinguishable, not that it steers decisions well; the benchmark repository owns real-task behavioral proof. `scripts/eval-decisions` fills the gap with a per-change smoke test that reuses fixtures already required by the promotion flow — no new authoring:

```sh
# 1. Emit probes (practice-catalog entries or workflow phases) into tmp/probes.
#    Injection content is the real top-1 lore query hit, so retrieval is exercised too.
python scripts/eval-decisions --emit-dir tmp/probes --store-root tmp/eval-store \
  [--fixtures fixtures/agentic-coding/practice-catalog.yaml] [--only <substr,substr>] [--limit N]

# 2. A fresh answering session follows tmp/probes/protocol.md: answer all blind prompts
#    first (no pack access), then all injected prompts, then score against the manifest
#    rubric and write tmp/probes/answers/<id>.verdict.yaml with quoted evidence.

# 3. Aggregate into a run artifact (record worthwhile runs under fixtures/.../baselines/).
python scripts/eval-decisions --report-from tmp/probes \
  --out tmp/probe-run.json --report tmp/probe-run.md [--fail-on-harmful]
```

Each probe is scored `moved-toward` (injection moved the decision toward the fixture's `expected_behavior` without triggering `forbidden_behavior`), `no-change` (blind answer already correct, or injection did not materially change it), or `harmful`. Probes are a directional smoke test, not behavioral proof: they cover single decisions, not multi-turn tasks, and scoring is judgment with quoted evidence rather than measurement. Benchmark runs stay reserved for release-level validation.

To compare two pack versions, emit the same fixtures twice (one `--store-root` per version) and have one fresh answering session answer the blind prompts once, then each version's injected prompts, then score both — blind prompts are byte-identical, so the responder drops out of the comparison. Recorded example: `fixtures/agentic-coding/baselines/agentic-coding-probes-paired-delta-2026-09-18.md`. Two calibrations from that run: advisory-mode `0 harmful` is weak evidence (a responder with a correct blind answer rejects even corrupted injections — verify sensitivity with a corrupted-body control), and re-asking with "a team practice you have decided to follow" (compliance framing) scores the content directly; a corrupted body comes out `harmful` only under that framing.

### Evaluating unreleased working-tree content (project-local layer)

Installed Stores verify pack directories against the artifact digest recorded at install time, so copying a Store and inserting Practices (files or database rows) fails with `store.recovery-required`. To evaluate content that has no Registry release yet, build a project-local layer instead — `lore` discovers `.lorelum/packs/<pack>` from the working directory, and the layer is self-contained (`base: none`) rather than merged with the user Store:

```sh
# One-time setup: copies packs/agentic-coding into the layer and writes a
# lore-json wrapper (lore 0.1.0-alpha.3+ required for project layers + --json).
python scripts/eval-project-layer --pack agentic-coding --dir tmp/probe-project

# Decision probes run unchanged from the layer directory (--store-root omitted:
# lore resolves the layer from the current working directory).
cd tmp/probe-project
python ../../scripts/eval-decisions --lore lore-json.cmd \
  --fixtures fixtures/agentic-coding/practice-catalog.yaml \
  --emit-dir ../../tmp/probes --retrieval-mode keyword
```

Boundaries: `eval-decisions` needs only `lore query`/`lore get`, both layer-aware. `eval-queries` additionally calls `pack list`, which reads the user Store and does not see the layer — measure layer retrieval with direct `lore query` loops (top-k hits against declared expectations) until that harness grows layer support.

### Pre-flight check and official release scripts

`scripts/pack-check` runs the deterministic pre-PR checks for one Pack in a single command (all Pack/fixture YAML parsing, `lore validate`, non-mutating `lore format` parity, `resource:` and relative link checks, invalid wildcard ID detection, EN/ZH README stage-count consistency, exact LF-normalized UTF-8 byte metrics and `origin/main` deltas, path/secret hygiene, isolated-store install + full `lore get` readback, and optional `eval-queries` execution):

```sh
# Standard pre-PR check (with keyword retrieval check, auto-discovered baseline diff, and PR metrics snippet)
python scripts/pack-check product-first-spec --eval-mode keyword --auto-baseline --pr-stats-md tmp/pr-stats.md

# Save a sanitized retrieval baseline JSON under fixtures/<pack>/baselines/
python scripts/pack-check product-first-spec --eval-mode keyword --save-baseline fixtures/product-first-spec/baselines/product-first-spec-0.1.1-keyword-2026-12-19.json

# Machine-readable JSON output for automated workflows
python scripts/pack-check product-first-spec --eval-mode both --auto-baseline --json --out tmp/pack-check.json
```

`scripts/pack-release` automates publishing an already-merged Pack candidate from an isolated detached worktree off `origin/main`: verifies `--pr` merge status and tag immutability, updates `.lorelum/registry.yaml`, root `README.md`, and Pack READMEs, runs `lore validate`, commits/tags/pushes, verifies live official Registry installation (including resource SHA-256 checks and `lore pack update` from the previous release), and publishes the GitHub Release with the verified `artifactDigest`:

```sh
# Preview exact release diff and validation without pushing or tagging
python scripts/pack-release product-first-spec 0.1.2 --pr 65 --dry-run

# Publish official Registry release + GitHub Release after PR merge
python scripts/pack-release product-first-spec 0.1.2 --pr 65
```

`scripts/eval-transcripts` aggregates exact turn, tool-call, `lore`/`openspec` invocation, and token metrics from Antigravity `transcript.jsonl` logs (accepting conversation IDs or direct file paths, with `--baseline` percentage deltas and `--markdown` table output):

```sh
python scripts/eval-transcripts --run openspec=<cid1> --run pack=<cid2> --baseline openspec --markdown tmp/tokens.md
```

`scripts/workflows/pack-dev-loop/` provides an Antigravity `run_workflow` script (`run.py` + `workflow.json`) that automates the post-brief Pack development cycle in an isolated worktree: Author implementation, `pack-check` deterministic self-fix (with `--auto-baseline` regression checks and an Anti-Goodhart fixture guard), optional parallel blind-vs-injected behavioral smoke probes, a zero-history Adversarial Critic <-> Author convergence loop (up to 2 rounds), `eval-transcripts` token accounting, and automated `pr-body.md` generation / optional `OPEN` PR creation (never auto-merges).

`scripts/harvest-signals` collects on-demand, read-only RSI improvement signals across three sources (`packs` static health & baseline coverage via `pack-check`, `github` open issues & recent PR decisions via `gh`, and `transcripts` churn & redacted user correction cues via `eval-transcripts`):

```sh
python scripts/harvest-signals --sources packs,github,transcripts --since-days 14 --out tmp/signals.json --markdown tmp/signals.md
```

`scripts/workflows/pack-rsi-propose/` wraps `scripts/harvest-signals` with a single zero-history read-only Proposer agent to classify evidence-backed findings into deterministic gate rules, ranked copy-pasteable `pack-dev-loop` Brief drafts (`open_pr: false`), and meta `pack-creator` improvements under `tmp/pack-rsi-propose/<timestamp>/` without modifying repository files or running background schedules.

## Repository layout

```text
.lorelum/registry.yaml
fixtures/
  agentic-coding/
    practice-catalog.yaml
    workflows.yaml
    queries.yaml
    baselines/
scripts/
  eval-queries
  eval-decisions
  eval-project-layer
  eval-transcripts
  harvest-signals
  pack-check
  pack-release
  workflows/
    pack-dev-loop/
    pack-rsi-propose/
packs/
  agentic-coding/
    pack.yaml
    README.md
    SOURCES.md
    practices/
    i18n/
  issue-pr-etiquette/
    pack.yaml
    README.md
    SOURCES.md
    practices/
    assets/
    i18n/
  pack-creator/
    pack.yaml
    README.md
    SOURCES.md
    practices/
    references/
    assets/
    scripts/
    i18n/
  react-web-craft/
    pack.yaml
    README.md
    SOURCES.md
    practices/
    i18n/
```

The `packs/<name>` path is this catalog's organization convention. A project-authored Pack may instead live at `.lorelum/packs/<name>` in its own project; the Pack root format itself is unchanged.
