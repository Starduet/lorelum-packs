---
anti_patterns:
  - description: Checking legacy sentinel values such as -1 for unlimited, magic string codes, or historical field quirks repeatedly across business logic and callers instead of translating them once at the read/adapter edge.
    id: anti-slop.legacy.leaking-sentinel-checks-downstream
    name: Legacy sentinel quirks leaking downstream
    severity: warn
applies_when: reading legacy database columns, overloaded flags or status strings, sentinel magic values like -1 meaning unlimited, bitmasks, or inconsistent historical payload shapes across callers and deciding whether to normalize them once at the read or adapter boundary instead of repeating special-case checks downstream
id: anti-slop.legacy.contain-inherited-representations
severity: warn
stage: legacy
tech_stack:
  - software-engineering
title: Translate Inherited Quirks Once at the Boundary
---

**Decision:** Translate inherited legacy fields, sentinel magic values, and historical format quirks
once at the existing read, parse, or adapter boundary into clean domain representations so
compatibility checks never spread across downstream modules.

- **Map legacy encodings to explicit domain types:** Convert magic values such as `-1` meaning
  "unlimited", `"0000-00-00"` or empty strings meaning "unset", overloaded status/flag columns,
  inconsistent historical payload shapes, or packed bitmasks into explicit domain types (tagged
  unions, structured objects, or typed enums) right where legacy data enters.
- **Keep reverse mapping at the write edge:** If the legacy database or external API still expects
  the old representation, convert from the clean domain model back to the legacy encoding only in
  the write adapter.
- **Keep core logic legacy-blind:** Downstream services, UI code, and new features should read only
  the clean representation, eliminating repeated `if quota == -1` compatibility checks across the
  codebase.

**Limits:** Distinct from `agentic-coding.implementation.validate-at-the-owning-boundary`, which
assigns validation ownership for incoming facts across layers; this Practice prevents historical
encodings and sentinel conventions from leaking into domain logic. Do not invent an extra adapter
layer when an existing repository/parser boundary can perform the translation directly, and do not
change stored wire formats without a planned migration. Stop once downstream callers operate purely
on clean domain representations and legacy sentinel handling is confined to the boundary.
