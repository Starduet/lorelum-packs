---
id: backend-engineering.http.preserve-protocol-and-proxy-contracts
title: Preserve HTTP Framing, Encoding, and Proxy Forwarding Contracts Across Hops
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: implementing or modifying a server-side HTTP reverse proxy, API gateway, BFF, fetch-to-response forwarder, HTTP/1.1-to-HTTP/2 bridge, or streaming HTTP relay
anti_patterns:
  - id: backend-engineering.http.blind-header-and-framing-forwarding
    name: Forward hop-by-hop headers or mismatched framing metadata blindly
    description: Copying raw upstream headers across HTTP hops or after client decompression breaks HTTP/2 framing, produces Content-Length mismatches, corrupts Set-Cookie headers, or leaks upstream streams.
    severity: warn
---

**Decision:** Treat HTTP forwarding as protocol translation, not raw header copying—strip unnegotiated hop-by-hop headers, align framing/encoding with actual transmitted bytes and status-code rules, obey HTTP/2 rules, and propagate stream disconnects.
- **Strip hop-by-hop headers unless negotiated:** Remove `Connection`, `Keep-Alive`, `Proxy-Connection`, `Transfer-Encoding`, `Upgrade`, and **every header named inside `Connection`** unless explicitly negotiated (e.g., WebSocket `Upgrade` or HTTP/2 request `TE: trailers`). Keep `Trailer`/trailers when genuinely forwarded (HTTP/2 allows trailers).
- **Align framing/encoding to the exact client API & status code:** Drop/recompute `Content-Encoding` and `Content-Length` whenever the body was decoded or rewritten. Check the **specific API**, not just library name: `fetch()` and `httpx.iter_bytes()` decode while retaining original headers, while low-level `undici`/`httpx.iter_raw()` keep raw bytes, and Go `http.Transport` strips them only when it auto-added `Accept-Encoding: gzip` (non-`HEAD`, no `Range`, `DisableCompression == false`). Honor RFC 9110/9112: `HEAD`/`304` may carry `GET`/`200` `Content-Length` with no body; `1xx`/`204`/successful `CONNECT` forbid `Content-Length` and `Transfer-Encoding`; never send both on HTTP/1.1.
- **HTTP/2, `Set-Cookie`, edge headers & stream cleanup:** HTTP/2 forbids connection-specific headers (`TE` allowed only as `TE: trailers` in requests) and requires lowercase names. Forward multiple `Set-Cookie` entries separately (never comma-joined). Strip untrusted client `X-Forwarded-*`/`Forwarded` at ingress edges, and propagate client disconnects to close upstream streams.

**Limits:** Raw pass-through proxies forwarding compressed bytes untouched may preserve `Content-Encoding`/`Content-Length`; internal hops behind a verified edge proxy need not re-strip `X-Forwarded-*`.

**Example:** A BFF reads a gzipped upstream via `fetch()` and copies all headers (including `Content-Encoding: gzip` and `Connection: keep-alive`) onto an HTTP/2 reply, breaking framing and JSON decoding. Stripping hop-by-hop headers, dropping stale encoding/length headers, and preserving separate `Set-Cookie` headers fixes it.
