# Write Through Write Back Write Around

## Intuition

Write Through Write Back Write Around is useful when you need to make a concrete design decision about latency reduction, load reduction, and stale-data control. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a product detail page with price, inventory, recommendations, and reviews. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Write Through Write Back Write Around focuses on the mechanism, guarantee, and operational tradeoff. This topic belongs to caching. Focus on trading freshness and complexity for lower latency and lower backend load, then connect the mechanism to latency, correctness, reliability, security, and cost.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Write-through: write to cache and DB synchronously. Cache always consistent; write latency = max(cache, DB).
- Write-back (write-behind): write to cache, async flush to DB. Faster writes, but data loss on cache failure before flush.
- Write-around: write to DB only, do not touch cache; cache fills lazily on read. Avoids polluting cache with cold writes.
- Decision: write-through for correctness-sensitive data, write-back for high write throughput where some loss is tolerable, write-around for write-once-read-many.
- Combine with read patterns: cache-aside + write-through is the safe default; cache-aside + write-around for write-heavy with rare reads.
- Operational gotcha: write-back caches need durable storage backing or replication; otherwise a crash loses unflushed writes.

## Why It Matters

Caching matters because it can hide overload and correctness bugs unless keys, TTLs, invalidation, and fallback behavior are designed up front. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a product detail page with price, inventory, recommendations, and reviews.
2. Identify where Write Through Write Back Write Around changes the design.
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

Interviewers use Write Through Write Back Write Around to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Write Through Write Back Write Around to a product detail page with price, inventory, recommendations, and reviews. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> WriteThroughWriteBackWriteAround["Write Through Write Back Write Around"]
    WriteThroughWriteBackWriteAround --> Data[Data and state]
    WriteThroughWriteBackWriteAround --> Scale[Scale behavior]
    WriteThroughWriteBackWriteAround --> Failure[Failure handling]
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

[⬅ Previous](06-cache-aside.md) | [🏠 Home](../README.md) | [➡ Next](08-cache-invalidation.md)
