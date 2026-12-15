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

**Decision:** Whenever a backend fetches an untrusted or caller-influenced URL, enforce allowed schemes, destination IP/port policy, and redirect rules **at connection time on every hop**, never via initial URL string checks alone.
- **Allowlist schemes & canonical IPs per egress policy:** Allow only explicit schemes (`https`, or `http`/`https` if contracted)—reject `file://`, `gopher://`, `ftp://`. Normalize IP encodings (unmapping IPv4-mapped IPv6 like `::ffff:169.254.169.254`, rejecting octal/decimal/hex forms) and block destinations disallowed by egress policy (for public-internet fetchers: loopback, link-local/cloud metadata `169.254.0.0/16`/`fe80::/10`, private/ULA, unspecified/multicast/reserved, and NAT64 `64:ff9b::/96` unless via an egress policy proxy).
- **Pin DNS to the dialed connection (anti-rebinding):** Resolving DNS once in app code then calling a standard client allows DNS rebinding. Validate or pin the resolved IP inside a custom dialer/lookup hook (Go `net.Dialer.Control`, Node `undici` custom `lookup`/agent, or a policy-enforcing egress proxy) while preserving hostname for TLS SNI and `Host`.
- **Re-validate redirects & bound resources:** Disable auto-redirects or re-run scheme + IP validation on every `3xx` hop with a low hop cap, stripping `Authorization`/`Cookie` cross-origin. Enforce allowed ports (`80`/`443`), tight timeouts, and a hard max response byte cap.

**Limits:** Hardcoded/operator-configured static URLs, enterprise networks with explicit private/NAT64/proxy allowlists, and self-hosted tools designed to reach operator-chosen LAN hosts do not need blanket public-only IP blocking.

**Example:** A webhook tester checks `!url.hostname.includes("localhost")` then calls `fetch(url)` with redirects on; `302 -> http://169.254.169.254/latest/meta-data/` and `http://[::ffff:127.0.0.1]/admin` both bypass it. Dial-time IP validation (or egress proxy) + per-hop redirect checks close all bypasses.
