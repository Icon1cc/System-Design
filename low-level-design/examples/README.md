# Low-Level Design Examples

## Overview

Concrete LLD practice problems with entities, classes, relationships, APIs, sequence diagrams, and extension points.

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

1. [Parking Lot](01-parking-lot.md)
2. [Elevator System](02-elevator-system.md)
3. [Rate Limiter](03-rate-limiter.md)
4. [Notification System](04-notification-system.md)
5. [Splitwise](05-splitwise.md)
6. [Library Management](06-library-management.md)
7. [Cache Design](07-cache-design.md)
8. [Logging Framework](08-logging-framework.md)

## Files

- [Parking Lot](01-parking-lot.md)
- [Elevator System](02-elevator-system.md)
- [Rate Limiter](03-rate-limiter.md)
- [Notification System](04-notification-system.md)
- [Splitwise](05-splitwise.md)
- [Library Management](06-library-management.md)
- [Cache Design](07-cache-design.md)
- [Logging Framework](08-logging-framework.md)

## Back to Root

[Return to the root README](../../README.md)

---
## Navigation

[⬅ Previous](../README.md) | [🏠 Home](../../README.md) | [➡ Next](01-parking-lot.md)
