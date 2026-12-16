---
id: backend-engineering.security.guard-outbound-requests-and-redirects
title: Validate Outbound URL Targets and Redirects Against SSRF
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: making server-side HTTP or network requests to user-supplied or externally provided URLs such as webhooks, link previews, OAuth metadata, file imports, or plugin endpoints
anti_patterns:
  - id: backend-engineering.security.hostname-check-ssrf-bypass
    name: Validate only the initial URL string before fetching
    description: Checking hostname strings or resolving DNS once before calling an HTTP client with auto-redirects allows SSRF into internal networks or metadata services via redirects, IPv6-mapped addresses, or DNS rebinding.
    severity: warn
---

**Decision:** Whenever an outbound request target can be influenced by untrusted input—or an allowed URL can redirect or traverse proxies into unintended networks—enforce destination policy **at the actual egress enforcement boundary on every hop**, never via a single pre-flight URL string check.
- **Enforce scheme, canonical IP & anti-rebinding at dial/egress time:** Allow only explicit contracted schemes (`https`, or `http`/`https` if required) and permitted ports per policy (avoid assuming only `80`/`443` when non-standard ports are contracted). Normalize IPs (unmapping `::ffff:169.254.169.254`, rejecting octal/decimal/hex tricks) and block disallowed ranges for public fetchers (loopback, link-local/metadata `169.254.0.0/16`/`fe80::/10`, CGNAT `100.64.0.0/10`, private/ULA, unspecified/multicast/reserved; for NAT64/DNS64 deployments such as IPv6-only subnets, evaluate the decoded IPv4 destination rather than blindly blocking `64:ff9b::/96`, rejecting NAT64 prefixes when unused or unverifiable). Enforce via a dial-time check/pinning hook covering **both** DNS-resolved IPs and IP literals—e.g., Go `net.Dialer.Control`, or an `undici` custom `connect`/`buildConnector` wrapper (note Node.js `net.connect` skips custom `lookup` completely for IP literals!) preserving hostname for TLS SNI/`Host`, **or** a verified central egress proxy (note local DNS checks alone are bypassed if traffic exits through an upstream HTTP proxy that resolves hostnames itself).
- **Re-validate every redirect & bound transfers:** Even operator-configured URLs can redirect into internal networks if auto-redirects are enabled blindly. Disable auto-redirects or re-apply scheme, destination, and hop-count policy on every `3xx` hop, stripping `Authorization`/`Cookie` cross-origin, with explicit timeouts and max response bytes.

**Limits:** Verified central egress proxies that enforce destination/IP policy for all outbound traffic need not duplicate dial hooks at every call site; allowlisted enterprise private integrations and LAN-targeted self-hosted tools do not need public-only IP blocking.

**Example:** Validating `url.hostname` once via `dns.lookup()` before calling `fetch()` with default redirects lets a webhook target pass DNS checks and `302` to `http://169.254.169.254/latest/meta-data/`, or rebind DNS between lookup and dial. Pinning validated IPs at dial time (or routing through a policy egress proxy) and re-checking every redirect hop closes both bypasses.
