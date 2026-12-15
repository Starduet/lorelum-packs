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
    description: Interpolating ORDER BY columns, passing raw JSON filter objects with query operators, mishandling LIKE wildcards, or compiling untrusted regexes enables exfiltration or CPU DoS.
    severity: warn
---

**Reminder:** Parameterize data values, allowlist every dynamic query identifier/operator, and bound untrusted search patterns.
- **Allowlist identifiers & ORM/NoSQL filters:** SQL placeholders (`$1`, `?`) bind values only—never column/table names, `ORDER BY`, or `ASC`/`DESC` (map via static dictionary, reject unknown keys). Never pass raw decoded JSON into MongoDB queries or ORM `where` clauses (blocks `$ne`/`$regex`/`$where` and relation traversals probing hidden fields like `passwordHash`/`apiKey`).
- **Escape literal `LIKE` & avoid backtracking user regexes:** For literal search, escape `%`, `_`, and escape chars (`ESCAPE` where required); guard intentional leading `%term%` scans. Never compile untrusted regexes in backtracking engines (JS `RegExp`, Python `re`, PCRE—length caps do not stop `(a+)+$`); use literal search or linear-time engines (`re2`, Go `regexp`, Rust `regex`) with pattern-size and match caps.

**Limits:** Static internal SQL fragments assembled solely from compile-time constants need no runtime allowlist lookups.
