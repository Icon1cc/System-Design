# Caching

## Overview

Client, CDN, application, database, distributed cache, invalidation, eviction, and cache interview patterns.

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

## Beginner Progression

- Study caching as a correctness tradeoff: faster reads in exchange for invalidation and stale-data risk.
- For each cache, define key, value, TTL, owner, invalidation event, and stale behavior.
- Practice explaining why some data should not be cached.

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

- [What Is Caching](01-what-is-caching.md)
- [Client Side Caching](02-client-side-caching.md)
- [CDN Caching](03-cdn-caching.md)
- [Application Caching](04-application-caching.md)
- [Database Caching](05-database-caching.md)
- [Cache Aside](06-cache-aside.md)
- [Write Through Write Back Write Around](07-write-through-write-back-write-around.md)
- [Cache Invalidation](08-cache-invalidation.md)
- [Cache Eviction Policies](09-cache-eviction-policies.md)
- [Distributed Caching](10-distributed-caching.md)
- [Caching Interview Patterns](11-caching-interview-patterns.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../databases/README.md) | [🏠 Home](../README.md) | [➡ Next](01-what-is-caching.md)
