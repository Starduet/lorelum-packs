---
id: backend-engineering.architecture.choose-simplest-sufficient-topology
title: Start with a Modular Monolith and Justify Every Distributed Boundary
stage: design
severity: warn
tech_stack: [backend]
applies_when: deciding whether to split a backend into microservices, introduce a message broker or distributed cache, or keep modules inside one deployable service and database
anti_patterns:
  - id: backend-engineering.architecture.premature-distributed-split
    name: Split services or add brokers without a concrete scaling, isolation, or ownership bottleneck
    description: Introducing network hops, extra databases, or message brokers prematurely turns local transactions and refactors into distributed failure modes without solving an established constraint.
    severity: warn
---

**Decision:** Choose service and datastore boundaries by **data ownership, independent fault/security domains, deployment cadence, and irreversible coupling cost**—keeping tightly coupled transactions in one deployable unit and database until a concrete isolation, scaling, or organizational driver pays for the network boundary.
- **Enforce module and data ownership in-process before splitting over the network:** Define explicit module interfaces and table ownership inside one codebase so domains do not mutate each other's private tables. Splitting a tangled codebase into microservices turns in-process coupling into a distributed monolith with partial failures, contract versioning, and cross-service sagas.
- **Weigh new infrastructure against both existing stores and existing org platforms:** Do not spin up an unoperated broker or search cluster from scratch when the primary relational DB (e.g., transactional outbox, `SKIP LOCKED` queue, built-in FTS) suffices—equally, if the organization already runs a managed message bus, cache, or search platform with mature tooling, reusing that paved road can be cheaper than reinventing it inside Postgres.
- **Count the full ongoing tax of every new boundary:** Every added service hop or independent datastore introduces wire schema evolution, retry/idempotency contracts, cross-boundary auth, distributed tracing, and recovery workflows—verify the isolation or scaling benefit outweighs that permanent cost.

**Limits:** Hard fault/security boundaries (untrusted code execution, compliance/PCI zones), distinct runtime/hardware needs (GPU/Python ML workers beside a Go/Node API), and independent bursty workloads legitimately justify separate services from day one.

**Example:** Splitting signup, workspace creation, and initial billing setup into three services with separate databases when they share one transactional invariant turns atomic onboarding into a brittle saga. Keeping shared-invariant modules in one deployable with clear ownership—while isolating untrusted media/plugin execution into its own worker service—puts boundaries where isolation actually pays off.
