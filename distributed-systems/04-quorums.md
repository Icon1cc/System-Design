# Quorums

## Intuition

Quorums is useful when you need to make a concrete design decision about coordination, ordering, and partial failure. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace an order pipeline spanning inventory, payment, fulfillment, and notifications. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Quorums focuses on the mechanism, guarantee, and operational tradeoff. A quorum requires enough replicas to agree before accepting reads or writes. It balances consistency, availability, and latency.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Quorum = subset of nodes whose agreement counts as the cluster's decision.
- Read quorum R + write quorum W with N replicas: if R + W > N, every read sees at least one write replica; strong consistency.
- Common settings: N=3, W=2, R=2 for strong; N=3, W=1, R=1 for AP-friendly with possible staleness.
- Write quorum guarantees durability across at least W replicas; read quorum guarantees freshness via overlap.
- Sloppy quorums (Dynamo): if exact replicas unavailable, write to any N alive; hinted handoff repairs later. Trades safety for availability.
- Operational signal: quorum failures during network blips. If you see them often, your quorum size is too tight relative to your network reliability.

## Why It Matters

Distributed systems topics matter because correctness can fail even when every single node appears healthy. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with an order pipeline spanning inventory, payment, fulfillment, and notifications.
2. Identify where Quorums changes the design.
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

Interviewers use Quorums to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Quorums to an order pipeline spanning inventory, payment, fulfillment, and notifications. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> Quorums["Quorums"]
    Quorums --> Data[Data and state]
    Quorums --> Scale[Scale behavior]
    Quorums --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Senior Engineer Lens

- Quorums are a tunable contract between consistency, latency, and availability.
- Explain read quorum, write quorum, overlap, stale reads, and hinted handoff or repair.
- Watch p99 quorum latency and regions or nodes that frequently miss quorum.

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

[⬅ Previous](03-leader-election.md) | [🏠 Home](../README.md) | [➡ Next](05-replication.md)
