# High-Level Design

## Overview

Requirements, estimation, APIs, data modeling, components, scaling, failure, observability, security, cost, and presentation.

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

- Every HLD answer should tie components to requirements and estimates.
- State read path, write path, async path, source of truth, derived stores, and first bottleneck.
- Include failure, security, observability, cost, and tradeoff before the final summary.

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

1. [HLD Overview](01-hld-overview.md)
2. [Requirements Functional Non Functional](02-requirements-functional-non-functional.md)
3. [Capacity Estimation](03-capacity-estimation.md)
4. [API Contracts](04-api-contracts.md)
5. [Data Modeling](05-data-modeling.md)
6. [Component Design](06-component-design.md)
7. [Scaling Strategy](07-scaling-strategy.md)
8. [Failure Handling](08-failure-handling.md)
9. [Observability Plan](09-observability-plan.md)
10. [Security Plan](10-security-plan.md)
11. [Cost Tradeoffs](11-cost-tradeoffs.md)
12. [How to Present HLD in Interviews](12-how-to-present-hld-in-interviews.md)

## Files

- [HLD Overview](01-hld-overview.md)
- [Requirements Functional Non Functional](02-requirements-functional-non-functional.md)
- [Capacity Estimation](03-capacity-estimation.md)
- [API Contracts](04-api-contracts.md)
- [Data Modeling](05-data-modeling.md)
- [Component Design](06-component-design.md)
- [Scaling Strategy](07-scaling-strategy.md)
- [Failure Handling](08-failure-handling.md)
- [Observability Plan](09-observability-plan.md)
- [Security Plan](10-security-plan.md)
- [Cost Tradeoffs](11-cost-tradeoffs.md)
- [How to Present HLD in Interviews](12-how-to-present-hld-in-interviews.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../cloud-infrastructure/README.md) | [🏠 Home](../README.md) | [➡ Next](01-hld-overview.md)
