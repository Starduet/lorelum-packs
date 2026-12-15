---
id: backend-engineering.http.control-shared-caching-and-validators
title: Control Server-Emitted HTTP Cache Headers, Vary, and ETags Safely
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: configuring server-emitted HTTP Cache-Control, Vary, ETag, or Last-Modified headers on backend API endpoints served through CDNs or reverse proxies
anti_patterns:
  - id: backend-engineering.http.shared-cache-leaks-personalized-response
    name: Allow a shared CDN or proxy cache to reuse personalized or mismatched HTTP representations
    description: Serving cookie-authenticated or header-variant API responses through a CDN or proxy without non-shared directives, matching Vary headers, or encoding-aware ETags leaks user data or serves wrong encodings.
    severity: warn
---

**Decision:** Align server-emitted `Cache-Control`, `Vary`, and `ETag` headers with the endpoint's authentication model, CDN cache key, and content encoding so shared proxies never leak personalized data or mismatch representations.
- **Guard cookie-authenticated and personalized routes on shared caches:** Under RFC 9111 §3.5, compliant shared caches will not reuse responses to `Authorization`-header requests without `public`/`s-maxage`/`must-revalidate`—**but** cookie-authenticated routes (or CDNs ignoring `Cookie`) readily leak User A's response to User B if `Cache-Control: max-age=...` omits `private` or `no-store`. Emit `Cache-Control: no-store` or `private` on personalized/tenant-scoped endpoints traversing shared caches.
- **Declare `Vary` for every header that alters output:** List `Accept-Encoding`, `Accept`, `Origin`, or `Accept-Language` in `Vary` whenever cacheable output depends on them so proxies do not serve Brotli to plain clients or reuse CORS headers across origins.
- **Strong vs. weak `ETag` under compression:** Under RFC 9110 §8.8.3.3, strong ETags (`"abc"`) must differ per byte-representation (gzip/br vs. uncompressed). Compression middleware must emit distinct strong ETags per encoding or downgrade to a weak ETag (`W/"abc"`).

**Limits:** Routes already guarded by verified shared middleware emitting `no-store`/`private`, `no-store` alone (already barring shared and private caches), or endpoints with no shared cache in front do not need redundant per-route headers.

**Example:** A cookie-authenticated `/api/me` route behind a CDN ignoring `Cookie` sets `Cache-Control: max-age=60`, serving User A's profile to User B. Setting `Cache-Control: private, no-store` in auth middleware and `Vary: Accept-Encoding, Origin` on cacheable public routes closes both leaks.
