---
id: backend-engineering.ingress.parse-untrusted-inputs-and-configs
title: Parse Untrusted Inputs, Configs, Patch Intent, and Upstream Adapter Boundaries Safely
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: parsing external API payloads, PATCH updates, signed webhooks, environment variables, YAML/JSON/TOML configs, or deciding which caller parameters to allowlist versus forward to an upstream provider
anti_patterns:
  - id: backend-engineering.ingress.over-lock-or-blind-passthrough-or-altered-signed-input
    name: Swing between over-locking benign options and blindly forwarding policy-bearing inputs
    description: Freezing benign upstream options or hardcoded versions breaks forward compatibility, while blindly forwarding policy-bearing parameters or in-band flags—or altering signed webhook bytes before verification—breaks billing, entitlements, or integrity.
    severity: warn
---

**Decision:** Separate **policy-bearing inputs** from **benign extensible options** at ingress boundaries, validate untrusted configs/payloads against runtime schemas aligned with types, preserve exact signed webhook inputs before parsing alters them, and keep omitted, `null`, and falsy values distinct.
- **Policy-bearing fields vs. extensible passthrough (avoid both extremes):** Upstream providers validate syntax—they never enforce **your** pricing, entitlements, or tenant policy. Explicitly control or validate every field that affects **cost/tier/model version, quotas/multipliers, entitlements, tenant/identity, routing/callbacks, or safety**—including secondary input channels (query vs. JSON body overrides, SDK options vs. raw args, or in-band control flags inside free text that an upstream parser also honors). Conversely, do not hardcode point-in-time upstream versions or strict-reject benign non-privileged provider options (such as formatting or display flags) that carry no policy risk and should evolve without backend deploys.
- **Preserve exact signed webhook inputs before parsing:** Providers sign different canonical inputs (e.g., `timestamp + "." + rawBody` or URL + sorted form params) via HMACs or asymmetric keys. Never let body-parsing middleware, JSON re-serialization, or proxies alter signed inputs before verification; verify with the protocol's verifier (constant-time compare for MACs; library verify for public keys) plus freshness/replay checks before acting.
- **Fail closed on malformed configs & preserve omitted vs. empty vs. `null` vs. falsy:** Never rely on compile-time casts (`as Config`) or truthy fallbacks (`cfg.limit || DEFAULT` clobbering `0`/`false`/`""`). Reject missing, `null`, or wrong-typed rules/allowlists instead of falling through to match-all defaults. Distinguish **absent**, **empty string** (`?status=`), and **`null`** per API contract: on `PATCH`, RFC 7396 Merge Patch deletes **object members** set to `null` (while top-level `null` replaces the document and arrays replace wholesale), RFC 6902 separates `remove` from `null`, and custom APIs may forbid/reset—avoid deserializing sparse edits into zero-defaulted structs; watch YAML 1.1 `on`/`off`/`no` coercion.

**Limits:** Internal helpers behind one verified ingress boundary need no second schema pass; honor contracted empty/absent query parameters and provider SDKs that legitimately parse params before verifying URL+param signatures.

**Example:** An upstream gateway either hardcodes a rigid allowlist (rejecting every benign new vendor display option until a backend deploy) or drops filtering so callers override a server-enforced tier via a query parameter or inline vendor flag. Controlling policy-bearing fields across every channel while passing benign options forward avoids both extremes.
