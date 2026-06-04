# High-Level Design

## Overview

Requirements, capacity estimation, API contracts, data modeling, component design, scaling, failure handling, observability, security, cost, and interview presentation.

## Why This Folder Matters

HLD is where separate topics become a coherent architecture. Strong HLD answers show requirements, estimates, APIs, data, components, operations, and tradeoffs in one story.

## Who Should Read This Section

Use this section when practicing end-to-end interview answers or production architecture reviews.

## What to Know Before Starting

Complete fundamentals, networking, API design, databases, caching, scalability, reliability, and observability first.

## How to Study

1. Use the HLD flow for every case study: requirements, estimates, APIs, data, architecture, deep dive, tradeoffs.
2. Practice drawing read, write, async, and failure paths.
3. Close each design with the first bottleneck and one accepted tradeoff.

## Interview Focus

- Drive the interview with structure and explicit assumptions.
- Use capacity estimates only when they affect the design.
- Explain scaling, failure, security, observability, and cost.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Every component maps to a requirement.
- The source of truth and derived stores are named.
- The answer includes a deep dive and tradeoff summary.

## Practice Exercise

Redo one case study using the HLD template and record a five-minute architecture explanation.

## Mermaid Map

```mermaid
flowchart LR
    N1[Requirements]
    N2[Estimates]
    N3[APIs]
    N4[Data]
    N5[Architecture]
    N6[Tradeoffs]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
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

| File | Purpose |
|---|---|
| [HLD Overview](01-hld-overview.md) | Foundational concept note |
| [Requirements Functional Non Functional](02-requirements-functional-non-functional.md) | Concept note |
| [Capacity Estimation](03-capacity-estimation.md) | Concept note |
| [API Contracts](04-api-contracts.md) | Concept note |
| [Data Modeling](05-data-modeling.md) | Concept note |
| [Component Design](06-component-design.md) | Concept note |
| [Scaling Strategy](07-scaling-strategy.md) | Concept note |
| [Failure Handling](08-failure-handling.md) | Concept note |
| [Observability Plan](09-observability-plan.md) | Concept note |
| [Security Plan](10-security-plan.md) | Concept note |
| [Cost Tradeoffs](11-cost-tradeoffs.md) | Concept note |
| [How to Present HLD in Interviews](12-how-to-present-hld-in-interviews.md) | Concept note |

## What You Should Know After Finishing

- Present complete system designs under time pressure.
- Link architecture choices to product requirements.
- Handle follow-up questions with clear tradeoffs.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [HLD Overview](01-hld-overview.md).

---
## Navigation

[⬅ Previous](../cloud-infrastructure/README.md) | [🏠 Home](../README.md) | [➡ Next](01-hld-overview.md)
