# Consensus

## Intuition

Consensus is useful when you need to make a concrete design decision about coordination, ordering, and partial failure. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace an order pipeline spanning inventory, payment, fulfillment, and notifications. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Consensus focuses on the mechanism, guarantee, and operational tradeoff. Consensus lets nodes agree on a value despite failures. It is powerful but adds latency and operational complexity.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Consensus protocols (Raft, Paxos, Multi-Paxos, Zab) get a group of nodes to agree on a value despite failures.
- Raft: leader-based, three phases (election, log replication, safety). N=5 cluster tolerates 2 failures via majority quorum.
- Paxos: roles are proposer, acceptor, learner; two-phase prepare and accept. Multi-Paxos amortizes leader-election cost across many decisions.
- Quorum math: writes need a majority `(N/2)+1` to commit; reads need a majority to be linearizable.
- Use for: leader election, distributed locks, cluster membership, strongly consistent metadata. Avoid for high-throughput data plane.
- Operational signals: leader churn rate, commit latency, replication lag, log size, election timeouts.
- Off-the-shelf: etcd, ZooKeeper, Consul (Raft); Spanner, CockroachDB (consensus per range).

## Why It Matters

Distributed systems topics matter because correctness can fail even when every single node appears healthy. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with an order pipeline spanning inventory, payment, fulfillment, and notifications.
2. Identify where Consensus changes the design.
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

Interviewers use Consensus to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Consensus to an order pipeline spanning inventory, payment, fulfillment, and notifications. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> Consensus["Consensus"]
    Consensus --> Data[Data and state]
    Consensus --> Scale[Scale behavior]
    Consensus --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Senior Engineer Lens

- Use consensus only for state that truly needs agreement, such as leader election, membership, locks, or strongly consistent metadata.
- Name quorum size, failure tolerance, leader behavior, and what happens during a network partition.
- Watch commit latency, leader changes, log replication lag, and unavailable quorum incidents.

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

[⬅ Previous](01-distributed-systems-basics.md) | [🏠 Home](../README.md) | [➡ Next](03-leader-election.md)
