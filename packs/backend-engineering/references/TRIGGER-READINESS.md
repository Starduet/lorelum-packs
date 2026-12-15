# Deterministic Trigger Readiness (Preparing for `lorelum/lorelum#348` Stages 2–4)

This reference maps how `backend-engineering@0.2.0`'s two-tier Practices pair with Lorelum's upcoming deterministic `triggers` and host-hook hint injection (`lorelum/lorelum#325` / `#348`).

> **Core semantics rule:** **A trigger identifies a potentially relevant Practice, not a defect, missing control, or review severity.** Injected hints must stay advisory ("consider checking `<practice-id>`") so valid implementations (e.g., allowlisted CORS echo, `std::sync::Mutex` dropped before `.await`, or legitimate `fs.writeFile` on scratch files) are never flagged merely for matching a token.
>
> **Current CLI compatibility note:** `Lorelum 0.1.0-alpha.8` does not yet include the PR `#348` `triggers` frontmatter schema. No `triggers:` YAML keys are emitted in this candidate yet so validation stays clean on `alpha.8`.

## 1. Why Public Backend Packs Split Into Two Retrieval Tiers

- **Universal Core Decisions (55 Practices)** govern architectural, modeling, contract, storage, security, and distributed design choices that rarely map cleanly to one file glob or syntax token. They should remain **semantic-retrieval driven** (`lore query` during planning, coding, and code review) rather than spam-injected on every commit.
- **Pitfall Micro-Reminders (13 Practices)** target narrow, high-impact implementation hazards whose prose starts with `**Reminder:**` and stays compact for zero-truncation hints—but even among Micro-Reminders, **not all signals have equal precision**.

## 2. Honest Precision Grading (Grade A / B / C)

Shared cross-language Packs cannot rely broadly on `triggers.paths` because repository layouts vary across TypeScript, Python, Go, and Rust (and `lore validate` warns on broad globs such as `**` or `**/*.ts`). Even narrower convention globs such as `**/migrations/**`, `**/*.sql`, `**/k8s/**`, or `**/helm/**` are **candidate scopes only**—never fire multiple Practices simultaneously on one generic file match without deduplicating/capping injected hints per turn to avoid multi-injection noise.

Also distinguish two error types: **(1) topic-match on valid code** (acceptable in small doses when advisory and measured on real repos) vs. **(2) wrong-topic token collision** (e.g., matching Rust `clap::Command::new("serve")` as subprocess spawning or `SET LOCAL statement_timeout` as tenant RLS—always avoid these in Grade A!).

### Grade A — Low-Noise Syntax/API Hint Candidates (Truly Narrow Topic Match)

Only signals whose literal presence reliably points to the intended topic belong here:

| Practice | Candidate Scope (optional) | High-Signal Diff Tokens |
| --- | --- | --- |
| `security.prevent-unsafe-deserialization-and-template-injection` (`[Micro]`) | — | `pickle.loads`, `render_template_string`, `ejs.render(` |
| `security.configure-cors-and-cross-origin-credentials` (`[Micro]`) | — | `Access-Control-Allow-Origin`, `Access-Control-Allow-Credentials` |
| `security.isolate-multi-tenant-shared-resources` (`[Micro]`) | — | `ENABLE ROW LEVEL SECURITY`, `FORCE ROW LEVEL SECURITY`, `SET app.` |
| `resilience.design-health-probes-and-startup-readiness` (`[Micro]`) | `**/k8s/**`, `**/helm/**`, `**/charts/**` | `livenessProbe`, `readinessProbe`, `preStop`, `/livez`, `/readyz` |
| `ingress.control-shared-caching-and-validators` (`[Micro]`) | — | `s-maxage` |

### Grade B — Context-Dependent Signals (Require AST, Type, Scope, or Dataflow Filtering)

Raw string matching alone causes wrong-topic collisions or high noise here; deterministic triggers should require **compound context** (type resolution, language/AST scope, or untrusted-input flow), not bare strings:

| Practice | Why Single-Token Matching Is Noisy / Wrong-Topic | Required Compound Context |
| --- | --- | --- |
| `security.prevent-unsafe-deserialization-and-template-injection` (`[Micro]`) | `yaml.load(..., Loader=SafeLoader)` and React `Object.assign` are benign | Unsafe YAML loader (`yaml.load` without `SafeLoader`) or deep merge/assign with untrusted keys |
| `security.isolate-multi-tenant-shared-resources` (`[Micro]`) | `SET LOCAL statement_timeout = '2s'` is a timeout, not tenant RLS | `SET LOCAL` / `SET ROLE` setting tenant/role/RLS session variables |
| `concurrency.bound-subprocess-execution-and-io` (`[Micro]`) | Rust `clap::Command::new` is CLI arg parsing; CLI-heavy repos import `exec.Command`/`child_process` everywhere | Resolved `std::process::Command::new`, `subprocess.Popen`/`shell=True`, or `exec.Command`/`child_process` with dynamic args or piped stdio |
| `ingress.control-shared-caching-and-validators` (`[Micro]`) | `Vary` and `ETag` appear in client SDKs, S3 metadata, and optimistic concurrency (`If-Match`) | Server-side HTTP response header emission (`Cache-Control`, `Vary`, `ETag`) |
| `data.build-safe-dynamic-queries-and-filters` (`[Micro]`) | Literal `LIKE` or static `re.compile(...)` is routine and safe | Interpolated `ORDER BY`/`LIMIT`, raw query builders (`orderByRaw`), or request-derived regex/pattern inputs |
| `data.enforce-db-timeouts-and-pooler-limits` (`[Micro]`) | `**/*.sql` fires on harmless `SELECT` fixtures and collides with `sequence-rolling-format-and-schema-changes` | DDL statements (`ALTER TABLE`, `CREATE INDEX`) inside migration paths, or `lock_timeout`/`pg_advisory_lock`/pooler config |
| `concurrency.avoid-blocking-async-event-loops-and-thread-pools` (`[Micro]`) | `std::sync::Mutex` dropped before `.await` and boot-time `readFileSync` are valid | Blocking APIs or `MutexGuard` inside `async fn`/`async def`/request handlers |
| `resilience.instrument-logs-metrics-and-traces` (`[Micro]`) | Generic `otel`/`prometheus` imports appear on every instrumented file | Metric label/tag definitions with dynamic variables, or `context.WithoutCancel` around I/O |
| `storage.design-sqlite-and-local-database-concurrency` (`Core`) | Read-only SQLite scripts need no WAL/writer-pool ceremony | SQLite open/pragma/write-tx code (`PRAGMA journal_mode`, `busy_timeout`, `sqlite3.connect`, `better-sqlite3`, `rusqlite`) |

### Grade C — Too Broad for Simple Regex Triggers (Keep Semantic Retrieval Primary)

Do **not** wire broad token regexes for these; routine benign code (`fetch()`, `db.Query()`, `fs.writeFile()`, Go maps) appears everywhere and would spam context:

| Practice | Why Simple Triggers Are Counterproductive | Recommended Path |
| --- | --- | --- |
| `data.avoid-connection-and-cursor-leaks` (`[Micro]`) | `db.Query(`, `pool.connect(`, `conn.cursor(` match nearly every DB file | Semantic retrieval (`lore query`) or true static-analysis/AST leak rule |
| `concurrency.isolate-shared-memory-and-request-state` (`[Micro]`) | Go `map` usage and HTTP client init are ubiquitous | Semantic retrieval (`lore query`) or Go `-race` / AST taint check |
| `storage.write-files-atomically-and-durably` (`[Micro]`) | `fs.writeFile` / `open(..., "w")` fire constantly on scratch/log/test files | Semantic retrieval (`lore query`) when persisting state/config/secret files |
| `security.guard-outbound-requests-and-redirects` (`Core`) | `fetch(`, `http.Get(`, `requests.get(` match normal static internal/SDK calls | Semantic retrieval (`lore query`) or taint/dataflow from request input to URL |
| `ingress.preserve-protocol-and-proxy-contracts` (`Core`) | Ordinary HTTP clients and handlers read/write headers without proxying | Semantic retrieval (`lore query`) on reverse-proxy / BFF / relay changes |
| `storage.contain-untrusted-paths-and-archives` (`Core`) | `.startsWith(` and `path.join` are everywhere in non-security code | Semantic retrieval (`lore query`) or archive/upload-path static checks |

*(Note: For migration diffs under `**/migrations/**`, cap hint injection to at most one primary migration Practice—`data.sequence-rolling-format-and-schema-changes`—rather than firing multiple DB Practices together.)*
