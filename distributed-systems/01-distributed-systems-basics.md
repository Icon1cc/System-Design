# Distributed Systems Basics

## Intuition

Distributed Systems Basics is useful when you need to make a concrete design decision about coordination, ordering, and partial failure. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace an order pipeline spanning inventory, payment, fulfillment, and notifications. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Distributed Systems Basics focuses on the mechanism, guarantee, and operational tradeoff. This topic belongs to distributed systems. Focus on coordinating independent machines despite partial failure, imperfect clocks, and network partitions, then connect the mechanism to latency, correctness, reliability, security, and cost.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Distributed = state and computation across machines connected by an unreliable network. Eight fallacies (Deutsch): the network is not reliable, latency is not zero, bandwidth is not infinite, etc.
- Three new failure modes vs single machine: partial failure, partition, byzantine (rare in practice unless adversarial).
- Two clocks: physical (skewed, slow) and logical (Lamport, vector). Wall-clock comparisons across nodes are unreliable.
- Coordination is expensive: every cross-node guarantee adds latency. Default to local decisions, escalate to coordination only when invariants demand it.
- Measure observable behavior, not internal state: distributed bugs only appear at the boundary (timeouts, retries, duplicates, reordering).

## Why It Matters

Distributed systems topics matter because correctness can fail even when every single node appears healthy. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with an order pipeline spanning inventory, payment, fulfillment, and notifications.
2. Identify where Distributed Systems Basics changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

<!-- example:hand-tailored -->

A concrete partial-failure walk-through in an order pipeline with three services: Inventory, Payment, Shipping.

**Happy path**: client posts order. Inventory reserves stock (commit). Payment charges card (commit). Shipping creates label (commit). Client gets 200 OK.

**Partial failure scenario**: Inventory commit succeeds. Payment service times out (network blip). Client gets 504 Gateway Timeout. What is the user-visible state?

- Inventory: 1 unit reserved, no order ID associated yet.
- Payment: unknown - charge may or may not have completed at the processor.
- Shipping: nothing.

**Wrong recovery**: client retries the same request. Inventory reserves a SECOND unit. Now stock is double-reserved for the same intent.

**Right recovery**:
1. Client retries with the SAME idempotency key.
2. Inventory recognizes the key, returns the existing reservation instead of creating a new one.
3. Payment service is queried with the same key; it returns the existing charge state (`captured`, `failed`, or `pending`). If `pending`, the system waits or polls.
4. Shipping is created exactly once, keyed by the order ID.

**Key insights**: every cross-service write needs an idempotency key. Partial failure is the default, not the exception. Without idempotency, the system corrupts state on the first retry and the symptoms appear hours later in a reconciliation report.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Distributed Systems Basics to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Distributed Systems Basics to an order pipeline spanning inventory, payment, fulfillment, and notifications. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> DistributedSystemsBasics["Distributed Systems Basics"]
    DistributedSystemsBasics --> Data[Data and state]
    DistributedSystemsBasics --> Scale[Scale behavior]
    DistributedSystemsBasics --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Name the consistency guarantee and failure assumption.
- Explain quorum, ordering, clock, or ownership behavior.
- Watch partition, replay, and recovery signals.

## Applied Review Checklist

- Can you state the invariant that coordination protects?
- Can you handle duplicate, delayed, reordered, or lost messages?
- Can you explain partition behavior and recovery?
- Can you justify why simpler ownership is not enough?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](README.md) | [🏠 Home](../README.md) | [➡ Next](02-consensus.md)
