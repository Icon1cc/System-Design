# Partition Tolerance

## Intuition

Partition Tolerance is useful when you need to make a concrete design decision about coordination, ordering, and partial failure. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace an order pipeline spanning inventory, payment, fulfillment, and notifications. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Partition Tolerance focuses on the mechanism, guarantee, and operational tradeoff. This topic belongs to distributed systems. Focus on coordinating independent machines despite partial failure, imperfect clocks, and network partitions, then connect the mechanism to latency, correctness, reliability, security, and cost.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Partition = network split where some nodes cannot reach others. Inevitable in real systems (switch failure, BGP issue, cable cut, GC pause).
- During a partition, CAP says: pick consistency (refuse writes that cannot reach quorum) or availability (serve, possibly diverge).
- CP systems: ZooKeeper, etcd, Spanner. They block on minority side.
- AP systems: Cassandra, DynamoDB. Both sides accept writes; conflicts resolved on heal.
- Detection: heartbeats, gossip, failure detectors (phi accrual). False positives common - tune timeouts to network reality.
- Recovery: log shipping, anti-entropy (Merkle trees), read-repair, hinted handoff.
- The senior point: state your partition behavior explicitly in the design - which side serves, what is rejected, how reconvergence works.

## Why It Matters

Distributed systems topics matter because correctness can fail even when every single node appears healthy. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with an order pipeline spanning inventory, payment, fulfillment, and notifications.
2. Identify where Partition Tolerance changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

<!-- example:hand-tailored -->

A concrete CP vs AP decision for a hotel inventory service during a regional network partition.

**Setup**: 100 hotels, 10K rooms total, two-region active-active deployment. A switch failure partitions Region A from Region B for 30 minutes.

**Choice 1 - CP (consistency over availability)**:
- Each region requires a quorum (3 of 5 across both regions) to commit a booking.
- During partition, each region has only 2-3 nodes reachable; no quorum, all bookings rejected.
- Result: 30 minutes of zero bookings, no overbooking risk.
- Acceptable for: enterprise software where consistency is the contract.

**Choice 2 - AP (availability over consistency)**:
- Each region accepts bookings using only its local replicas during partition.
- After heal, divergent writes merge; if both regions booked the last room, both bookings exist.
- Resolution: detect conflict, refund the later booking, send apology email.
- Result: 30 minutes of bookings flow normally; rare double-booking events handled by compensation.

**Decision for hotels**: AP is correct. Most rooms are not in last-room contention; the rare overbooking is cheaper to compensate (one upgrade, one apology) than rejecting 30 minutes of revenue across 100 hotels. The senior signal is naming the business cost on each side, not just citing CAP.

**Counter-example**: a financial ledger does the opposite - CP wins because a duplicated debit is harder to unwind than 30 minutes of read-only mode.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Partition Tolerance to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Partition Tolerance to an order pipeline spanning inventory, payment, fulfillment, and notifications. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> PartitionTolerance["Partition Tolerance"]
    PartitionTolerance --> Data[Data and state]
    PartitionTolerance --> Scale[Scale behavior]
    PartitionTolerance --> Failure[Failure handling]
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

[⬅ Previous](05-replication.md) | [🏠 Home](../README.md) | [➡ Next](07-eventual-consistency.md)
