# Network Performance

## Intuition

Network Performance is useful when you need to make a concrete design decision about latency, throughput, saturation, and measurement. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace search autocomplete with a strict p95 latency target and a slow dependency. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Network Performance focuses on the mechanism, guarantee, and operational tradeoff. Performance work starts with measurement. Optimize the bottleneck that affects the target percentile, not the easiest code path.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Latency dominates for small payloads; bandwidth dominates for large ones. Optimize accordingly.
- Reduce round trips: HTTP/2 multiplexing, request batching, server push (rarely useful), persistent connections.
- Compression: gzip/brotli for text (5-10x), zstd for binary (3-5x). Do not compress already-compressed formats (images, video).
- Content delivery: CDN edge POPs within ~50ms of users; origin can be one region. Match content to CDN shelf-life.
- TCP window scaling: high bandwidth-delay product (cross-continent) limits single-stream throughput unless window scales with BDP.
- DNS resolution adds latency on first connect; minimize distinct hostnames per page; warm DNS caches via connection pooling.
- Mobile: higher latency (~80ms vs ~5ms wired), lossy links (1-2% packet loss on 3G), aggressive TCP slow start. Prefer QUIC/HTTP3.

## Why It Matters

Performance matters because averages hide tail latency, and local optimizations can simply move bottlenecks to another dependency. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with search autocomplete with a strict p95 latency target and a slow dependency.
2. Identify where Network Performance changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Budget a search or feed request across service hops, cache lookups, database queries, network calls, and rendering. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Network Performance to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Network Performance to search autocomplete with a strict p95 latency target and a slow dependency. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> NetworkPerformance["Network Performance"]
    NetworkPerformance --> Data[Data and state]
    NetworkPerformance --> Scale[Scale behavior]
    NetworkPerformance --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Use a latency budget and p95 or p99 target.
- Find the bottleneck with measurement before optimizing.
- Watch saturation, queueing, fanout, and regression signals.

## Applied Review Checklist

- Can you define the user-visible latency or throughput target?
- Can you break the request into a latency budget?
- Can you identify p95, p99, and saturation risks?
- Can you verify an optimization without harming correctness?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](06-cache-performance.md) | [🏠 Home](../README.md) | [➡ Next](08-tail-latency.md)
