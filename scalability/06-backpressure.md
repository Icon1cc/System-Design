# Backpressure

## Intuition

Backpressure is useful when you need to make a concrete design decision about growth, overload, partitioning, and capacity planning. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a flash-sale launch with read spikes, write contention, and tenant skew. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Backpressure focuses on the mechanism, guarantee, and operational tradeoff. Backpressure tells upstream systems to slow down instead of allowing queues and memory to grow without bound.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Backpressure = downstream signals upstream to slow down. Without it, fast producers crush slow consumers and queues grow unbounded.
- Mechanisms: bounded queues (drop or block on full), credit-based flow control, explicit `slow_down` signals, HTTP 429/503 with Retry-After.
- TCP has built-in backpressure (window-based); HTTP/2 has stream flow control; Kafka has consumer-driven pull (natural backpressure).
- Reactive Streams (RxJava, Project Reactor): explicit `request(n)` semantics; consumer asks for what it can handle.
- Without backpressure: queue depth explodes -> latency cliff -> retry storm -> cascading failure.
- The senior signal: every async pipeline has a documented backpressure strategy and a metric (queue depth, lag, drop rate).

## Why It Matters

Scalability matters because average load hides hot users, hot keys, queue buildup, write amplification, and regional spikes. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a flash-sale launch with read spikes, write contention, and tenant skew.
2. Identify where Backpressure changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Take one service from 1x to 10x traffic, then name which component saturates first and what scale strategy changes the limit. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Backpressure to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Backpressure to a flash-sale launch with read spikes, write contention, and tenant skew. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> Backpressure["Backpressure"]
    Backpressure --> Data[Data and state]
    Backpressure --> Scale[Scale behavior]
    Backpressure --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Use estimates to identify the dominant resource.
- Separate read, write, storage, and background-work scaling.
- Name backpressure, load shedding, and saturation alerts.

## Applied Review Checklist

- Can you identify the first saturated resource with rough numbers?
- Can you scale reads, writes, and async work separately?
- Can you name the partition key and the hot-partition risk?
- Can you define backpressure or degradation before failure?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](05-autoscaling.md) | [🏠 Home](../README.md) | [➡ Next](07-bottleneck-analysis.md)
