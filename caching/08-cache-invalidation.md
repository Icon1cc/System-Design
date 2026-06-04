# Cache Invalidation

## Intuition

Cache Invalidation is useful when you need to make a concrete design decision about latency reduction, load reduction, and stale-data control. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a product detail page with price, inventory, recommendations, and reviews. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Cache Invalidation focuses on the mechanism, guarantee, and operational tradeoff. A cache stores a faster copy of data. It must define ownership, TTL, invalidation, and what stale data means to users. Invalidation removes or updates stale cache entries. It is one of the hardest parts of caching because writes and reads race.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- "There are only two hard things in computer science: cache invalidation and naming things." - Phil Karlton.
- Strategies, simplest to most precise: TTL expiry, write-time invalidation, version tag (key includes version), purge-by-tag (CDN-style).
- Pub-sub invalidation: writer publishes invalidation event, all cache nodes subscribe and evict. Eventual; small lag window.
- Race conditions: read fetches stale, writer updates DB and publishes invalidation, read fills cache with stale value. Mitigate with version/timestamp on cache entries.
- Negative cache invalidation: if you cache "not found", what invalidates it when the entity is created? Often a short TTL is the only practical answer.
- Multi-region invalidation is its own problem: replication lag means an invalidation hits one region first; reads in another can briefly see stale data.

## Why It Matters

Caching matters because it can hide overload and correctness bugs unless keys, TTLs, invalidation, and fallback behavior are designed up front. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a product detail page with price, inventory, recommendations, and reviews.
2. Identify where Cache Invalidation changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Add a cache to a product page or feed read, then define the key, TTL, invalidation event, cold-start behavior, and stale-data risk. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Cache Invalidation to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Cache Invalidation to a product detail page with price, inventory, recommendations, and reviews. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> CacheInvalidation["Cache Invalidation"]
    CacheInvalidation --> Data[Data and state]
    CacheInvalidation --> Scale[Scale behavior]
    CacheInvalidation --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- State what stale data means to the user.
- Define key shape, TTL, invalidation, and cache-miss behavior.
- Watch hit rate, backend saturation, and hot-key distribution.

## Applied Review Checklist

- Can you define cache key, value, TTL, owner, and invalidation trigger?
- Can you state exactly what stale data means to the user?
- Can you handle misses, stampedes, hot keys, and backend overload?
- Can you explain why this cache is safer than a simpler database read?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](07-write-through-write-back-write-around.md) | [🏠 Home](../README.md) | [➡ Next](09-cache-eviction-policies.md)
