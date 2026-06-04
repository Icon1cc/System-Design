# Load Balancing

## Intuition

Load Balancing is useful when you need to make a concrete design decision about growth, overload, partitioning, and capacity planning. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a flash-sale launch with read spikes, write contention, and tenant skew. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Load Balancing focuses on the mechanism, guarantee, and operational tradeoff. Load balancing spreads traffic across healthy instances. It protects capacity and availability, but algorithms and health checks matter.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Layer 4 (TCP) LB: routes by IP/port; fast, simple, no app awareness. Used for raw connections.
- Layer 7 (HTTP) LB: inspects headers, path, cookies; can do path-based routing, retries, header rewriting. The default for HTTP services.
- Algorithms: round-robin (simple), least-connections (uneven request cost), consistent-hash (cache locality, sticky sessions), weighted (heterogeneous instances).
- Health checks: active (LB probes endpoint) vs passive (LB observes failures). Tune interval, failure threshold, recovery threshold.
- Connection draining on instance shutdown: stop accepting new requests, finish in-flight, then terminate. Skipping this drops requests.
- DNS-based LB (anycast, GSLB): for cross-region; slower failover (DNS TTL) but works without proxy.
- Common products: ALB/NLB (AWS), GCLB (GCP), Envoy, HAProxy, nginx, Cloudflare.

## Why It Matters

Scalability matters because average load hides hot users, hot keys, queue buildup, write amplification, and regional spikes. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a flash-sale launch with read spikes, write contention, and tenant skew.
2. Identify where Load Balancing changes the design.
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

Interviewers use Load Balancing to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Load Balancing to a flash-sale launch with read spikes, write contention, and tenant skew. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Users[Users] --> LB[Load balancer]
    LB --> App1[App instance A]
    LB --> App2[App instance B]
    LB --> App3[App instance C]
    App1 --> DB[(Shared data store)]
    App2 --> DB
    App3 --> DB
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

[⬅ Previous](01-what-is-scalability.md) | [🏠 Home](../README.md) | [➡ Next](03-horizontal-scaling.md)
