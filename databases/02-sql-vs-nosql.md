# SQL vs NoSQL

## Intuition

SQL vs NoSQL matters when it changes a real design decision in data ownership, access patterns, and correctness. Use this topic to choose storage from invariants, access paths, consistency needs, indexes, and operational limits.

When studying it, trace one concrete request, state transition, or operational event. Name the component that owns the decision, the data that can be stale, the dependency that can fail, and the action an operator would take during an incident.

## Explanation

SQL vs NoSQL focuses on the mechanism, guarantee, and operational tradeoff. A database is the source of truth for durable state. Choose it from access patterns, consistency needs, transaction boundaries, and operational maturity. SQL systems are strong for relational data, transactions, constraints, and flexible queries. They are often the safest default for correctness-heavy workflows. NoSQL systems trade some relational features for scale, flexible schemas, or specialized access patterns. The access pattern must justify the tradeoff.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.


## Topic-Specific Deep Dive

- **Database:** A database is the source of truth for durable state. Choose it from access patterns, consistency needs, transaction boundaries, and operational maturity.
- **Sql:** SQL systems are strong for relational data, transactions, constraints, and flexible queries. They are often the safest default for correctness-heavy workflows.
- **Nosql:** NoSQL systems trade some relational features for scale, flexible schemas, or specialized access patterns. The access pattern must justify the tradeoff.

## Why It Matters

Database decisions matter because the wrong source of truth, index, transaction boundary, or shard key becomes expensive to repair after launch. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Locate the exact workflow where sql vs nosql matters.
2. Name the mechanism, the guarantee it provides, and the tradeoff it introduces in this workflow.
3. Identify the source of truth and any derived state.
4. Define the normal path and the failure path separately.
5. Choose the consistency, latency, durability, or delivery guarantee required by users.
6. Add safeguards such as timeouts, retries, idempotency, validation, or access checks where needed.
7. Measure the outcome with user-visible latency, error rate, saturation, correctness, and cost signals.


## Example

Model a write path and a read path, then justify the primary key, secondary indexes, consistency level, and recovery path. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.


## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use SQL vs NoSQL to test whether you can connect mechanism to consequence. A strong answer starts with the user requirement, explains why this mechanism is the simplest fit, names what it makes worse, and describes the metric or failure mode that would prove the choice is wrong.

A concise interview sentence is: "I would use this here because it protects this requirement, but I would watch this specific risk with this metric and change course if the signal crosses this threshold."


## Mini Exercise

Design a tiny service where sql vs nosql is the central decision. Write the functional requirement, non-functional requirement, data model, happy path, failure path, and the first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> SQLvsNoSQL["SQL vs NoSQL"]
    SQLvsNoSQL --> Data[Data and state]
    SQLvsNoSQL --> Scale[Scale behavior]
    SQLvsNoSQL --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Name the invariant and the source of truth.
- Choose indexes and shard keys from access patterns.
- Explain replication lag, write contention, and backup or rebuild behavior.

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](01-database-basics.md) | [🏠 Home](../README.md) | [➡ Next](03-relational-databases.md)
