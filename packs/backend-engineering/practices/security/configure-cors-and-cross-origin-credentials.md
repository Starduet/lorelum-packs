---
id: backend-engineering.security.configure-cors-and-cross-origin-credentials
title: Configure CORS Origin Allowlists, Credentials, and Preflights Safely
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: configuring Access-Control-Allow-Origin, Access-Control-Allow-Credentials, CORS middleware, OPTIONS preflight handling, or cross-origin browser API policies on a backend server
anti_patterns:
  - id: backend-engineering.security.reflect-origin-with-credentials
    name: Reflect arbitrary Origin headers with credentials or match origins with loose regexes
    description: Echoing req.headers.origin alongside Access-Control-Allow-Credentials true, matching origins with unanchored regexes, or allowing Origin null with credentials lets malicious sites read authenticated API responses.
    severity: warn
---

**Reminder:** Treat CORS with `Access-Control-Allow-Credentials: true` as a data-read security boundary—echoing an **allowlist-verified** `Origin` is valid, while reflecting unvalidated `Origin` headers or loose regexes exposes authenticated responses.
- **Exact origin allowlists & conditional `Vary: Origin`:** Never reflect unvalidated `req.headers.origin` (or allow `Origin: null` from sandboxed iframes/file URLs) alongside `Access-Control-Allow-Credentials: true`. Match against an **exact allowlist** of `scheme://host[:port]` origins (avoid unanchored regexes like `/example\.com/` that match `example.com.evil.com`), then echo the matched origin. Emit `Vary: Origin` whenever responses vary by `Origin` and can be cached or reused across origins.
- **Preflight routing & CORS ≠ CSRF:** Distinguish intentional rejection of unsupported cross-origin callers from accidental auth/tenant/rate-limit middleware rejecting `OPTIONS` preflights (`401`/`403`) on routes meant to serve allowed browsers. Never rely on CORS alone to block cross-site writes—enforce server-side CSRF/origin controls because simple requests still execute.

**Limits:** Public unauthenticated APIs (`Access-Control-Allow-Origin: *` without credentials) need no per-origin allowlists; uncacheable responses or fixed single-origin headers need not add `Vary: Origin` mechanically.
