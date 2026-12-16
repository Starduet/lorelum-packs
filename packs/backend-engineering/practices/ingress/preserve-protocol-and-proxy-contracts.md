---
id: backend-engineering.ingress.preserve-protocol-and-proxy-contracts
title: Preserve HTTP Framing, Encoding, and Proxy Forwarding Contracts Across Hops
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: implementing or modifying a server-side HTTP reverse proxy, API gateway, BFF, fetch-to-response forwarder, HTTP/1.1-to-HTTP/2 bridge, or streaming HTTP relay
anti_patterns:
  - id: backend-engineering.ingress.blind-header-and-framing-forwarding
    name: Forward hop-by-hop headers or mismatched framing metadata blindly
    description: Copying raw upstream headers across HTTP hops or after client decompression breaks HTTP/2 framing, produces Content-Length mismatches, corrupts Set-Cookie headers, or leaks upstream streams.
    severity: warn
---

**Decision:** Treat HTTP proxying as explicit **inbound-to-outbound protocol translation**, never raw header copying—translate hop-by-hop fields per HTTP version, align framing and representation metadata after any body transform, and propagate stream teardown.
- **Hop-by-hop & HTTP/1.1 ↔ HTTP/2 translation:** Strip hop-by-hop headers (`Connection`, `Keep-Alive`, `Proxy-Connection`, `Transfer-Encoding`, `Upgrade`, HTTP/1.1 `TE`—distinct from `Transfer-Encoding`—and **every header named inside `Connection`**) unless explicitly negotiated on that hop (e.g., HTTP/1.1 WebSocket `Upgrade` vs. HTTP/2 Extended `CONNECT` RFC 8441; HTTP/2 permits request `TE: trailers` and response trailers, and requires lowercase header names). Forward multiple `Set-Cookie` headers separately (never comma-joined), strip untrusted client `X-Forwarded-*`/`Forwarded` at ingress edges, and propagate client disconnects to abort/close upstream streams.
- **Framing, decompression & post-transform representation metadata:** Drop or recompute `Content-Encoding`, `Content-Length`, strong `ETag`s, and content digests whenever a proxy decodes or transforms bytes. For `206 Partial Content`, never merely strip `Content-Range` while keeping `206` (violates RFC 9110 §15.3.7.1)—either pass range bytes through untransformed, recompute valid offsets for the transformed representation, or fetch/serve the full representation (`200`) / reject the transform. Check the **specific client API** (`fetch()`/`httpx.iter_bytes()` decode while keeping original headers; low-level `undici`/`httpx.iter_raw()` keep raw bytes; Go `http.Transport` strips `Content-Encoding`/`Content-Length`—not strong `ETag`/digests—only when it auto-added `Accept-Encoding: gzip`). Honor RFC 9110/9112: `HEAD`/`304` may carry `GET`/`200` `Content-Length` with no body; `1xx`/`204`/successful `CONNECT` forbid `Content-Length`/`Transfer-Encoding`; never emit both on HTTP/1.1.

**Limits:** Raw pass-through proxies forwarding untouched compressed bytes may preserve `Content-Encoding`, `Content-Length`, and strong `ETag`; internal hops behind a verified edge proxy need not re-strip `X-Forwarded-*`.

**Example:** A Node BFF forwards `fetch()` headers verbatim from an HTTP/1.1 gzipped upstream to an HTTP/2 client: `Connection: keep-alive` triggers an HTTP/2 protocol error, and decoded bytes paired with upstream `Content-Encoding: gzip`, `Content-Length`, and strong `ETag` corrupt the client. Stripping hop-by-hop headers per version and dropping/recomputing framing and validator metadata on decoded streams fixes both.
