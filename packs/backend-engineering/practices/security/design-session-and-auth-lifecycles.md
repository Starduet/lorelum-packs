---
id: backend-engineering.security.design-session-and-auth-lifecycles
title: Design Safe Session Lifecycles, Token Rotation, CSRF, and Login Flows
stage: design
severity: warn
tech_stack: [backend]
applies_when: implementing login, logout, session cookies, OAuth/OIDC callbacks, refresh-token rotation, password-reset flows, MFA elevation, or CSRF defenses in a backend service
anti_patterns:
  - id: backend-engineering.security.session-fixation-or-missing-csrf
    name: Reuse pre-login session IDs, omit CSRF on cookie auth, or leak account existence in login/reset
    description: Keeping the same session ID across login enables session fixation, weak CSRF checks fail against cross-site or sibling-subdomain attacks, and unguarded refresh rotation breaks concurrent clients or widens theft windows.
    severity: warn
---

**Decision:** Match every authentication transition to its actual threat model—prevent session fixation and privilege-upgrade reuse, align cookie flags and cross-site defenses with real browser boundaries, guard OAuth/OIDC callbacks and refresh-token replay without mandating one rigid mechanism, and bound login/reset abuse.
- **Session fixation, elevation & cookie scope:** Never keep a pre-auth session ID across login (session fixation), and rotate/revoke on password change or role downgrade per policy (MFA elevation on one device requires rotating that session, not automatically logging out other trusted devices unless policy demands it). Set `HttpOnly` and `Secure` on auth cookies; prefer `SameSite=Lax`/`Strict` and `__Host-` when single-host, while allowing `SameSite=None; Secure` with explicit origin/CSRF controls when cross-site embeds or SSO legitimately require it.
- **Browser CSRF boundaries:** Do not perform unintended state mutations on `GET` (protocol-protected `GET` callbacks such as OAuth redirects are valid when bound to `state`/PKCE). On cookie-authenticated mutations, enforce controls matching the browser threat model: strict `Origin`/`Sec-Fetch-Site: same-origin` validation (note `same-site` does **not** block compromised sibling subdomains) and/or server-side synchronizer or `__Host-`/session-HMAC-bound tokens—unsigned double-submit cookies are bypassable by sibling-subdomain cookie tossing; do not mandate redundant double controls when a single strict browser boundary already meets the threat model.
- **Refresh replay & OAuth/OIDC separation (public vs. confidential clients):** Under RFC 9700 §4.14.2, authorization servers must protect **public-client** refresh tokens via sender-constraining (mTLS/DPoP) **or** single-use rotation with family reuse revocation (noting the trade-off between strict single-use requiring client serialization vs. brief grace windows widening replay); **confidential clients** authenticated and bound to their client credentials are already client-bound and need not be flagged when an upstream provider omits rotation/DPoP. Keep OAuth controls distinct: session-bound `state` (or transaction-bound PKCE where downgrade-protected) prevents **login CSRF**, PKCE (`code_verifier`) prevents **code interception**, and OIDC `nonce` prevents **ID-token replay** where applicable. Rate-limit login/OTP/reset by account + IP without trivial lockout DoS, and keep responses uniform where account enumeration matters.

**Limits:** Pure `Authorization: Bearer` APIs that never accept ambient cookies need no browser CSRF tokens; protocol-protected OAuth `GET` callbacks and valid `SameSite=None; Secure` SSO/embed flows are not defects when properly guarded; internal enterprise SSO may surface clearer directory errors per UX contract.

**Example:** Reusing a pre-login session cookie, relying on unsigned double-submit cookies across sibling subdomains, and skipping PKCE/`state` verification exposes fixation, CSRF, and code interception. Rotating the session ID on login, enforcing strict `Origin` or session-HMAC-bound CSRF tokens, and validating `state` + PKCE closes all three.
