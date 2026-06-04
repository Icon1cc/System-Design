# Distributed Systems

## Overview

Consensus, leader election, replication, partitions, transactions, time, IDs, locks, discovery, and configuration.

## Why This Folder Matters

This folder turns broad system design knowledge into concrete decisions. Study it by connecting each topic to a user workflow, a source of truth, a scaling limit, a failure mode, and an operational signal.

## How to Study

1. Read the files in numeric order.
2. Explain each topic out loud without looking at the notes.
3. Draw the main data flow or decision flow.
4. Complete the mini exercise in each file.
5. Revisit the common mistakes before practicing case studies or mocks.

## Interview Focus

- Start from requirements before naming components.
- Name the source of truth and any derived state.
- Explain latency, consistency, durability, cost, and operational tradeoffs.
- Cover failure handling, security, and observability.
- Close with the first bottleneck and the metric that would reveal it.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Tie the topic to a concrete workflow before memorizing terms.
- Explain ownership, tradeoff, failure behavior, and operational signal.
- Use the mini exercises and common mistakes to pressure-test understanding.

## Practice Exercise

Pick one file from this folder and summarize it in five minutes. Include intuition, mechanism, why it matters, one example, one interview tradeoff, one common mistake, and one follow-up question.

## Beginner Progression

- Learn partial failure before algorithms: one node can be slow, partitioned, stale, or duplicated while the product is still running.
- For each coordination mechanism, name what it protects and what availability or latency cost it adds.
- Practice distinguishing strong consistency, eventual consistency, idempotency, replay, and repair.

## Mermaid Map

```mermaid
flowchart LR
    Read[Read in order] --> Explain[Explain out loud]
    Explain --> Draw[Draw the flow]
    Draw --> Exercise[Do the mini exercise]
    Exercise --> Review[Review mistakes]
    Review --> Practice[Use in cases or mocks]
```

## Recommended Reading Order

1. [Distributed Systems Basics](01-distributed-systems-basics.md)
2. [Consensus](02-consensus.md)
3. [Leader Election](03-leader-election.md)
4. [Quorums](04-quorums.md)
5. [Replication](05-replication.md)
6. [Partition Tolerance](06-partition-tolerance.md)
7. [Eventual Consistency](07-eventual-consistency.md)
8. [Distributed Transactions](08-distributed-transactions.md)
9. [Sagas](09-sagas.md)
10. [Clock Time and Ordering](10-clock-time-and-ordering.md)
11. [Id Generation](11-id-generation.md)
12. [Distributed Locks](12-distributed-locks.md)
13. [Service Discovery](13-service-discovery.md)
14. [Configuration Management](14-configuration-management.md)
15. [Distributed Systems Interview Patterns](15-distributed-systems-interview-patterns.md)

## Files

- [Distributed Systems Basics](01-distributed-systems-basics.md)
- [Consensus](02-consensus.md)
- [Leader Election](03-leader-election.md)
- [Quorums](04-quorums.md)
- [Replication](05-replication.md)
- [Partition Tolerance](06-partition-tolerance.md)
- [Eventual Consistency](07-eventual-consistency.md)
- [Distributed Transactions](08-distributed-transactions.md)
- [Sagas](09-sagas.md)
- [Clock Time and Ordering](10-clock-time-and-ordering.md)
- [Id Generation](11-id-generation.md)
- [Distributed Locks](12-distributed-locks.md)
- [Service Discovery](13-service-discovery.md)
- [Configuration Management](14-configuration-management.md)
- [Distributed Systems Interview Patterns](15-distributed-systems-interview-patterns.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../scalability/README.md) | [🏠 Home](../README.md) | [➡ Next](01-distributed-systems-basics.md)
