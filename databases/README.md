# Databases

## Overview

SQL, NoSQL, indexes, transactions, normalization, replication, sharding, consistency models, and database selection.

## Why This Folder Matters

Databases hold the durable truth of most systems. The wrong access pattern, transaction boundary, or shard key often becomes the hardest design mistake to repair.

## Who Should Read This Section

Use this section when storage choice, query shape, consistency, or scaling tradeoffs are the core uncertainty.

## What to Know Before Starting

Know basic CRUD operations and why durable state matters.

## How to Study

1. For each topic, name the source of truth and the read and write access patterns.
2. Connect indexes, transactions, replication, and sharding to concrete queries.
3. Compare database families by guarantees and operations, not popularity.

## Interview Focus

- Choose storage from access patterns and invariants.
- Explain consistency, transactions, indexes, and replication lag.
- Name what can be rebuilt and what must be durable.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Every database choice has a stated query pattern.
- Every consistency choice has a user-visible reason.
- Every derived store has a rebuild or backfill story.

## Practice Exercise

Model users, orders, payments, and audit events for an e-commerce checkout. State indexes and consistency needs.

## Mermaid Map

```mermaid
flowchart LR
    N1[Data]
    N2[Access Patterns]
    N3[Indexes]
    N4[Transactions]
    N5[Replication]
    N6[Sharding]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [Database Basics](01-database-basics.md)
2. [SQL vs NoSQL](02-sql-vs-nosql.md)
3. [Relational Databases](03-relational-databases.md)
4. [Indexes](04-indexes.md)
5. [Transactions ACID](05-transactions-acid.md)
6. [Isolation Levels](06-isolation-levels.md)
7. [Normalization Denormalization](07-normalization-denormalization.md)
8. [Replication](08-replication.md)
9. [Sharding Partitioning](09-sharding-partitioning.md)
10. [Consistency Models](10-consistency-models.md)
11. [Cap Theorem](11-cap-theorem.md)
12. [Document Databases](12-document-databases.md)
13. [Key Value Stores](13-key-value-stores.md)
14. [Wide Column Stores](14-wide-column-stores.md)
15. [Graph Databases](15-graph-databases.md)
16. [Search Indexes](16-search-indexes.md)
17. [Time Series Databases](17-time-series-databases.md)
18. [Database Selection Guide](18-database-selection-guide.md)
19. [Database Interview Patterns](19-database-interview-patterns.md)

## Files

| File | Purpose |
|---|---|
| [Database Basics](01-database-basics.md) | Foundational concept note |
| [SQL vs NoSQL](02-sql-vs-nosql.md) | Concept note |
| [Relational Databases](03-relational-databases.md) | Concept note |
| [Indexes](04-indexes.md) | Concept note |
| [Transactions ACID](05-transactions-acid.md) | Concept note |
| [Isolation Levels](06-isolation-levels.md) | Concept note |
| [Normalization Denormalization](07-normalization-denormalization.md) | Concept note |
| [Replication](08-replication.md) | Concept note |
| [Sharding Partitioning](09-sharding-partitioning.md) | Concept note |
| [Consistency Models](10-consistency-models.md) | Concept note |
| [Cap Theorem](11-cap-theorem.md) | Concept note |
| [Document Databases](12-document-databases.md) | Concept note |
| [Key Value Stores](13-key-value-stores.md) | Concept note |
| [Wide Column Stores](14-wide-column-stores.md) | Concept note |
| [Graph Databases](15-graph-databases.md) | Concept note |
| [Search Indexes](16-search-indexes.md) | Concept note |
| [Time Series Databases](17-time-series-databases.md) | Concept note |
| [Database Selection Guide](18-database-selection-guide.md) | Decision guide |
| [Database Interview Patterns](19-database-interview-patterns.md) | Interview pattern review |

## What You Should Know After Finishing

- Choose databases with defensible tradeoffs.
- Explain source-of-truth and derived-store boundaries.
- Recognize database bottlenecks before adding infrastructure.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [Database Basics](01-database-basics.md).

---
## Navigation

[⬅ Previous](../api-design/README.md) | [🏠 Home](../README.md) | [➡ Next](01-database-basics.md)
