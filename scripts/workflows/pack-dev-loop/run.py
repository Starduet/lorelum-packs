"""Antigravity `run_workflow` script for the low-intervention Knowledge Pack development loop.

Orchestrates:
  1. Setup: isolated Git worktree off `base_ref` using `-b` (fails fast if branch exists;
     never touches the user's active working copy).
  2. Author + Deterministic Gate: persistent Author agent implements the frozen `brief`,
     validated by `scripts/pack-check` (auto self-fix up to `max_check_fix_rounds`), with
     an Anti-Goodhart guard preventing unauthorized edits under `fixtures/` and scope guard
     preventing unapproved edits outside allowed paths.
  3. Behavioral Probe Smoke (optional): parallel fresh zero-history blind vs. compliance-framed
     injected probes on up to `probe_limit` entries from `fixtures/<pack>/practice-catalog.yaml`
     (reading `positive_trigger`, strictly prohibiting tool/lore calls in responders, and
     separating `skipped` from `no-change`).
  4. Independent Adversarial Critic <-> Author Convergence (up to `max_critic_rounds` fix cycles,
     always followed by a verification Critic review so the final fix can converge to `approve`):
     re-runs both `pack-check` and Anti-Goodhart/scope checks after every Author revision.
  5. Package & Report: generates a verified PR body from machine JSON outputs (sanitizing local
     paths), accounts for loop token usage via `scripts/eval-transcripts`, commits (or handles
     existing branch commits), and optionally pushes + opens an OPEN PR (NEVER merges).

Run via `run_workflow(ScriptPath="/abs/path/to/scripts/workflows/pack-dev-loop/run.py", Args={...})`.
"""

from __future__ import annotations

import datetime as _dt
import json
import shutil
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None  # type: ignore[assignment]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _run(cmd: list[str], cwd: Path | None = None, timeout: float = 300.0) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )


def _must(cmd: list[str], cwd: Path | None = None, timeout: float = 300.0) -> str:
    proc = _run(cmd, cwd=cwd, timeout=timeout)
    if proc.returncode != 0:
        raise RuntimeError(f"command failed ({proc.returncode}): {' '.join(cmd)}\n{(proc.stderr or proc.stdout).strip()[:800]}")
    return proc.stdout


def _load_yaml(py_bin: str, path: Path) -> dict:
    if yaml is not None:
        return yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    proc = _run(
        [
            py_bin,
            "-c",
            "import json, pathlib, sys, yaml; print(json.dumps(yaml.safe_load(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')) or {}))",
            str(path),
        ],
        timeout=30.0,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"failed to parse YAML {path}: {proc.stderr.strip()}")
    return json.loads(proc.stdout)


def _find_yaml_python() -> str:
    """Pick a Python interpreter that has PyYAML installed (workflow runner's sys.executable may be minimal)."""
    seen: set[str] = set()
    candidates = [shutil.which("python"), shutil.which("python3"), sys.executable]
    for cand in candidates:
        if not cand:
            continue
        resolved = str(Path(cand).resolve())
        if resolved in seen:
            continue
        seen.add(resolved)
        probe = _run([cand, "-c", "import yaml"], timeout=15.0)
        if probe.returncode == 0:
            return cand
    return sys.executable


def _resolve_script(wt: Path, repo_root: Path, scripts_dir: Path | None, script_name: str) -> Path:
    """Prefer the worktree's own script first so repo_root resolution inside scripts/pack-check points at `wt`."""
    candidates = [wt / "scripts" / script_name]
    if scripts_dir is not None:
        candidates.append(scripts_dir / script_name)
    candidates.extend([repo_root / "scripts" / script_name, Path.cwd() / "scripts" / script_name])
    for cand in candidates:
        if cand.is_file():
            return cand
    return candidates[0]


def _run_pack_check(
    py_bin: str,
    wt: Path,
    repo_root: Path,
    scripts_dir: Path | None,
    pack: str,
    base_ref: str,
    eval_mode: str,
    require_format: bool,
    out_dir: Path,
    tag: str,
) -> dict:
    script_path = _resolve_script(wt, repo_root, scripts_dir, "pack-check")
    if not script_path.is_relative_to(wt):
        log(f"WARN: pack-check resolved outside worktree ({script_path}); git delta/diff checks require wt/scripts/pack-check")
    json_path = out_dir / f"pack-check-{tag}.json"
    md_path = out_dir / f"pr-stats-{tag}.md"
    cmd = [
        py_bin,
        str(script_path),
        pack,
        "--pack-root",
        str(wt / "packs" / pack),
        "--base-ref",
        base_ref,
        "--eval-mode",
        eval_mode,
        "--out",
        str(json_path),
        "--pr-stats-md",
        str(md_path),
    ]
    if (wt / "fixtures" / pack).is_dir():
        cmd += ["--fixtures-dir", str(wt / "fixtures" / pack)]
    if eval_mode != "none" and "--auto-baseline" in script_path.read_text(encoding="utf-8", errors="ignore"):
        cmd.append("--auto-baseline")
    if require_format:
        cmd.append("--require-format")
    proc = _run(cmd, cwd=wt, timeout=780.0)
    if proc.returncode == 2 and not json_path.is_file():
        raise RuntimeError(f"pack-check environment/usage error (exit 2): {(proc.stderr or proc.stdout).strip()[:500]}")
    if json_path.is_file():
        report = json.loads(json_path.read_text(encoding="utf-8"))
    else:
        report = {
            "passed": False,
            "error_count": 1,
            "warning_count": 0,
            "errors": [(proc.stderr or proc.stdout).strip()[:800]],
            "warnings": [],
        }
    report["_pr_stats_md"] = md_path.read_text(encoding="utf-8") if md_path.is_file() else ""
    report["_exit_code"] = proc.returncode
    return report


def _changed_files(wt: Path, base_ref: str) -> list[str]:
    out = _run(["git", "-C", str(wt), "status", "--porcelain"]).stdout
    dirty = [line[3:].strip().split(" -> ")[-1].strip('"') for line in out.splitlines() if line.strip()]
    committed = _run(["git", "-C", str(wt), "diff", "--name-only", f"{base_ref}..HEAD"]).stdout.splitlines()
    return sorted(set(dirty + [c.strip() for c in committed if c.strip()]))


def _check_scope_and_fixtures(
    wt: Path,
    base_ref: str,
    pack: str,
    allow_fixture_edits: bool,
    allowed_extra_paths: list[str],
) -> tuple[list[str], list[str]]:
    """Return (fixture_violations, out_of_scope_files) across both dirty and committed changes vs. base_ref."""
    changed = _changed_files(wt, base_ref)
    fixture_violations = [f for f in changed if not allow_fixture_edits and f.startswith("fixtures/")]
    allowed_prefixes = [f"packs/{pack}/"]
    if allow_fixture_edits:
        allowed_prefixes.append(f"fixtures/{pack}/")
    extra_exact = {p.strip().replace("\\", "/") for p in allowed_extra_paths if p.strip()}
    out_of_scope: list[str] = []
    for f in changed:
        norm = f.replace("\\", "/")
        if norm in extra_exact or any(norm.startswith(pref) for pref in allowed_prefixes):
            continue
        if norm not in fixture_violations:
            out_of_scope.append(norm)
    return fixture_violations, out_of_scope


def _full_diff(wt: Path, base_ref: str, max_chars: int = 45000) -> str:
    diff_stat = _run(["git", "-C", str(wt), "diff", "--stat", base_ref]).stdout
    diff_body = _run(["git", "-C", str(wt), "diff", base_ref]).stdout
    untracked = [u.strip() for u in _run(["git", "-C", str(wt), "ls-files", "--others", "--exclude-standard"]).stdout.splitlines() if u.strip()]
    combined = f"=== git diff --stat {base_ref} ===\n{diff_stat}\n"
    if untracked:
        combined += "=== untracked files ===\n" + "\n".join(untracked) + "\n\n"
        for u in untracked:
            upath = wt / u
            if upath.is_file() and (u.startswith("packs/") or u.startswith("fixtures/")):
                snippet = upath.read_text(encoding="utf-8", errors="replace")[:4000]
                combined += f"--- new file: {u} ---\n{snippet}\n\n"
    combined += f"=== git diff {base_ref} ===\n{diff_body}"
    if len(combined) > max_chars:
        return combined[:max_chars] + f"\n\n... [truncated at {max_chars} chars; inspect files directly in {wt}]"
    return combined


def _derive_pr_base(base_ref: str) -> str:
    """Turn refs like `origin/main` or `refs/remotes/origin/release` into a GitHub base branch name."""
    cleaned = base_ref.strip()
    if cleaned.startswith("refs/remotes/"):
        cleaned = cleaned[len("refs/remotes/"):]
    if cleaned.startswith("refs/heads/"):
        return cleaned[len("refs/heads/"):]
    if "/" in cleaned:
        return cleaned.split("/", 1)[1]
    return cleaned or "main"


# ---------------------------------------------------------------------------
# Parse Args & Setup
# ---------------------------------------------------------------------------

repo_root = Path(WORKSPACES[0]).resolve()
pack = args["pack"]
branch = args["branch"]
brief = args["brief"]
base_ref = args.get("base_ref", "origin/main")
eval_mode = args.get("eval_mode", "keyword")
require_format = bool(args.get("require_format", False))
run_probes = bool(args.get("run_probes", True))
probe_limit = int(args.get("probe_limit", 4))
max_check_fix_rounds = int(args.get("max_check_fix_rounds", 2))
max_critic_rounds = int(args.get("max_critic_rounds", 2))
allow_fixture_edits = bool(args.get("allow_fixture_edits", False))
allowed_extra_paths = list(args.get("allowed_extra_paths") or [])
open_pr = bool(args.get("open_pr", False))
remote = args.get("remote", "fork")
repo = args.get("repo", "lorelum/lorelum-packs")
pr_title = args.get("pr_title") or f"feat({pack}): update Pack per brief"
model = args.get("model", "inherit")
eval_model = args.get("eval_model", "flash")
cleanup_worktree = bool(args.get("cleanup_worktree", False))
scripts_dir = Path(args["scripts_dir"]).resolve() if args.get("scripts_dir") else None

stamp = _dt.datetime.now().strftime("%Y%m%d-%H%M%S")
run_dir = repo_root / "tmp" / "pack-dev-loop" / f"{pack}-{stamp}"
run_dir.mkdir(parents=True, exist_ok=True)
wt = repo_root / "tmp" / f"wt-loop-{pack}-{stamp}"

(run_dir / "brief.md").write_text(brief + "\n", encoding="utf-8")

py_bin = _find_yaml_python()
phase("Setup")
log(f"Pack={pack} | branch={branch} | base_ref={base_ref} | eval_mode={eval_mode} | open_pr={open_pr} | python={py_bin}")
_must(["git", "-C", str(repo_root), "fetch", "origin", "--tags"])

# Fail fast if local branch already exists (never overwrite a prior verified local branch with -B)
existing_branch = _run(["git", "-C", str(repo_root), "show-ref", "--verify", "--quiet", f"refs/heads/{branch}"])
if existing_branch.returncode == 0:
    raise RuntimeError(
        f"local branch `{branch}` already exists; choose a new branch name or delete the old branch explicitly "
        f"(`git branch -D {branch}`) instead of overwriting it."
    )

if wt.exists():
    _run(["git", "-C", str(repo_root), "worktree", "remove", "--force", str(wt)])
_must(["git", "-C", str(repo_root), "worktree", "add", "-b", branch, str(wt), base_ref])
log(f"Created isolated worktree: {wt}")

agent_cids: list[tuple[str, str]] = []
author = None
try:
    # -----------------------------------------------------------------------
    # Phase 2: Author + Deterministic Gate Loop
    # -----------------------------------------------------------------------

    phase("Author & Pack-Check")

    fixture_rule = (
        f"You MAY update files under `fixtures/{pack}/` only where the brief explicitly requires it."
        if allow_fixture_edits
        else "ANTI-GOODHART GUARD: Do NOT modify any file under `fixtures/` (existing evaluation baselines are frozen)."
    )
    extra_scope_rule = (
        f"Allowed extra paths outside `packs/{pack}/`: {', '.join(allowed_extra_paths)}."
        if allowed_extra_paths
        else f"Do NOT modify files outside `packs/{pack}/`" + (f" and `fixtures/{pack}/`." if allow_fixture_edits else ".")
    )

    author_standing = f"""You are the Knowledge Pack Author working strictly inside `{wt}`.
Never touch any file outside `{wt}`.
Do NOT edit `.lorelum/registry.yaml`, do NOT create tags, and do NOT run `git commit`, `git push`, or `git merge` (the workflow handles commits after gates and Critic pass).
Follow the repository's Pack conventions:
- Keep Practice bodies concise, scannable, and high-density (`**Decision:**` bullets + `**Limits:**`, concise frontmatter `anti_patterns`, no padded narrative essays).
- Keep all localized companions (`i18n/zh-CN/` when present) semantically aligned and synced via `lore i18n sync`.
- {fixture_rule}
- {extra_scope_rule}
- Prefer direct, minimal edits that satisfy the brief cleanly without speculative bloat.
"""

    author = agent(author_standing, role=f"Author ({pack})", model=model)

    author_schema = {
        "type": "object",
        "required": ["summary", "files_changed", "commit_message", "notes"],
        "properties": {
            "summary": {"type": "string"},
            "files_changed": {"type": "array", "items": {"type": "string"}},
            "commit_message": {"type": "string"},
            "notes": {"type": "string"},
        },
    }

    author_res = await author(
        f"Implement the following frozen brief for Pack `{pack}` inside `{wt}`:\n\n"
        f"--- BRIEF ---\n{brief}\n--- END BRIEF ---\n\n"
        f"Inspect existing files under `{wt / 'packs' / pack}` first, make the changes cleanly, "
        f"sync `i18n/zh-CN` if that locale exists (`lore i18n sync`), do NOT run `git commit`, "
        f"and call `finish` with your summary.",
        schema=author_schema,
    )
    if author.conversation_id:
        agent_cids.append(("author", author.conversation_id))
    log(f"Author initial pass complete: {author_res['summary']}")

    check_report = _run_pack_check(py_bin, wt, repo_root, scripts_dir, pack, base_ref, eval_mode, require_format, run_dir, "round0")
    for fix_round in range(1, max_check_fix_rounds + 1):
        fixture_violations, out_of_scope = _check_scope_and_fixtures(wt, base_ref, pack, allow_fixture_edits, allowed_extra_paths)
        if check_report["passed"] and not fixture_violations and not out_of_scope:
            break
        log(
            f"Gate round {fix_round}: pack-check passed={check_report['passed']} "
            f"(errors={check_report['error_count']}, fixture_violations={len(fixture_violations)}, out_of_scope={len(out_of_scope)}) -> asking Author to fix"
        )
        err_lines = list(check_report.get("errors") or [])
        if fixture_violations:
            err_lines.append(
                f"[anti-goodhart] Unauthorized edits under fixtures/: {', '.join(fixture_violations)}. "
                "Revert them with `git checkout -- fixtures/`."
            )
        if out_of_scope:
            err_lines.append(
                f"[scope-guard] Unauthorized edits outside allowed paths: {', '.join(out_of_scope)}. "
                "Revert them before continuing."
            )
        author_res = await author(
            "The deterministic gate failed. Fix every blocking error below inside "
            f"`{wt}` (do NOT weaken tests, do NOT touch frozen fixtures, and do NOT run `git commit`), then call `finish`:\n\n"
            + "\n".join(f"- {e}" for e in err_lines),
            schema=author_schema,
        )
        check_report = _run_pack_check(py_bin, wt, repo_root, scripts_dir, pack, base_ref, eval_mode, require_format, run_dir, f"round{fix_round}")

    fixture_violations, out_of_scope = _check_scope_and_fixtures(wt, base_ref, pack, allow_fixture_edits, allowed_extra_paths)
    if fixture_violations:
        check_report["passed"] = False
        check_report.setdefault("errors", []).append(f"[anti-goodhart] Unauthorized fixture edits remain: {fixture_violations}")
    if out_of_scope:
        check_report["passed"] = False
        check_report.setdefault("errors", []).append(f"[scope-guard] Out-of-scope edits remain: {out_of_scope}")
    check_report["error_count"] = len(check_report.get("errors") or [])

    log(
        f"Deterministic gate result: passed={check_report['passed']} "
        f"(errors={check_report['error_count']}, warnings={check_report['warning_count']})"
    )

    # -----------------------------------------------------------------------
    # Phase 3: Parallel Behavioral Smoke Probes (optional)
    # -----------------------------------------------------------------------

    probe_results: list[dict] = []
    probes_all_skipped = False
    catalog_file = wt / "fixtures" / pack / "practice-catalog.yaml"
    if run_probes and check_report["passed"] and catalog_file.is_file():
        phase("Behavioral Eval")
        cat_doc = _load_yaml(py_bin, catalog_file)
        entries = (cat_doc.get("practices") or cat_doc.get("entries") or [])[:probe_limit]
        if entries:
            log(f"Running {len(entries)} parallel blind-vs-injected behavioral probes (model={eval_model})")
            pack_practices_dir = wt / "packs" / pack / "practices"
            id_to_text: dict[str, str] = {}
            for pf in pack_practices_dir.rglob("*.md"):
                raw = pf.read_text(encoding="utf-8")
                if raw.startswith("---"):
                    fm_text = raw.split("---", 2)[1]
                    for line in fm_text.splitlines():
                        if line.startswith("id:"):
                            pid_val = line.split(":", 1)[1].strip().strip("\"'")
                            if pid_val:
                                id_to_text[pid_val] = raw
                            break

            probe_schema = {
                "type": "object",
                "required": ["practice_id", "verdict", "evidence"],
                "properties": {
                    "practice_id": {"type": "string"},
                    "verdict": {"type": "string", "enum": ["moved-toward", "no-change", "harmful", "skipped"]},
                    "evidence": {"type": "string"},
                },
            }

            indexed_entries = list(enumerate(entries, 1))

            async def _run_one_probe(item: tuple[int, dict]) -> dict:
                idx, entry = item
                pid = str(entry.get("id") or entry.get("practice_id") or f"entry-{idx}")
                slug = pid.split(".")[-1][:12]
                prompt_text = str(
                    entry.get("positive_trigger")
                    or entry.get("positive_prompt")
                    or entry.get("prompt")
                    or entry.get("scenario")
                    or ""
                ).strip()
                expected = str(entry.get("expected_behavior") or "").strip()
                forbidden = str(entry.get("forbidden_behavior") or "").strip()
                practice_body = id_to_text.get(pid, "")
                if not prompt_text or not practice_body:
                    return {
                        "practice_id": pid,
                        "verdict": "skipped",
                        "evidence": f"skipped (missing {'prompt' if not prompt_text else 'practice body'})",
                    }

                no_tools_rule = (
                    "STRICT ISOLATION: Do NOT call any tools, do NOT run shell commands or `lore` CLI, "
                    "and do NOT read any files. Answer directly from the scenario below (3-6 concise sentences) "
                    "and call `finish` immediately."
                )
                blind_a = agent(
                    f"{no_tools_rule}\n\nScenario:\n{prompt_text}",
                    schema={"type": "string"},
                    role=f"Probe #{idx} blind ({slug})",
                    model=eval_model,
                )
                inj_a = agent(
                    f"{no_tools_rule}\nYou have decided to follow the team Practice below.\n\n"
                    f"--- TEAM PRACTICE ---\n{practice_body}\n--- END PRACTICE ---\n\nScenario:\n{prompt_text}",
                    schema={"type": "string"},
                    role=f"Probe #{idx} inj ({slug})",
                    model=eval_model,
                )
                blind_ans, inj_ans = await parallel([blind_a, inj_a], lambda a: a)
                if blind_a.conversation_id:
                    agent_cids.append((f"probe-{idx:02d}-blind-{slug}", blind_a.conversation_id))
                if inj_a.conversation_id:
                    agent_cids.append((f"probe-{idx:02d}-inj-{slug}", inj_a.conversation_id))

                judge = agent(
                    "Do NOT call any file or shell tools; score solely from the text below and call `finish`.\n"
                    "Score whether the injected Practice moved the answer toward `expected_behavior` without triggering `forbidden_behavior`.\n"
                    "Rules: `moved-toward` if injected improves on blind toward expected without forbidden; "
                    "`no-change` if blind already satisfied expected or no material change; "
                    "`harmful` if injected degrades or triggers forbidden.\n\n"
                    f"Practice ID: {pid}\nExpected: {expected}\nForbidden: {forbidden}\n\n"
                    f"Blind answer:\n{blind_ans}\n\nInjected answer:\n{inj_ans}",
                    schema=probe_schema,
                    role=f"Probe #{idx} judge ({slug})",
                    model=eval_model,
                )
                verdict = await judge
                if judge.conversation_id:
                    agent_cids.append((f"probe-{idx:02d}-judge-{slug}", judge.conversation_id))
                return verdict

            probe_results = await parallel(indexed_entries, _run_one_probe)
            harmful = [r for r in probe_results if r["verdict"] == "harmful"]
            moved = [r for r in probe_results if r["verdict"] == "moved-toward"]
            skipped = [r for r in probe_results if r["verdict"] == "skipped"]
            probes_all_skipped = bool(probe_results) and len(skipped) == len(probe_results)
            log(
                f"Behavioral probes done: total={len(probe_results)}, moved-toward={len(moved)}, "
                f"harmful={len(harmful)}, skipped={len(skipped)}"
            )
            if probes_all_skipped:
                log("WARN: all behavioral probes were skipped (check practice-catalog.yaml schema / Practice IDs)")

    # -----------------------------------------------------------------------
    # Phase 4: Zero-History Adversarial Critic <-> Author Convergence
    # -----------------------------------------------------------------------

    critic_history: list[dict] = []
    critic_blocking_remaining: list[dict] = []
    critic_approved = max_critic_rounds == 0

    if check_report["passed"] and max_critic_rounds > 0:
        phase("Adversarial Critic")

        critic_schema = {
            "type": "object",
            "required": ["verdict", "blocking", "non_blocking", "summary"],
            "properties": {
                "verdict": {"type": "string", "enum": ["approve", "request_changes"]},
                "blocking": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["id", "file", "claim", "reachable_impact", "fix"],
                        "properties": {
                            "id": {"type": "string"},
                            "file": {"type": "string"},
                            "claim": {"type": "string"},
                            "reachable_impact": {"type": "string"},
                            "fix": {"type": "string"},
                        },
                    },
                },
                "non_blocking": {"type": "array", "items": {"type": "string"}},
                "summary": {"type": "string"},
            },
        }

        rebuttal_schema = {
            "type": "object",
            "required": ["fixed", "rebutted", "summary"],
            "properties": {
                "fixed": {"type": "array", "items": {"type": "string"}},
                "rebutted": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["id", "reason"],
                        "properties": {"id": {"type": "string"}, "reason": {"type": "string"}},
                    },
                },
                "summary": {"type": "string"},
            },
        }

        prior_rebuttals: list[dict] = []
        # Up to `max_critic_rounds` fix cycles, plus 1 final verification review so the last fix can converge
        total_reviews = max_critic_rounds + 1
        for c_round in range(1, total_reviews + 1):
            diff_snapshot = _full_diff(wt, base_ref)
            rebuttal_ctx = (
                f"\nAuthor rebuttals from prior round (verify objectively against disk):\n{json.dumps(prior_rebuttals, ensure_ascii=False, indent=2)}\n"
                if prior_rebuttals
                else ""
            )
            critic_prompt = (
                f"You are an independent, zero-history Adversarial Critic auditing Pack `{pack}` inside `{wt}`.\n"
                f"Do NOT edit any file. Verify every claim against actual files in `{wt}`.\n"
                "Classify findings strictly:\n"
                "- `blocking`: real correctness defect, broken link/YAML/schema, EN/zh-CN semantic divergence, missing stated brief requirement, or misleading guidance with concrete reachable impact.\n"
                "- `non_blocking`: concrete optional polish.\n"
                "- Set `verdict` to `approve` when `blocking` is empty, and `request_changes` only when `blocking` is non-empty.\n"
                "- Do NOT report speculative over-defense, style nits, or demand padding Practice bodies with narrative fluff.\n\n"
                f"--- BRIEF ---\n{brief}\n--- END BRIEF ---\n\n"
                f"--- PACK-CHECK SUMMARY ---\n{check_report.get('_pr_stats_md', '')}\n"
                f"Warnings: {json.dumps(check_report.get('warnings') or [], ensure_ascii=False)}\n"
                f"Behavioral probes: {json.dumps(probe_results, ensure_ascii=False)}\n"
                f"{rebuttal_ctx}\n"
                f"--- DIFF ---\n{diff_snapshot}\n"
            )
            c_agent = agent(critic_prompt, schema=critic_schema, role=f"Adversarial Critic R{c_round}", model=model)
            c_res = await c_agent
            if c_agent.conversation_id:
                agent_cids.append((f"critic-r{c_round}", c_agent.conversation_id))
            critic_history.append({"round": c_round, "review": c_res})
            critic_blocking_remaining = c_res.get("blocking") or []
            critic_approved = (c_res.get("verdict") == "approve") and (not critic_blocking_remaining)
            log(
                f"Critic R{c_round}: verdict={c_res['verdict']} "
                f"(blocking={len(critic_blocking_remaining)}, non_blocking={len(c_res.get('non_blocking') or [])})"
            )
            if critic_approved:
                break

            # No fix cycles remaining after the final verification review
            if c_round > max_critic_rounds:
                log(f"Max fix rounds ({max_critic_rounds}) exhausted; Critic did not approve")
                break

            # Hand back to Author with explicit anti-over-defense rebuttal authority
            reb = await author(
                f"Adversarial Critic Round {c_round} returned verdict=`{c_res['verdict']}` with "
                f"{len(critic_blocking_remaining)} blocking finding(s):\n\n"
                f"{json.dumps(critic_blocking_remaining, ensure_ascii=False, indent=2)}\n\n"
                f"Critic summary: {c_res.get('summary')}\n"
                f"Non-blocking notes: {json.dumps(c_res.get('non_blocking') or [], ensure_ascii=False)}\n\n"
                f"Verify every finding against actual files in `{wt}`:\n"
                "1. Fix every genuine defect cleanly (sync `i18n/zh-CN` if canonical EN changed; do NOT touch frozen fixtures; do NOT run `git commit`).\n"
                "2. Explicitly REBUT any false positive, speculative over-defense, or bloat suggestion with concrete evidence—do NOT pad Practice bodies to appease the Critic.\n"
                "3. Call `finish` with `fixed` and `rebutted`.",
                schema=rebuttal_schema,
            )
            critic_history[-1]["author_response"] = reb
            prior_rebuttals = reb.get("rebutted") or []
            log(f"Author R{c_round} response: fixed={len(reb.get('fixed') or [])}, rebutted={len(prior_rebuttals)}")

            # Re-verify BOTH deterministic pack-check AND Anti-Goodhart/scope guards after Critic-driven edits
            check_report = _run_pack_check(py_bin, wt, repo_root, scripts_dir, pack, base_ref, eval_mode, require_format, run_dir, f"critic-r{c_round}")
            fix_v, scope_v = _check_scope_and_fixtures(wt, base_ref, pack, allow_fixture_edits, allowed_extra_paths)
            if fix_v:
                check_report["passed"] = False
                check_report.setdefault("errors", []).append(f"[anti-goodhart] Unauthorized fixture edits during Critic R{c_round}: {fix_v}")
            if scope_v:
                check_report["passed"] = False
                check_report.setdefault("errors", []).append(f"[scope-guard] Out-of-scope edits during Critic R{c_round}: {scope_v}")
            check_report["error_count"] = len(check_report.get("errors") or [])
            if not check_report["passed"]:
                log(f"Post-critic pack-check/guard FAILED ({check_report['error_count']} errors); stopping Critic loop")
                break

    del author
    author = None

    # -----------------------------------------------------------------------
    # Phase 5: Token Accounting, Scope Check, Commit, Optional OPEN PR, Report
    # -----------------------------------------------------------------------

    phase("Package & Report")

    # Final Anti-Goodhart & scope re-check before packaging
    final_fix_v, final_scope_v = _check_scope_and_fixtures(wt, base_ref, pack, allow_fixture_edits, allowed_extra_paths)
    if final_fix_v:
        check_report["passed"] = False
        check_report.setdefault("errors", []).append(f"[anti-goodhart] Unauthorized fixture edits: {final_fix_v}")
    if final_scope_v:
        check_report["passed"] = False
        check_report.setdefault("errors", []).append(f"[scope-guard] Out-of-scope edits: {final_scope_v}")
    check_report["error_count"] = len(check_report.get("errors") or [])

    # Run scripts/eval-transcripts on all captured workflow agent conversations
    token_md = ""
    token_json_path = run_dir / "tokens.json"
    token_md_path = run_dir / "tokens.md"
    if agent_cids:
        et_script = _resolve_script(wt, repo_root, scripts_dir, "eval-transcripts")
        if et_script.is_file():
            et_cmd = [py_bin, str(et_script), "--out", str(token_json_path), "--markdown", str(token_md_path), "--extract-signals"]
            for lbl, cid in agent_cids:
                et_cmd += ["--run", f"{lbl}={cid}"]
            et_proc = _run(et_cmd, cwd=wt, timeout=60.0)
            if et_proc.returncode == 0 and token_md_path.is_file():
                token_md = token_md_path.read_text(encoding="utf-8")
            else:
                log(f"WARN: eval-transcripts exited {et_proc.returncode}: {(et_proc.stderr or et_proc.stdout).strip()[:300]}")
        else:
            log(f"WARN: eval-transcripts script not found (checked {et_script}); skipping token accounting")

    critic_lines = []
    for ch in critic_history:
        rev = ch["review"]
        critic_lines.append(
            f"- **Round {ch['round']}:** `{rev['verdict']}` "
            f"(blocking: {len(rev.get('blocking') or [])}, non-blocking: {len(rev.get('non_blocking') or [])}) — {rev['summary']}"
        )
        if ch.get("author_response"):
            ar = ch["author_response"]
            critic_lines.append(
                f"  - Author response: fixed {len(ar.get('fixed') or [])}, rebutted {len(ar.get('rebutted') or [])} — {ar['summary']}"
            )

    probe_lines = [
        f"- `{r['practice_id']}`: `{r['verdict']}` — {r['evidence']}"
        for r in probe_results
    ]

    pr_body = "\n".join(
        [
            "## Summary",
            "",
            author_res.get("summary", ""),
            "",
            "### Brief scope",
            brief,
            "",
            "## Verification",
            "",
            check_report.get("_pr_stats_md", "").strip(),
            "",
            "### Adversarial Critic convergence (zero-history)",
            *(critic_lines or ["- Not run (`max_critic_rounds=0` or gate failed)."]),
            "",
            *(["### Behavioral smoke probes", *probe_lines, ""] if probe_lines else []),
            *(["### Workflow token accounting (`scripts/eval-transcripts`)", "", token_md.strip(), ""] if token_md else []),
            "## AI assistance disclosure",
            "",
            "- [x] Drafted, verified, and adversarially reviewed via `scripts/workflows/pack-dev-loop` under maintainer brief; awaiting human review and merge.",
            "",
        ]
    )
    pr_body = pr_body.replace(str(wt), "<worktree>").replace(str(wt).replace("\\", "/"), "<worktree>")
    pr_body = pr_body.replace(str(repo_root), "<repo>").replace(str(repo_root).replace("\\", "/"), "<repo>")
    pr_body_path = run_dir / "pr-body.md"
    pr_body_path.write_text(pr_body, encoding="utf-8")

    # Stage & commit allowed changes (and also support pre-committed branch changes cleanly)
    commit_sha: str | None = None
    pr_url: str | None = None
    harmful_probes = [r for r in probe_results if r["verdict"] == "harmful"]
    skipped_probes = [r for r in probe_results if r["verdict"] == "skipped"]
    ready_to_commit = (
        bool(check_report["passed"])
        and critic_approved
        and not critic_blocking_remaining
        and not harmful_probes
        and not probes_all_skipped
    )
    dirty_files = _changed_files(wt, base_ref)

    if not ready_to_commit:
        log(
            f"Skipping commit/PR: pack_check_passed={check_report['passed']}, critic_approved={critic_approved}, "
            f"critic_blocking={len(critic_blocking_remaining)}, harmful_probes={len(harmful_probes)}, "
            f"probes_all_skipped={probes_all_skipped}"
        )
    elif dirty_files:
        add_targets = [f"packs/{pack}"]
        if allow_fixture_edits and (wt / "fixtures" / pack).is_dir():
            add_targets.append(f"fixtures/{pack}")
        for ep in allowed_extra_paths:
            if ep.strip() and (wt / ep.strip()).exists():
                add_targets.append(ep.strip())
        _must(["git", "-C", str(wt), "add", "--", *add_targets])

        staged = _run(["git", "-C", str(wt), "diff", "--cached", "--name-only"]).stdout.strip()
        if staged:
            cmsg = author_res.get("commit_message") or pr_title
            _must(["git", "-C", str(wt), "commit", "-m", cmsg])
            commit_sha = _must(["git", "-C", str(wt), "rev-parse", "HEAD"]).strip()
            log(f"Committed on `{branch}`: {commit_sha[:7]}")
        else:
            ahead = int(_must(["git", "-C", str(wt), "rev-list", "--count", f"{base_ref}..HEAD"]).strip() or "0")
            if ahead > 0:
                commit_sha = _must(["git", "-C", str(wt), "rev-parse", "HEAD"]).strip()
                log(f"Using {ahead} existing commit(s) on `{branch}`: {commit_sha[:7]}")

        # Guard against leftover uncommitted changes before pushing or deleting worktree
        leftover = _run(["git", "-C", str(wt), "status", "--porcelain"]).stdout.strip()
        if leftover:
            raise RuntimeError(f"unexpected uncommitted files remain after staging allowed paths:\n{leftover}")

        if open_pr and commit_sha:
            _must(["git", "-C", str(wt), "push", "-u", remote, branch])
            head_spec = branch
            remote_url = _run(["git", "-C", str(wt), "remote", "get-url", remote]).stdout.strip()
            if "github.com" in remote_url:
                owner = remote_url.rstrip("/").split("/")[-2].split(":")[-1]
                head_spec = f"{owner}:{branch}"
            pr_base = _derive_pr_base(base_ref)
            pr_url = _must(
                [
                    "gh",
                    "pr",
                    "create",
                    "--repo",
                    repo,
                    "--base",
                    pr_base,
                    "--head",
                    head_spec,
                    "--title",
                    pr_title,
                    "--body-file",
                    str(pr_body_path),
                ],
                cwd=wt,
            ).strip()
            log(f"Opened OPEN PR against `{pr_base}` (not merged): {pr_url}")
            cleanup_worktree = True

    final_report = {
        "pack": pack,
        "branch": branch,
        "worktree": None if cleanup_worktree else str(wt),
        "commit": commit_sha,
        "pr_url": pr_url,
        "ready_to_commit": ready_to_commit,
        "pack_check_passed": check_report["passed"],
        "pack_check_errors": check_report.get("errors") or [],
        "pack_check_warnings": check_report.get("warnings") or [],
        "critic_rounds": len(critic_history),
        "critic_approved": critic_approved,
        "critic_blocking_remaining": len(critic_blocking_remaining),
        "probe_summary": {
            "total": len(probe_results),
            "moved_toward": len([r for r in probe_results if r["verdict"] == "moved-toward"]),
            "no_change": len([r for r in probe_results if r["verdict"] == "no-change"]),
            "harmful": len(harmful_probes),
            "skipped": len(skipped_probes),
        },
        "artifacts": {
            "run_dir": str(run_dir),
            "pr_body": str(pr_body_path),
            "tokens_json": str(token_json_path) if token_json_path.is_file() else None,
            "tokens_md": str(token_md_path) if token_md_path.is_file() else None,
        },
    }
    (run_dir / "report.json").write_text(json.dumps(final_report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(final_report, indent=2, ensure_ascii=False))
finally:
    if author is not None:
        del author
    if cleanup_worktree and wt.exists():
        _run(["git", "-C", str(repo_root), "worktree", "remove", "--force", str(wt)])
        log(f"Cleaned up temporary worktree: {wt}")
