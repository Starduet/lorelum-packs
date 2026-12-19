# `pack-rsi-propose` Workflow

An on-demand, strictly read-only Antigravity `run_workflow` script that harvests real improvement signals across the repository and recent sessions, then drafts ranked human-reviewable candidate Briefs for [`pack-dev-loop`](../pack-dev-loop/README.md).

## What it does (zero repo mutations)

1. **Harvest Signals** — runs `scripts/harvest-signals` across selected sources (`packs`, `github`, `transcripts`), reusing `scripts/pack-check` static checks and `scripts/eval-transcripts` churn detection with automatic redaction of local paths and secret tokens.
2. **Propose RSI Actions** — invokes a single zero-history read-only Proposer agent that routes every evidence-backed finding into one of three buckets:
   - **Deterministic Gate Rules** (mechanical checks that belong in `scripts/pack-check` / CI rather than prose);
   - **Ranked Pack Brief Drafts** (Top-N copy-pasteable `pack-dev-loop` `Args` JSON blocks with `"open_pr": false`);
   - **Meta `pack-creator` Upgrades** (cross-Pack authoring/evaluation lessons).
3. **Render Digest** — writes `signals.json`, `signals.md`, `proposals.json`, `proposals.md`, and `tokens.md` under `tmp/pack-rsi-propose/<timestamp>/`.

It **never** edits files, creates commits, pushes branches, opens PRs, or registers background crons.

## Invocation

```json
{
  "sources": "packs,github,transcripts",
  "repo": "lorelum/lorelum-packs",
  "since_days": 14,
  "transcript_limit": 12,
  "top_n": 3,
  "model": "inherit"
}
```

Pass `ScriptPath` pointing to `scripts/workflows/pack-rsi-propose/run.py` in `run_workflow`. After reviewing `tmp/pack-rsi-propose/<timestamp>/proposals.md`, approve or edit any chosen Brief and feed it into `scripts/workflows/pack-dev-loop/run.py`.
