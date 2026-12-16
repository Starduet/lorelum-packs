---
id: backend-engineering.ingress.control-shared-caching-and-validators
title: Control Server-Emitted HTTP Cache Headers, Vary, and ETags Safely
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: configuring server-emitted HTTP Cache-Control, Vary, ETag, or Last-Modified headers on backend API endpoints served through CDNs or reverse proxies
anti_patterns:
  - id: backend-engineering.ingress.shared-cache-leaks-personalized-response
    name: Allow a shared CDN or proxy cache to reuse personalized or mismatched HTTP representations
    description: Serving cookie-authenticated or header-variant API responses through a CDN without private/no-store, matching Vary headers, or encoding-aware ETags leaks user data or serves wrong encodings.
    severity: warn
---

**Reminder:** Align server-emitted `Cache-Control`, `Vary`, and `ETag` with auth, CDN cache keys, and content encoding before responses cross shared proxies.
- **Personalized responses behind CDNs:** Under RFC 9111 §3.5, compliant shared caches skip reuse on `Authorization`-header requests unless `public`/`s-maxage`/`must-revalidate` allows it—**but** cookie-authenticated routes (or CDNs ignoring `Cookie`) readily leak User A's response to User B when `Cache-Control: max-age=...` omits `private` or `no-store`.
- **`Vary` & `ETag` under compression:** Whenever a shared or reusable cache could serve one request variant to another, ensure the actual cache key or `Vary` covers the varying inputs (`Accept-Encoding`, `Accept`, `Origin`, `Accept-Language`)—without mechanically demanding `Vary` when downstream reuse is disallowed or a trusted edge enforces explicit cache keys. Under RFC 9110 §8.8.3.3, on-the-fly compression that keeps validators must emit distinct strong ETags (`"abc-gzip"`) per encoding, downgrade to a weak ETag (`W/"abc"`), or omit `ETag`.

**Limits:** Skip redundant per-route headers when verified shared auth middleware already sets `private`/`no-store` (`no-store` alone bars both shared and private caches), no shared cache sits in front, or responses are uncacheable and need no `Vary`.
