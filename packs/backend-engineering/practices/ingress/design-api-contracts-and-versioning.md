---
id: backend-engineering.ingress.design-api-contracts-and-versioning
title: Design Extensible, Additive-First API Contracts and Deprecation Paths
stage: design
severity: warn
tech_stack: [backend]
applies_when: designing new external HTTP/RPC API endpoints, response envelopes, error schemas, enum evolution, or versioning and deprecating public API contracts
anti_patterns:
  - id: backend-engineering.ingress.breaking-unextensible-api-shape
    name: Ship rigid response shapes or break existing clients with in-place field changes
    description: Returning bare top-level arrays, reusing fields with changed types/meanings, leaking internal DB row structures, or removing fields without deprecation breaks unmigrated clients.
    severity: warn
---

**Decision:** Design external APIs for **additive-first evolution**—decouple API DTOs from database rows, verify actual client tolerance before assuming additions are safe, use structured error codes and extensible response envelopes for new endpoints, and deprecate breaking changes over a measured migration window.
- **Decouple DTOs & keep new responses extensible:** Never serialize raw ORM/DB rows directly (coupling internal column renames and sensitive fields to external callers). For new collection endpoints, prefer a top-level object (`{ items: [...], nextCursor: ... }`) so metadata can evolve in-body without breaking callers—while respecting existing bare-array APIs (which can still paginate via `Link` headers or established conventions).
- **Evolve additive-first, verifying real consumer strictness:** Renaming, removing, narrowing types, changing units/timezones, or making optional fields required is breaking. Adding optional fields or new enum values is **usually** backward-compatible, **provided** consumers do not run strict/closed decoders (e.g., Go `DisallowUnknownFields`, strict JSON Schema `additionalProperties: false`, signed payloads, or rigid generated SDK enums)—verify consumer tolerance before assuming zero breakage. Emit machine-readable error envelopes (`code`, `message`, `details`, `requestId`) instead of forcing prose parsing.
- **Version sparingly & deprecate visibly:** Prefer compatible evolution over multiplying `/v1`/`/v2`/`/v3` codebases. When breaking versions are unavoidable, run versions concurrently with `Deprecation` (RFC 9745) and `Sunset` (RFC 8594) headers, caller telemetry, and migration guides before removal.

**Limits:** Internal BFF endpoints deployed atomically with their sole client need no multi-month sunset windows; endpoints joining an existing API should follow its established envelope convention rather than inventing a second style mid-version.

**Example:** Changing `amount` from dollars to cents in place corrupts existing integrations, while adding an unexpected field to a strict `additionalProperties: false` partner webhook breaks deserialization. Adding `amountCents` alongside deprecated `amount`, verifying consumer decoder strictness, and tracking old-field callers before sunset prevents silent breakage.
