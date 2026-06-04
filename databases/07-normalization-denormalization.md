# Normalization Denormalization

## Intuition

Normalization Denormalization is useful when you need to make a concrete design decision about durable state, access patterns, and correctness guarantees. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace an order workflow with users, inventory, payments, and audit events. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Normalization Denormalization focuses on the mechanism, guarantee, and operational tradeoff. A database is the source of truth for durable state. Choose it from access patterns, consistency needs, transaction boundaries, and operational maturity. Normalization reduces duplication and update anomalies. Denormalization can speed reads but makes consistency maintenance harder.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Normalization (1NF, 2NF, 3NF, BCNF): eliminate redundancy by decomposing tables. Pros: no update anomalies, smaller tables. Cons: more joins.
- Denormalization: duplicate data on purpose to avoid joins on hot reads. Pros: fast reads. Cons: write amplification, consistency burden.
- The OLTP rule of thumb: normalize to 3NF, denormalize selectively for known-hot read paths.
- Materialized views and read-side projections are denormalization with a refresh strategy attached.
- Document stores often start denormalized by design; the cost shows up when a field that "lived in one document" suddenly needs updating across millions of documents.
- The senior question: which path is the hot read, and what is the cost of joining vs. duplicating for that path?

## Why It Matters

Database decisions matter because the wrong source of truth, index, transaction boundary, or shard key becomes expensive to repair after launch. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with an order workflow with users, inventory, payments, and audit events.
2. Identify where Normalization Denormalization changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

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

Interviewers use Normalization Denormalization to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Normalization Denormalization to an order workflow with users, inventory, payments, and audit events. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> NormalizationDenormalization["Normalization Denormalization"]
    NormalizationDenormalization --> Data[Data and state]
    NormalizationDenormalization --> Scale[Scale behavior]
    NormalizationDenormalization --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Name the invariant and the source of truth.
- Choose indexes and shard keys from access patterns.
- Explain replication lag, write contention, and backup or rebuild behavior.

## Applied Review Checklist

- Can you state the source of truth and the required indexes?
- Can you explain transaction and consistency needs from user impact?
- Can you separate primary data from derived indexes or caches?
- Can you describe backup, rebuild, or migration behavior?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](06-isolation-levels.md) | [🏠 Home](../README.md) | [➡ Next](08-replication.md)
