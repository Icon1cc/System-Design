# Distributed Locks

## Intuition

Distributed Locks is useful when you need to make a concrete design decision about coordination, ordering, and partial failure. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace an order pipeline spanning inventory, payment, fulfillment, and notifications. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Distributed Locks focuses on the mechanism, guarantee, and operational tradeoff. Distributed locks coordinate exclusive work across nodes. They need leases, fencing tokens, and careful failure handling.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Distributed lock = mutual exclusion across machines. Used for "only one worker should run this job at a time" or "no two writers on this key".
- Implementations: Redis with `SET NX PX` + Redlock, ZooKeeper ephemeral nodes, etcd leases, DynamoDB conditional writes.
- Locks need TTL: a node holding a lock and dying without releasing it would block everyone forever. TTL fixes that, but introduces a window where another node thinks the lock is free while the old holder is still working.
- Fencing tokens: each lock acquisition gets a monotonic ID. Storage layer rejects writes with older tokens. Necessary for correctness when GC pauses or network glitches occur.
- Redlock controversy: Martin Kleppmann showed Redlock is not safe under network/clock anomalies; Antirez disagrees. Use ZooKeeper/etcd for safety-critical, Redis for best-effort.
- Often "distributed lock" is the wrong tool: idempotency keys, optimistic concurrency, or partition-by-key avoid the lock entirely.

## Why It Matters

Distributed systems topics matter because correctness can fail even when every single node appears healthy. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with an order pipeline spanning inventory, payment, fulfillment, and notifications.
2. Identify where Distributed Locks changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Trace a replicated write or lock acquisition through leader changes, quorum decisions, retries, and network partitions. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Distributed Locks to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Distributed Locks to an order pipeline spanning inventory, payment, fulfillment, and notifications. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> DistributedLocks["Distributed Locks"]
    DistributedLocks --> Data[Data and state]
    DistributedLocks --> Scale[Scale behavior]
    DistributedLocks --> Failure[Failure handling]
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

[⬅ Previous](11-id-generation.md) | [🏠 Home](../README.md) | [➡ Next](13-service-discovery.md)
