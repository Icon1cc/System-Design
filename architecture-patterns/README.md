# Architecture Patterns

## Overview

Monoliths, microservices, service-oriented architecture, serverless, CQRS, event sourcing, migration, and ADRs.

## Why This Folder Matters

This folder turns broad system design knowledge into concrete decisions. Study it by connecting each topic to a user workflow, a source of truth, a scaling limit, a failure mode, and an operational signal.

## How to Study

1. Read the files in numeric order.
2. Explain each topic out loud without looking at the notes.
3. Draw the main data flow or decision flow.
4. Complete the mini exercise in each file.
5. Revisit the common mistakes before practicing case studies or mocks.

## Interview Focus

- Start from requirements before naming components.
- Name the source of truth and any derived state.
- Explain latency, consistency, durability, cost, and operational tradeoffs.
- Cover failure handling, security, and observability.
- Close with the first bottleneck and the metric that would reveal it.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Tie the topic to a concrete workflow before memorizing terms.
- Explain ownership, tradeoff, failure behavior, and operational signal.
- Use the mini exercises and common mistakes to pressure-test understanding.

## Practice Exercise

Pick one file from this folder and summarize it in five minutes. Include intuition, mechanism, why it matters, one example, one interview tradeoff, one common mistake, and one follow-up question.

## Mermaid Map

```mermaid
flowchart LR
    Read[Read in order] --> Explain[Explain out loud]
    Explain --> Draw[Draw the flow]
    Draw --> Exercise[Do the mini exercise]
    Exercise --> Review[Review mistakes]
    Review --> Practice[Use in cases or mocks]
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

- [Monoliths](01-monoliths.md)
- [Modular Monoliths](02-modular-monoliths.md)
- [Microservices](03-microservices.md)
- [Service Oriented Architecture](04-service-oriented-architecture.md)
- [Event Driven Architecture](05-event-driven-architecture.md)
- [Serverless](06-serverless.md)
- [CQRS](07-cqrs.md)
- [Event Sourcing](08-event-sourcing.md)
- [Strangler Fig Pattern](09-strangler-fig-pattern.md)
- [Architecture Decision Records](10-architecture-decision-records.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../storage-systems/README.md) | [🏠 Home](../README.md) | [➡ Next](01-monoliths.md)
