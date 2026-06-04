# API Design

## Overview

Service contracts, REST, GraphQL, gRPC, versioning, pagination, sorting, filtering, idempotency, rate limiting, and authorization.

## Why This Folder Matters

APIs define the visible contract between clients and services. Weak APIs create retry bugs, data leaks, migration pain, and unclear ownership.

## Who Should Read This Section

Use this section when you need to design endpoints, service contracts, or client-visible state transitions.

## What to Know Before Starting

Understand basic HTTP and the difference between read and write operations.

## How to Study

1. Start with resource ownership and user actions before naming endpoints.
2. Write request and response examples for unsafe operations.
3. Add pagination, idempotency, auth, and error semantics explicitly.

## Interview Focus

- Design APIs from requirements, not from database tables.
- Use idempotency keys for retryable writes.
- Explain pagination, versioning, auth, and rate limits as part of the contract.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- The API makes invalid state transitions hard to request.
- Error responses are specific enough for clients to recover.
- The contract can evolve without breaking old clients.

## Practice Exercise

Design APIs for creating, confirming, listing, and canceling a booking. Include idempotency and pagination.

## Mermaid Map

```mermaid
flowchart LR
    N1[Resources]
    N2[Operations]
    N3[Validation]
    N4[Idempotency]
    N5[Auth]
    N6[Evolution]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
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

| File | Purpose |
|---|---|
| [API Design Basics](01-api-design-basics.md) | Foundational concept note |
| [REST API Design](02-rest-api-design.md) | Concept note |
| [GraphQL API Design](03-graphql-api-design.md) | Concept note |
| [gRPC API Design](04-grpc-api-design.md) | Concept note |
| [API Versioning](05-api-versioning.md) | Concept note |
| [Pagination Filtering Sorting](06-pagination-filtering-sorting.md) | Concept note |
| [Idempotency](07-idempotency.md) | Concept note |
| [Rate Limiting](08-rate-limiting.md) | Concept note |
| [Authentication and Authorization](09-authentication-and-authorization.md) | Concept note |
| [API Design Interview Patterns](10-api-design-interview-patterns.md) | Interview pattern review |

## What You Should Know After Finishing

- Produce clear endpoint shapes for HLD case studies.
- Discuss API correctness under retries and version changes.
- Separate public contracts from internal implementation details.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [API Design Basics](01-api-design-basics.md).

---
## Navigation

[⬅ Previous](../networking/README.md) | [🏠 Home](../README.md) | [➡ Next](01-api-design-basics.md)
