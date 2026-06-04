# Redundancy

## Intuition

Redundancy is useful when you need to make a concrete design decision about failure handling, user promises, and recovery. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace checkout when payment, inventory, email, or a regional dependency degrades. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Redundancy focuses on the mechanism, guarantee, and operational tradeoff. Reliability is user trust over time. It includes design, operations, incident response, and learning from failures.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Redundancy = extra capacity to survive failures. N+1 (one extra), N+M, 2N (full hot standby), active-active across regions.
- Failure unit defines redundancy granularity: server, rack, AZ, region. Match to failure modes you actually see.
- Active-passive: standby ready to take over; lower cost but failover delay. Active-active: both serve; higher cost but zero failover.
- Multi-AZ: standard floor for production; AZs are independent failure domains within a region.
- Multi-region: active-passive (DR), active-active (read), or fully active-active (read/write with conflict handling). Each level adds cost and complexity.
- The cost question: each nine of availability roughly 10x the cost of the previous. Match the SLO to user value.

## Why It Matters

Reliability matters because real failures are partial and cascading, and recovery must protect the user promise instead of only restarting components. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with checkout when payment, inventory, email, or a regional dependency degrades.
2. Identify where Redundancy changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

<!-- example:hand-tailored -->

A concrete failover comparison for a payment-authorization service with 99.99% availability target.

**Active-passive (warm standby) at single region**:
- Primary handles all traffic; standby is idle but receives async replication.
- RTO ~5 minutes (manual or automated promotion).
- RPO ~30 seconds (replication lag during a crash).
- Cost: ~1.6x baseline (idle standby plus its data).
- Failure mode handled: instance crash, AZ failure within region.
- Failure mode NOT handled: region outage, replication lag spike during commit storm.

**Active-active across two regions**:
- Both regions serve live traffic via DNS-weighted routing or anycast.
- RTO ~30 seconds (DNS TTL plus health-check delay).
- RPO depends on consistency model: 0 for strong (synchronous cross-region writes, slow), seconds for async.
- Cost: ~2.5x baseline (full duplicate plus cross-region network).
- Failure mode handled: full region outage with no human intervention.
- Failure mode NOT handled: correlated software bug deployed to both regions; data corruption replicated everywhere.

**Decision rule**: pick active-passive for cost-sensitive services where 5 min RTO is acceptable; pick active-active when downtime cost exceeds the extra spend, or regulatory geo-distribution is required. For payment authorization specifically, active-active is usually justified because every minute of downtime is direct revenue loss.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Redundancy to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Redundancy to checkout when payment, inventory, email, or a regional dependency degrades. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> Redundancy["Redundancy"]
    Redundancy --> Data[Data and state]
    Redundancy --> Scale[Scale behavior]
    Redundancy --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Tie every mechanism to a user-visible SLO.
- Bound retries, timeouts, and queue buildup.
- Define degradation, rollback, and incident signals.

## Applied Review Checklist

- Can you define the SLO or user-visible reliability target?
- Can you bound retries with timeout, backoff, jitter, and idempotency?
- Can you explain graceful degradation and disaster recovery?
- Can you name the alert and operator action?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](04-retries-timeouts-circuit-breakers.md) | [🏠 Home](../README.md) | [➡ Next](06-graceful-degradation.md)
