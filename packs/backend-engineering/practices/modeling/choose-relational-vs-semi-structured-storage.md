---
id: backend-engineering.modeling.choose-relational-vs-semi-structured-storage
title: Choose Normalized Columns vs. JSONB/Document Fields by Query and Integrity Needs
stage: design
severity: warn
tech_stack: [backend]
applies_when: designing database schemas and deciding whether fields belong in typed relational columns and join tables versus JSON/JSONB or schemaless document blobs
anti_patterns:
  - id: backend-engineering.modeling.json-blob-for-core-relations
    name: Stuff core relational keys, state, or frequently filtered fields into an unvalidated JSON blob
    description: Storing foreign keys, auth scope, monetary balances, or core filter fields inside JSONB complicates relational constraints and indexing, blurs schema ownership, and invites write amplification on large mutable blobs.
    severity: warn
---

**Decision:** Put core entity identity, foreign keys, authorization/tenant scope, lifecycle state, monetary values, and heavily joined/constrained attributes in **typed relational columns**; reserve JSON/JSONB columns for genuinely variable, extensible, or parsed snapshot payloads—and validate/version their shape on write.
- **Keep relational invariants in typed columns:** Columns participating in `JOIN`s, `FOREIGN KEY`s, `UNIQUE` constraints, tenant isolation, or financial sums belong in first-class SQL columns where the database enforces types, nullability, referential integrity, and compact B-tree indexes directly (even though PostgreSQL can add expression/GIN indexes, generated columns, and `CHECK` constraints on JSONB, doing so for core relational keys adds unnecessary ceremony and maintenance drift).
- **Use JSONB deliberately for variable or snapshot data (not raw signed bytes):** Custom user-defined attributes, extensible provider metadata, or parsed point-in-time event snapshots fit JSONB cleanly—always validate the shape at write boundaries and include a `schema_version` when evolving structure. Never store raw webhook payloads in JSONB if you later need the exact original bytes for signature verification (JSONB normalizes whitespace and key order—store raw bytes/text separately).
- **Separate write contention from TOAST write amplification on large mutable JSON blobs:** Frequently updating one field inside a large JSONB document still rewrites the full row/TOAST value on disk (even `jsonb_set` only prevents application-layer clobbering of sibling keys, not full TOAST rewrites). Normalize hot frequently mutated fields into dedicated columns and guard concurrent updates explicitly.

**Limits:** Document-oriented workloads with truly arbitrary nested structures (user-built form schemas or canvas trees read/saved as one unit) naturally live in JSONB or document stores rather than over-normalized EAV tables.

**Example:** Storing `tenant_id`, `status`, and `price_cents` inside an unindexed `payload JSONB` column drops foreign-key checks, allows string `"100"` alongside integer `100`, and rewrites a 50KB TOAST blob on every status flip. Promoting core keys/state/price to typed columns while keeping only variable metadata in `metadata JSONB` fixes integrity and write cost.
