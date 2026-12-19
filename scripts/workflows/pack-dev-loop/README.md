# `pack-dev-loop` Workflow

Low-intervention Knowledge Pack development loop executed with Antigravity's `run_workflow` tool.
Takes a human-approved **brief** and automates the repetitive middle stages while keeping human
direction at the start and human merge/release approval at the end:

1. **Setup:** Creates an isolated Git worktree off `base_ref` (default `origin/main`) without touching your active working tree.
2. **Author + Deterministic Gate (`scripts/pack-check`):** Persistent Author agent implements the brief and auto-fixes any blocking `pack-check` failures (YAML, `lore validate`, links, README stage counts, UTF-8 metrics, hygiene, isolated install/readback, and `eval-queries`). Enforces an Anti-Goodhart guard preventing unauthorized edits under `fixtures/` unless `allow_fixture_edits: true`.
3. **Behavioral Smoke Probes (optional):** Fans out bounded blind-vs-injected probes in parallel using fresh zero-history agents on `fixtures/<pack>/practice-catalog.yaml`.
4. **Independent Adversarial Critic <-> Author Loop (max 2 rounds):** Spawns a zero-history Critic over the actual diff and machine metrics. Author verifies every finding, fixes genuine defects, and explicitly rebuts speculative over-defense or body bloat.
5. **Package & Report:** Renders `pr-body.md` directly from machine JSON outputs, records exact token usage via `scripts/eval-transcripts`, and either leaves a verified local branch (`open_pr: false`, default) or pushes and opens an `OPEN` PR (`open_pr: true`, **never auto-merges**).

## Example invocation (`run_workflow`)

```json
{
  "pack": "product-first-spec",
  "branch": "feat/product-first-spec-0.1.2",
  "brief": "Tighten closure verification guidance for multi-platform CI splits; bump pack.yaml to 0.1.2; keep all 14 Practice IDs stable; do not edit registry.yaml.",
  "eval_mode": "keyword",
  "run_probes": true,
  "probe_limit": 3,
  "max_critic_rounds": 2,
  "open_pr": false
}
```
