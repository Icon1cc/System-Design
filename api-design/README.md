# API Design

## Overview

Service contracts, REST, GraphQL, gRPC, versioning, pagination, idempotency, rate limits, and auth.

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

1. [API Design Basics](01-api-design-basics.md)
2. [REST API Design](02-rest-api-design.md)
3. [GraphQL API Design](03-graphql-api-design.md)
4. [gRPC API Design](04-grpc-api-design.md)
5. [API Versioning](05-api-versioning.md)
6. [Pagination Filtering Sorting](06-pagination-filtering-sorting.md)
7. [Idempotency](07-idempotency.md)
8. [Rate Limiting](08-rate-limiting.md)
9. [Authentication and Authorization](09-authentication-and-authorization.md)
10. [API Design Interview Patterns](10-api-design-interview-patterns.md)

## Files

- [API Design Basics](01-api-design-basics.md)
- [REST API Design](02-rest-api-design.md)
- [GraphQL API Design](03-graphql-api-design.md)
- [gRPC API Design](04-grpc-api-design.md)
- [API Versioning](05-api-versioning.md)
- [Pagination Filtering Sorting](06-pagination-filtering-sorting.md)
- [Idempotency](07-idempotency.md)
- [Rate Limiting](08-rate-limiting.md)
- [Authentication and Authorization](09-authentication-and-authorization.md)
- [API Design Interview Patterns](10-api-design-interview-patterns.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../networking/README.md) | [🏠 Home](../README.md) | [➡ Next](01-api-design-basics.md)
