# Databases

## Overview

Relational and non-relational stores, indexes, transactions, isolation, replication, sharding, and consistency.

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

- Learn databases through data promises: durability, consistency, query shape, indexes, transactions, replication, and recovery.
- For each database type, ask what access pattern it optimizes and what operation becomes expensive.
- Separate source-of-truth storage from caches, search indexes, analytics, and backups.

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

1. [Database Basics](01-database-basics.md)
2. [SQL vs Nosql](02-sql-vs-nosql.md)
3. [Relational Databases](03-relational-databases.md)
4. [Indexes](04-indexes.md)
5. [Transactions Acid](05-transactions-acid.md)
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

- [Database Basics](01-database-basics.md)
- [SQL vs Nosql](02-sql-vs-nosql.md)
- [Relational Databases](03-relational-databases.md)
- [Indexes](04-indexes.md)
- [Transactions Acid](05-transactions-acid.md)
- [Isolation Levels](06-isolation-levels.md)
- [Normalization Denormalization](07-normalization-denormalization.md)
- [Replication](08-replication.md)
- [Sharding Partitioning](09-sharding-partitioning.md)
- [Consistency Models](10-consistency-models.md)
- [Cap Theorem](11-cap-theorem.md)
- [Document Databases](12-document-databases.md)
- [Key Value Stores](13-key-value-stores.md)
- [Wide Column Stores](14-wide-column-stores.md)
- [Graph Databases](15-graph-databases.md)
- [Search Indexes](16-search-indexes.md)
- [Time Series Databases](17-time-series-databases.md)
- [Database Selection Guide](18-database-selection-guide.md)
- [Database Interview Patterns](19-database-interview-patterns.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../api-design/README.md) | [🏠 Home](../README.md) | [➡ Next](01-database-basics.md)
