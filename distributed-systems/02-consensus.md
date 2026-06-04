# Consensus

## Intuition

Consensus is a practical system design concept, not a vocabulary word to memorize. Think of it as a tool for answering one concrete question: how should a real system move data, protect correctness, serve users quickly, and continue working when something goes wrong?

A beginner-friendly way to study it is to trace one user action from start to finish. Ask where the request starts, which component owns the decision, where state is stored, what can be cached, what can be delayed, and what happens if a dependency is slow or unavailable.

## Explanation

Consensus is about the concrete mechanism behind Consensus. Consensus lets nodes agree on a value despite failures. It is powerful but adds latency and operational complexity.

In an architecture, this means deciding where consensus appears in the read path or write path, what guarantee it provides, what state it owns, and what happens when the mechanism is slow, stale, duplicated, or unavailable. A useful design names both the benefit and the cost.


## Topic-Specific Deep Dive

- **Consensus:** Consensus lets nodes agree on a value despite failures. It is powerful but adds latency and operational complexity.

## Why It Matters

Real teams care about coordinating independent machines despite partial failure, imperfect clocks, and network partitions. This topic matters because production systems fail in connected ways. A slow database query can create queue buildup. Queue buildup can trigger retries. Retries can overload the same database. A strong engineer can see those loops before they become incidents.

The concept also affects teamwork. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Locate the exact workflow where consensus matters.
2. Name the mechanism: Consensus lets nodes agree on a value despite failures. It is powerful but adds latency and operational complexity.
3. Identify the source of truth and any derived state.
4. Define the normal path and the failure path separately.
5. Choose the consistency, latency, durability, or delivery guarantee required by users.
6. Add safeguards such as timeouts, retries, idempotency, validation, or access checks where needed.
7. Measure the outcome with user-visible latency, error rate, saturation, correctness, and cost signals.


## Example

Consider a production team deciding how to use consensus in a high-traffic feature. The team first identifies the user promise, then applies the mechanism: Consensus lets nodes agree on a value despite failures. It is powerful but adds latency and operational complexity.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.


## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Consensus to test whether you can connect mechanism to consequence. A strong answer starts with the requirement, explains Consensus, names the tradeoff, and describes the metric or failure mode that would prove the design is working or broken.

A concise interview sentence is: "For this requirement, consensus helps because of this mechanism, but I would watch this risk and mitigate it this way."


## Mini Exercise

Design a tiny service where consensus is the central decision. Write the functional requirement, non-functional requirement, data model, happy path, failure path, and the first metric you would alert on.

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

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](01-distributed-systems-basics.md) | [🏠 Home](../README.md) | [➡ Next](03-leader-election.md)
