---
id: backend-engineering.data.build-safe-dynamic-queries-and-filters
title: Keep Dynamic Queries, Filters, Sorting, and Search Patterns Safe
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: constructing dynamic SQL or NoSQL queries from untrusted input (dynamic ORDER BY or columns, user-supplied ORM/NoSQL filter objects, LIKE wildcard escaping, or untrusted regex matching)
anti_patterns:
  - id: backend-engineering.data.interpolated-identifiers-or-raw-filter-passthrough
    name: Interpolate dynamic identifiers or pass raw user filter objects into queries
    description: Assuming an ORM prevents injection when interpolating ORDER BY columns, passing raw JSON filter objects with query operators, mishandling LIKE wildcards, or compiling untrusted regexes leads to data exfiltration or CPU DoS.
    severity: warn
---

**Decision:** Parameterize all data values, map every dynamic query identifier/operator through a strict server-side allowlist, separate literal search from wildcard syntax, and bound untrusted regex cost.
- **Allowlist dynamic identifiers:** SQL placeholders (`$1`, `?`) bind values only—never column/table names, `ORDER BY`, or `ASC`/`DESC`. Never interpolate user input into raw SQL/ORM fragments (`ORDER BY ${req.query.sort}`); map API names via a static dictionary and reject unknown keys.
- **Block raw operator injection in ORM/NoSQL filters:** Passing raw decoded JSON into MongoDB queries or ORM `where` clauses lets callers inject `$ne`/`$regex`/`$where` or relation traversals to probe hidden fields (`passwordHash`, `resetToken`). Allowlist permitted filter fields and operators per endpoint.
- **Literal vs. wildcard `LIKE`:** For literal search, escape `%`, `_`, and escape chars (with `ESCAPE` where needed) so `%` does not match every row; where wildcards are intentional, document/bound them and guard leading `%term%` scans on large tables.
- **Bound untrusted regexes:** Never compile user regexes in backtracking engines (JS `RegExp`, Python `re`, PCRE—length limits do not stop `(a+)+$`). Prefer literal search or linear-time engines (`re2`, Go `regexp`, Rust `regex`), and still cap pattern length, automaton size, and match work.

**Limits:** Static internal SQL fragments built strictly from compile-time constants (zero external input in identifiers/operators) do not need runtime allowlist lookups.

**Example:** A search route uses ORM parameterization for `tenant_id` but appends `.orderByRaw(req.query.sort)` and `findMany({ where: req.body.filter })`, allowing SQL injection and probing `{ apiKey: { startsWith: "sk_" } }`. Static column/filter allowlists close both leaks.
