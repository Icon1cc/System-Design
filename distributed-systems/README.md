# Distributed Systems

## Overview

Consensus, leader election, quorums, replication, partitions, eventual consistency, sagas, clocks, IDs, locks, service discovery, and configuration.

## Why This Folder Matters

Distributed systems fail in ways single processes do not. Messages can be delayed, duplicated, reordered, or lost while each node appears healthy.

## Who Should Read This Section

Use this section when correctness depends on coordination between machines or services.

## What to Know Before Starting

Understand databases, retries, and basic failure handling.

## How to Study

1. For each mechanism, state the failure it solves and the failure it introduces.
2. Trace behavior during a network partition, retry, leader change, or clock skew.
3. Connect guarantees to user-visible invariants.

## Interview Focus

- Discuss consistency, availability, ordering, idempotency, and compensation honestly.
- Use consensus and locks only when simpler ownership cannot work.
- Explain what users see during partial failure.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- The invariant is explicit.
- The design handles duplicates, retries, and partitions.
- Coordination is justified by correctness, not habit.

## Practice Exercise

Design an order workflow across inventory, payment, and fulfillment. Explain retries, sagas, and compensation.

## Mermaid Map

```mermaid
flowchart LR
    N1[Invariant]
    N2[Messages]
    N3[Quorum]
    N4[Partition]
    N5[Retry]
    N6[Recovery]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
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

| File | Purpose |
|---|---|
| [Distributed Systems Basics](01-distributed-systems-basics.md) | Foundational concept note |
| [Consensus](02-consensus.md) | Concept note |
| [Leader Election](03-leader-election.md) | Concept note |
| [Quorums](04-quorums.md) | Concept note |
| [Replication](05-replication.md) | Concept note |
| [Partition Tolerance](06-partition-tolerance.md) | Concept note |
| [Eventual Consistency](07-eventual-consistency.md) | Concept note |
| [Distributed Transactions](08-distributed-transactions.md) | Concept note |
| [Sagas](09-sagas.md) | Concept note |
| [Clock Time and Ordering](10-clock-time-and-ordering.md) | Concept note |
| [Id Generation](11-id-generation.md) | Concept note |
| [Distributed Locks](12-distributed-locks.md) | Concept note |
| [Service Discovery](13-service-discovery.md) | Concept note |
| [Configuration Management](14-configuration-management.md) | Concept note |
| [Distributed Systems Interview Patterns](15-distributed-systems-interview-patterns.md) | Interview pattern review |

## What You Should Know After Finishing

- Reason about partial failure and coordination.
- Choose between strong consistency and eventual consistency.
- Avoid unsafe distributed shortcuts in interviews.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [Distributed Systems Basics](01-distributed-systems-basics.md).

---
## Navigation

[⬅ Previous](../scalability/README.md) | [🏠 Home](../README.md) | [➡ Next](01-distributed-systems-basics.md)
