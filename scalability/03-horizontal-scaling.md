# Horizontal Scaling

## Intuition

Horizontal Scaling is useful when you need to make a concrete design decision about growth, overload, partitioning, and capacity planning. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a flash-sale launch with read spikes, write contention, and tenant skew. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Horizontal Scaling focuses on the mechanism, guarantee, and operational tradeoff. Horizontal scaling adds more machines or instances. It works best when requests are independent and data ownership is well-partitioned.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Add more instances to share the load. Works trivially for stateless services; requires sharding for stateful ones.
- Provisioning: manual (DIY), autoscaling group (cloud), Kubernetes HPA (container-native). Each has different reaction speed and granularity.
- Bootstrap time matters: a 5-minute instance startup on a 1-minute traffic spike does not help. Pre-warm capacity for known patterns.
- Coordination overhead: distributed locks, leader election, shared cache invalidation, cross-instance state sync. All grow with instance count.
- Failure mode: a noisy instance (slow, OOMing, log-spamming) can drag down its share of traffic. Aggressive health checks and auto-replacement.
- Anti-pattern: "scale horizontally" without finding the bottleneck. If 90% of work hits one shard or one row, more instances do not help.

## Why It Matters

Scalability matters because average load hides hot users, hot keys, queue buildup, write amplification, and regional spikes. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a flash-sale launch with read spikes, write contention, and tenant skew.
2. Identify where Horizontal Scaling changes the design.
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

Interviewers use Horizontal Scaling to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Horizontal Scaling to a flash-sale launch with read spikes, write contention, and tenant skew. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> HorizontalScaling["Horizontal Scaling"]
    HorizontalScaling --> Data[Data and state]
    HorizontalScaling --> Scale[Scale behavior]
    HorizontalScaling --> Failure[Failure handling]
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

[⬅ Previous](02-load-balancing.md) | [🏠 Home](../README.md) | [➡ Next](04-vertical-scaling.md)
