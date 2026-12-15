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

**Decision:** Match storage to whether this service **verifies** a secret or must **re-present** it upstream; pin JWT algorithms, issuer/key binding, profile-required claims, and token purpose; manage RNG/nonce uniqueness safely; fail closed on missing keys; and never confuse short TTLs with immediate revocation.
- **Verifier-only hashes vs. recoverable upstream credentials:** One-way hash (`SHA-256`/`HMAC-SHA256`) lookup-verifiable high-entropy API keys or opaque refresh tokens **this service issues and verifies**. For **third-party OAuth access/refresh tokens or upstream API keys** that must be re-presented externally, use protected recoverable storage (KMS envelope encryption or OS credential store)—one-way hashing breaks refresh. Hash passwords with per-user salt + KDF (`Argon2id`/`scrypt`; legacy `bcrypt` noting its 72-byte cap; compliance `PBKDF2`), never bare `SHA-256`/`MD5`.
- **CSPRNGs, nonce uniqueness, constant-time MACs & fail-closed keys:** Generate session IDs, API keys, reset tokens, OAuth `state`, and unpredictable nonces with OS CSPRNGs (`crypto.randomBytes`, `secrets`, `crypto/rand`, `OsRng`), never `Math.random()`/`math/rand`. Where a cipher requires **strict nonce uniqueness** (e.g., AES-GCM/ChaCha20-Poly1305), counters are safe **only** when uniqueness holds across the entire key scope, concurrent workers, restarts, and rollbacks (otherwise use key derivation/KMS or nonce-misuse-resistant schemes). Compare MACs/shared secrets in constant time (`timingSafeEqual`, `hmac.compare_digest`, `subtle.ConstantTimeCompare`), fail startup on missing prod signing keys instead of falling back to `"dev-secret"`, and keep secrets out of URLs and logs.
- **Pin JWT `alg`, key-ring rotation, scoped M2M keys & revocation semantics:** Never trust unverified `decode()` or token-supplied `alg` (`alg: none`, RS256→HS256 confusion). Bind `kid` lookup strictly to a trusted issuer, expected `alg`, token purpose, and explicit keyset—retaining verification keys for the **entire active lifetime** of issued tokens (not merely two hardcoded slots when rotation overlaps) and rate-limiting unknown-`kid` JWKS refreshes against IdP DoS. Enforce profile-required claims (`exp`/`nbf`/`iss`/`aud`) and isolate token purposes (`aud`/`typ`/distinct keys). Use identifiable prefixes, least-privilege scopes, and overlapping rotation for M2M keys. Short JWT TTLs only **limit exposure**—immediate revocation requires checking server-side session state, token version, or a denylist.

**Limits:** Non-security IDs (correlation IDs, jitter) need no CSPRNG; tightly scoped expiring presigned URLs are valid; internal single-purpose tokens with dedicated keys need not carry optional RFC 7519 claims outside their profile.

**Example:** SHA-256-hashing third-party OAuth `refresh_token`s breaks refresh, fallback `"dev-secret"` signs both reset and access JWTs, and trusting `kid` across issuers or dropping a still-valid signing key breaks auth. KMS encryption for upstream tokens, fail-closed issuer/purpose-bound keysets retained through token lifetime, and session-version checks fix all three.
