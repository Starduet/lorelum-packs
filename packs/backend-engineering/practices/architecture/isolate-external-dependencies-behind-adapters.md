---
id: backend-engineering.architecture.isolate-external-dependencies-behind-adapters
title: Isolate Third-Party SDKs and External APIs Behind Narrow Domain Adapters
stage: design
severity: warn
tech_stack: [backend]
applies_when: integrating a third-party vendor SDK, payment gateway, email/SMS provider, cloud service, or external HTTP API into backend domain logic
anti_patterns:
  - id: backend-engineering.architecture.leak-vendor-sdk-across-domain
    name: Let third-party SDK types, error shapes, and quirks permeate core business code
    description: Calling vendor SDKs directly from handlers and domain services scatters vendor-specific models, error codes, and retry rules across the codebase, making vendor upgrades, fallbacks, and testing fragile.
    severity: warn
---

**Decision:** Add an anti-corruption adapter around a third-party SDK or external API when its types, errors, or semantics would otherwise spread across multiple domain modules, need multi-provider portability, or require centralized policy/error normalization—not as ceremonial boilerplate around a single confined integration.
- **Confine vendor models & translate errors when multiple callers depend on the capability:** When several handlers or workflows need payments, messaging, storage, or AI providers, map vendor responses into small domain types and normalize vendor exceptions (rate-limited, transient unavailable, invalid input, permanently rejected) at one boundary so core business logic never branches on raw SDK error classes across the codebase.
- **Keep the adapter behavior-oriented & preserve portability where needed:** Expose the few operations the domain needs (`chargeCustomer`, `sendVerificationMessage`) instead of mirroring 50 vendor methods, giving one place to enforce deadlines, redaction, telemetry, and policy-bearing parameter controls. Store internal IDs alongside `(provider, external_id)` when provider migration or multi-provider routing is plausible.

**Limits:** Core DB drivers/ORMs, thin single-platform CLIs, and deeply vendor-specific workflows (e.g., Stripe Checkout/Tax) already cleanly confined inside one dedicated module do not need an abstract wrapper interface added just for indirection.

**Example:** Twelve routes import a payment SDK directly, branch on raw SDK exceptions inline, and pass vendor objects into domain services; upgrading the SDK major version touches the whole app. Confining the SDK inside one narrow adapter module localizes upgrades and error mapping, whereas a single-module vendor webhook processor can call the SDK directly inside that module.
