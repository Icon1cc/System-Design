# Architecture Patterns

## Overview

Monoliths, modular monoliths, microservices, service-oriented architecture, event-driven systems, serverless, CQRS, event sourcing, strangler migration, and ADRs.

## Why This Folder Matters

Architecture patterns are tradeoff bundles. They affect team ownership, deployability, coupling, data consistency, observability, and cost.

## Who Should Read This Section

Use this section when choosing or explaining the shape of a service architecture.

## What to Know Before Starting

Understand APIs, databases, messaging, and reliability basics.

## How to Study

1. For each pattern, identify the problem it solves and the new coordination cost it creates.
2. Compare patterns with the same product workflow.
3. Practice migration reasoning, especially when moving from monolith to services.

## Interview Focus

- Avoid treating microservices as a default answer.
- Explain ownership, coupling, deployability, and data consistency.
- Use ADR-style reasoning for tradeoffs.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- The chosen pattern matches team and product constraints.
- The data ownership model is clear.
- Operational complexity is acknowledged.

## Practice Exercise

Take a small marketplace app and explain when it should remain a modular monolith and when a service split becomes justified.

## Mermaid Map

```mermaid
flowchart LR
    N1[Problem]
    N2[Ownership]
    N3[Coupling]
    N4[Data]
    N5[Operations]
    N6[Migration]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [Monoliths](01-monoliths.md)
2. [Modular Monoliths](02-modular-monoliths.md)
3. [Microservices](03-microservices.md)
4. [Service Oriented Architecture](04-service-oriented-architecture.md)
5. [Event Driven Architecture](05-event-driven-architecture.md)
6. [Serverless](06-serverless.md)
7. [CQRS](07-cqrs.md)
8. [Event Sourcing](08-event-sourcing.md)
9. [Strangler Fig Pattern](09-strangler-fig-pattern.md)
10. [Architecture Decision Records](10-architecture-decision-records.md)

## Files

| File | Purpose |
|---|---|
| [Monoliths](01-monoliths.md) | Concept note |
| [Modular Monoliths](02-modular-monoliths.md) | Concept note |
| [Microservices](03-microservices.md) | Concept note |
| [Service Oriented Architecture](04-service-oriented-architecture.md) | Concept note |
| [Event Driven Architecture](05-event-driven-architecture.md) | Concept note |
| [Serverless](06-serverless.md) | Concept note |
| [CQRS](07-cqrs.md) | Concept note |
| [Event Sourcing](08-event-sourcing.md) | Concept note |
| [Strangler Fig Pattern](09-strangler-fig-pattern.md) | Concept note |
| [Architecture Decision Records](10-architecture-decision-records.md) | Concept note |

## What You Should Know After Finishing

- Compare architecture shapes pragmatically.
- Explain migration paths and tradeoffs.
- Use patterns as tools, not labels.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [Monoliths](01-monoliths.md).

---
## Navigation

[⬅ Previous](../storage-systems/README.md) | [🏠 Home](../README.md) | [➡ Next](01-monoliths.md)
