# Product-First Spec

`product-first-spec@0.1.1` is a lightweight, tool-free, repository-neutral Knowledge Pack for engineers and AI Agents who plan, specify, implement, verify, and ship software changes starting from user behavior. It distills the valuable engineering discipline of spec-driven workflows (living capability specs, change-scoped deltas, pre-proposal exploration, contract-faithful implementation, and history isolation) without requiring a heavy spec CLI, metadata files, or mandatory multi-file ceremony.

Canonical English · [简体中文 companion](./i18n/zh-CN/README.md)

## Why Product-First Spec (vs. Heavy Spec-Driven Workflows)

Traditional spec-driven development—and heavy spec-CLI frameworks—typically run into two problems:

- **Speculating in a vacuum while missing UX:** Jumping straight into technical schemas, state machines, and edge-case matrices without concrete product expectations invites engineers and AI Agents to invent speculative modes, retries, and abstractions that serve no real user path—while leaving everyday user decisions (exact outputs, defaults, explicit consent, recovery steps) unresolved until code review or release.
- **Tooling and file-ceremony bloat:** Requiring an external spec CLI, metadata files, rigid five-file scaffolds (`proposal`, `product`, `spec`, `design`, `tasks`), and multi-step archive rituals creates friction that causes active change folders to pile up unclosed.

**Product-First Spec keeps only what improves decisions, using plain Markdown and Git:**

1. **Two core concepts, not five mandatory files:** Keep long-lived **living capability specs** (`specs/<capability>/spec.md` or equivalent) for current externally observable behavior, and write a temporary **product experience plan + spec delta** only when a change alters external behavior. Fold goal/non-goals into the product plan (no separate `proposal.md`), and add design notes or task lists only when genuinely needed.
2. **Product expectations bound spec scope:** Define concrete user journeys, verbatim outputs, realistic failures, defaults, and non-goals first, then derive every behavioral spec requirement directly from them.
3. **Clean closure with zero ceremony:** Protect agreed behavior during implementation, verify happy and failure flows on a real supported environment, merge verified deltas into living specs, sync published user docs, and delete (relying on Git history) or isolate temporary change plans so stale proposals never mislead future exploration.

## Scope

The 14 Practices span five stages:

- **`planning/` (3):** Explore current living specs and code before proposing; gate behavior-changing work and scale artifact weight proportionally; keep active product/contract/design layers distinct, bidirectionally synced, and start fresh when intent changes.
- **`product/` (3):** Walk end-to-end user journeys with verbatim outputs across key situations; specify realistic failures, data safety, auxiliary isolation, and one actionable next step; state defaults, explicit consent, state ownership, migration impact, unchanged contracts, and non-goals.
- **`spec/` (4):** Derive spec scope from product expectations instead of vacuum speculation; specify externally observable behavior without internal implementation leakage; write normative `SHALL`/`MUST` + `WHEN`/`THEN` clauses with complete `MODIFIED` and `REMOVED` handling; keep speculative defenses and test-sandbox workarounds out of specs while holding data/privacy safety floors.
- **`execution/` (1):** Protect agreed behavior during implementation instead of silently narrowing, deferring, or bypassing it when coding hits friction.
- **`closure/` (3):** Verify happy and realistic failure flows on a real supported environment before closure; merge verified deltas cleanly into living capability specs and retire/isolate temporary change plans; keep unshipped proposals out of published user docs and sync user/maintainer docs cleanly after shipping.

Copy-to-workspace starter templates (covering both full and compact product plans, and both living capability specs and change deltas) are bundled under `assets/`.

## Use

Install `product-first-spec@0.1.1` from the official Registry:

```sh
lore pack install product-first-spec@0.1.1
```

Upgrade an existing `0.1.0` installation:

```sh
lore pack update product-first-spec
```

Browse all 14 Practices or start directly from the planning gate:

```sh
lore pack list product-first-spec
lore get product-first-spec.planning.decide-spec-and-product-plan-gate
```

## Non-goals

This Pack does not require any spec CLI, schema validator, or mandatory folder hierarchy. Project-specific architectural constraints (such as forbidden protocols, deployment targets, or documentation site paths) belong in each repository's own documentation or project-local Pack. Templates under `assets/` are starting points to adapt, not mandatory forms.

## Release history

- `0.1.0` is the initial official Registry release (immutable release ref `product-first-spec-v0.1.0`).
- `0.1.1` (immutable release ref `product-first-spec-v0.1.1`) trims Practice bodies by more than half across English and Simplified Chinese (dropping redundant body `When to apply` / `Anti-pattern` / `Why` / narrative `Example` sections while keeping concise frontmatter `anti_patterns`, dense `Decision` bullets, and `Limits`), and adds a 1–3 Practice per-phase retrieval budget + batched `lore get` hint to `decide-spec-and-product-plan-gate`, preserving all 14 Practice IDs.

See [SOURCES.md](./SOURCES.md) for provenance and distillation boundaries.
