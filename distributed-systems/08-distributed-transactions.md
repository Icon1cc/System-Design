# Distributed Transactions

## Intuition

Distributed Transactions is useful when you need to make a concrete design decision about coordination, ordering, and partial failure. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace an order pipeline spanning inventory, payment, fulfillment, and notifications. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Distributed Transactions focuses on the mechanism, guarantee, and operational tradeoff. A transaction groups operations into an all-or-nothing unit. It protects invariants but can increase contention and coordination cost.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- 2PC (Two-Phase Commit): coordinator asks all participants to prepare; if all OK, asks all to commit. Blocking on coordinator failure.
- 2PC failure: coordinator crashes after PREPARE but before COMMIT - participants stay locked indefinitely until coordinator recovers.
- 3PC adds a pre-commit phase to reduce blocking; rarely deployed in practice.
- XA: 2PC across heterogeneous resources (DB + queue + cache). Slow, hard to operate, used reluctantly.
- Alternatives: outbox pattern (atomic write + async dispatch), saga (sequence of compensable steps), TCC (Try-Confirm-Cancel).
- When to use 2PC: business genuinely requires atomic cross-resource commit and the SLO allows blocking. Almost never in modern designs.
- The senior framing: most "distributed transaction" needs are actually idempotent-step orchestration, solvable with sagas + outbox.

## Why It Matters

Distributed systems topics matter because correctness can fail even when every single node appears healthy. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with an order pipeline spanning inventory, payment, fulfillment, and notifications.
2. Identify where Distributed Transactions changes the design.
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

Interviewers use Distributed Transactions to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Distributed Transactions to an order pipeline spanning inventory, payment, fulfillment, and notifications. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> DistributedTransactions["Distributed Transactions"]
    DistributedTransactions --> Data[Data and state]
    DistributedTransactions --> Scale[Scale behavior]
    DistributedTransactions --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Senior Engineer Lens

- Use distributed transactions sparingly because they couple availability across services.
- Prefer local transactions plus durable events or sagas when business compensation is acceptable.
- Watch coordinator availability, lock duration, orphaned transactions, and compensation failures.

In a senior interview, connect the mechanism to blast radius, rollout, ownership, and the first operational signal that proves the design is failing.

## Applied Review Checklist

- Can you state the invariant that coordination protects?
- Can you handle duplicate, delayed, reordered, or lost messages?
- Can you explain partition behavior and recovery?
- Can you justify why simpler ownership is not enough?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](07-eventual-consistency.md) | [🏠 Home](../README.md) | [➡ Next](09-sagas.md)
