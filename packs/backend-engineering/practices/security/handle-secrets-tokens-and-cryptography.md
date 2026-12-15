---
id: backend-engineering.security.handle-secrets-tokens-and-cryptography
title: Handle Credentials, Signed Tokens, and Revocation Safely
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: storing passwords, API keys, or upstream OAuth tokens, generating security tokens or nonces, verifying JWTs or signed bearer tokens, configuring signing secrets, or implementing token revocation
anti_patterns:
  - id: backend-engineering.security.weak-credential-or-token-handling
    name: Mis-store credentials, trust unverified token algorithms, or fall back to hardcoded secrets
    description: One-way hashing upstream OAuth refresh tokens breaks re-presentation, while plaintext verifier keys, weak RNG, loose JWT algorithm/purpose checks, or hardcoded fallback secrets enable compromise.
    severity: warn
---

**Decision:** Match storage to whether this service **verifies** a secret or must **re-present** it upstream; pin JWT algorithms, profile-required claims, and token purpose; use OS CSPRNGs and fail closed on missing keys; and never confuse short TTLs with immediate revocation.
- **Verifier-only hashes vs. recoverable upstream credentials:** One-way hash (`SHA-256`/`HMAC-SHA256`) high-entropy API keys or refresh tokens **this service issues and verifies**. For **third-party OAuth access/refresh tokens or upstream API keys** that must be re-presented externally, use protected recoverable storage (KMS envelope encryption or OS credential store)—one-way hashing breaks refresh. Hash passwords with per-user salt + KDF (`Argon2id`/`scrypt`; legacy `bcrypt` noting its 72-byte cap; compliance `PBKDF2`), never bare `SHA-256`/`MD5`.
- **CSPRNGs, constant-time MACs & fail-closed keys:** Generate session IDs, API keys, reset tokens, OAuth `state`, and unpredictable nonces with OS CSPRNGs (`crypto.randomBytes`, `secrets`, `crypto/rand`, `OsRng`), never `Math.random()`/`math/rand` (strictly unique nonces use counters). Compare MACs/shared secrets in constant time (`timingSafeEqual`, `hmac.compare_digest`, `subtle.ConstantTimeCompare`). Fail startup on missing prod signing keys instead of falling back to `"dev-secret"`, and keep secrets out of URL query strings and logs.
- **Pin JWT `alg`, profile claims, purpose & revocation semantics:** Never trust unverified `decode()` or token-supplied `alg` (`alg: none`, RS256→HS256 confusion). Enforce claims required by the token profile (`exp`/`nbf`/`iss`/`aud` as required + validate present claims with skew) and isolate token purposes via distinct keys/`aud`/`typ`/purpose claims so reset or ID tokens cannot replay as access tokens. Short access-token TTLs only **limit exposure**—immediate revocation on logout/downgrade requires checking server-side session state, token version, or a denylist.

**Limits:** Non-security IDs (correlation IDs, jitter) need no CSPRNG; tightly scoped expiring presigned URLs are valid; internal single-purpose tokens with dedicated keys need not carry optional RFC 7519 claims outside their profile.

**Example:** SHA-256-hashing third-party OAuth `refresh_token`s breaks refresh, fallback `"dev-secret"` signs both reset and access JWTs, and deleting the refresh token leaves a 60-minute access JWT active. KMS encryption for upstream tokens, fail-closed keys, isolated JWT keys/purposes + pinned `alg`, and session-version checks fix all three.
