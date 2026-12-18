# Sources and provenance

This Pack distills the high-value engineering discipline of OpenSpec (`explore`, `propose`, `apply`, `update`, `sync-specs`, `archive`) together with product-first change planning and documentation governance from the main Lorelum repository into a lightweight, tool-free Knowledge Pack. Heavy spec-CLI plumbing (`.openspec.yaml`, `--store` routing, JSON status/instruction polling, mandatory five-file scaffolds, and multi-step archive rituals) and repository-private rules (such as Lorelum's local-CLI / no-local-MCP policy and specific documentation site directories) are deliberately stripped away so any repository can run the full loop with plain Markdown and Git.

## Evidence labels

- **OpenSpec distillation** means a Practice extracts a pure engineering or workflow decision from OpenSpec's core skills (`explore`, `propose`, `apply-change`, `update-change`, `sync-specs`, `archive-change`) while stripping CLI plumbing and mandatory ceremony.
- **Rule-explicit** means a governing rule in the main Lorelum repository explicitly states the requirement (`AGENTS.md` change-scale gate, product-first planning, UX/failure handling, and `documentation-governance` contract).
- **Exemplar-derived** means a Practice generalizes patterns demonstrated by mature product plans (full user-facing plans like `define-cli-version-update-policy` and compact 25-line refactor plans like `reclaim-idle-model-memory`).
- **Author generalization** means repository-specific filenames, CLI-only phrasing, or archive mechanics were abstracted into tool-free, multi-domain decisions (CLIs, HTTP APIs, web apps, services, SDKs, single-file RFCs).

## Practice map

| Practice ID | Provenance | Relationship to source |
| ----------- | ---------- | ---------------------- |
| `product-first-spec.planning.explore-current-specs-before-proposing` | OpenSpec distillation (`openspec-explore`) | Keeps read-first codebase/living-spec grounding, dependency-ordered questioning, and the thinking-vs-writing boundary; drops OpenSpec CLI context/store commands. |
| `product-first-spec.planning.decide-spec-and-product-plan-gate` | Rule-explicit + Exemplar-derived + Author generalization | Keeps the small/large gate, anti-splitting and anti-speculative-inflation rules, and compact refactor notes; replaces OpenSpec's mandatory 5-file scaffold with a lightweight 2-core model. |
| `product-first-spec.planning.keep-change-layers-distinct-and-synced` | OpenSpec distillation (`openspec-update-change`) + Rule-explicit | Keeps distinct product/contract/design layers, bidirectional reconciliation on mid-work changes, and update-vs-start-fresh intent check; supports single-file or multi-file layouts. |
| `product-first-spec.product.trace-end-to-end-user-journeys-with-concrete-examples` | Exemplar-derived + Author generalization | Captures happy-path walkthroughs, verbatim human/Agent/JSON examples, and materially distinct user situations across CLIs, APIs, and UIs. |
| `product-first-spec.product.define-realistic-failures-and-recovery` | Rule-explicit + Exemplar-derived | Captures realistic failure selection, visible outcome + authoritative data safety + one actionable next step, no silent risky guesses, and auxiliary failure isolation. |
| `product-first-spec.product.state-defaults-consent-ownership-and-invariants` | Exemplar-derived + Author generalization | Distills plain-language defaults, precedence, explicit consent without extra prompts, state ownership, migration impact, unchanged contracts, and non-goals. |
| `product-first-spec.spec.derive-requirements-from-product-expectations` | Rule-explicit + Author generalization | Codifies the core Product-First Spec thesis: derive spec clauses from concrete product expectations so scope stays bounded to real functionality rather than vacuum speculation. |
| `product-first-spec.spec.write-observable-behavior-without-implementation-leakage` | Rule-explicit | Captures the external-substitution test, substantive capability Purpose, and expressing project invariants as externally observable boundaries. |
| `product-first-spec.spec.make-requirements-normative-and-scenario-testable` | Rule-explicit + OpenSpec distillation | Captures `SHALL`/`MUST` normativity, concrete `WHEN`/`THEN` scenarios, baseline vs `ADDED`/`MODIFIED`/`REMOVED` separation (complete `MODIFIED` restatement, `REMOVED` migration impact), and excluding unapproved plans. |
| `product-first-spec.spec.restrain-speculative-defenses-and-sandbox-workarounds` | Rule-explicit | Captures normal supported-environment assumptions and rejecting speculative retries, pollers, state machines, and sandbox fallbacks while holding data/privacy safety floors as boundaries. |
| `product-first-spec.execution.protect-agreed-behavior-during-implementation` | OpenSpec distillation (`openspec-apply-change`) | Keeps the core implementation guardrail: read current on-disk plan/spec, pause and surface scope gaps, never silently narrow/defer agreed behavior, and mark done only when verified. |
| `product-first-spec.closure.verify-on-the-real-supported-user-path` | Rule-explicit + Exemplar-derived | Requires real-path execution of happy and key failure flows on a real built artifact/environment before closing and merging deltas into living specs. |
| `product-first-spec.closure.merge-deltas-into-living-specs-and-retire-change-plans` | OpenSpec distillation (`sync-specs`, `archive-change`) + Rule-explicit (`documentation-governance`) | Keeps intelligent merging into clean living specs (no delta headers, clean retirement of empty specs) and history isolation; replaces heavy archive CLI rituals with deleting temp change plans in Git or excluding archive dirs. |
| `product-first-spec.closure.keep-proposal-docs-separate-and-sync-user-docs-after-shipping` | Rule-explicit | Keeps unshipped proposals out of published user docs, syncs all maintained user-doc locales after landing, and links living specs, user docs, and maintainer docs without duplicating contracts. |

## Distillation boundary

Each Practice retains one recurring engineering decision and drops both OpenSpec CLI machinery and Lorelum-private constraints. Repositories with private architectural redlines or custom doc pipelines should declare those in their own repository rules or a project-local Pack. Provenance records where these Practices came from; it does not by itself prove retrieval accuracy or downstream behavioral improvement.
