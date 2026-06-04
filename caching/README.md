# Caching

## Overview

Client, CDN, application, database, distributed caches, cache-aside, write policies, invalidation, eviction, and interview patterns.

## Why This Folder Matters

Caching improves latency and protects backends, but stale data can break correctness, privacy, and trust. This folder teaches when caching helps and when it is dangerous.

## Who Should Read This Section

Use this section when a read-heavy path is slow, expensive, or vulnerable to traffic spikes.

## What to Know Before Starting

Understand databases, HTTP basics, and the difference between source-of-truth and derived data.

## How to Study

1. Classify each cache by location, owner, key, value, TTL, and invalidation trigger.
2. Trace a cache hit, miss, stale read, and write invalidation.
3. Connect eviction and write policy to user impact.

## Interview Focus

- Add caching only after naming the bottleneck.
- Define stale-data tolerance and invalidation behavior.
- Explain hot keys, stampedes, and cache poisoning risk.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- The cache has a clear key, owner, TTL, and fallback path.
- Stale data behavior is acceptable for the workflow.
- The design handles misses, evictions, and backend overload.

## Practice Exercise

Add caching to a product detail page and then explain how price, inventory, and recommendations use different cache rules.

## Mermaid Map

```mermaid
flowchart LR
    N1[Bottleneck]
    N2[Key]
    N3[TTL]
    N4[Invalidation]
    N5[Eviction]
    N6[Fallback]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [What Is Caching](01-what-is-caching.md)
2. [Client Side Caching](02-client-side-caching.md)
3. [CDN Caching](03-cdn-caching.md)
4. [Application Caching](04-application-caching.md)
5. [Database Caching](05-database-caching.md)
6. [Cache Aside](06-cache-aside.md)
7. [Write Through Write Back Write Around](07-write-through-write-back-write-around.md)
8. [Cache Invalidation](08-cache-invalidation.md)
9. [Cache Eviction Policies](09-cache-eviction-policies.md)
10. [Distributed Caching](10-distributed-caching.md)
11. [Caching Interview Patterns](11-caching-interview-patterns.md)

## Files

| File | Purpose |
|---|---|
| [What Is Caching](01-what-is-caching.md) | Concept note |
| [Client Side Caching](02-client-side-caching.md) | Concept note |
| [CDN Caching](03-cdn-caching.md) | Concept note |
| [Application Caching](04-application-caching.md) | Concept note |
| [Database Caching](05-database-caching.md) | Concept note |
| [Cache Aside](06-cache-aside.md) | Concept note |
| [Write Through Write Back Write Around](07-write-through-write-back-write-around.md) | Concept note |
| [Cache Invalidation](08-cache-invalidation.md) | Concept note |
| [Cache Eviction Policies](09-cache-eviction-policies.md) | Concept note |
| [Distributed Caching](10-distributed-caching.md) | Concept note |
| [Caching Interview Patterns](11-caching-interview-patterns.md) | Interview pattern review |

## What You Should Know After Finishing

- Use caching as a targeted optimization.
- Avoid treating caches as durable state.
- Explain invalidation and failure behavior clearly.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [What Is Caching](01-what-is-caching.md).

---
## Navigation

[⬅ Previous](../databases/README.md) | [🏠 Home](../README.md) | [➡ Next](01-what-is-caching.md)
