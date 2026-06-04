# Scalability

## Overview

Load balancing, horizontal and vertical scaling, autoscaling, backpressure, capacity planning, hot partitions, and read or write-heavy systems.

## Why This Folder Matters

Scaling is not adding more machines blindly. It is identifying the constrained resource, reducing contention, and protecting the system during growth or bursts.

## Who Should Read This Section

Use this section when traffic, storage, queue depth, fanout, or tenant skew shapes the design.

## What to Know Before Starting

Know basic service, database, cache, and queue concepts.

## How to Study

1. Estimate enough to find the first constrained resource.
2. Separate read path, write path, background work, and operational limits.
3. Practice explaining which scaling move comes first and why.

## Interview Focus

- Use numbers to justify load balancers, replicas, partitions, queues, and caches.
- Explain horizontal scaling, hot partitions, and backpressure.
- Name the next bottleneck after the proposed fix.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Estimates change a concrete design decision.
- Scaling strategy is different for reads, writes, and async work.
- The design names overload behavior before failure.

## Practice Exercise

Estimate peak load for a flash sale and explain the first cache, queue, partition, and backpressure decision.

## Mermaid Map

```mermaid
flowchart LR
    N1[Estimate]
    N2[Bottleneck]
    N3[Partition]
    N4[Replica]
    N5[Backpressure]
    N6[Next Limit]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [What Is Scalability](01-what-is-scalability.md)
2. [Load Balancing](02-load-balancing.md)
3. [Horizontal Scaling](03-horizontal-scaling.md)
4. [Vertical Scaling](04-vertical-scaling.md)
5. [Autoscaling](05-autoscaling.md)
6. [Backpressure](06-backpressure.md)
7. [Bottleneck Analysis](07-bottleneck-analysis.md)
8. [Capacity Planning](08-capacity-planning.md)
9. [Hot Partitions](09-hot-partitions.md)
10. [Scaling Read Heavy Systems](10-scaling-read-heavy-systems.md)
11. [Scaling Write Heavy Systems](11-scaling-write-heavy-systems.md)

## Files

| File | Purpose |
|---|---|
| [What Is Scalability](01-what-is-scalability.md) | Concept note |
| [Load Balancing](02-load-balancing.md) | Concept note |
| [Horizontal Scaling](03-horizontal-scaling.md) | Concept note |
| [Vertical Scaling](04-vertical-scaling.md) | Concept note |
| [Autoscaling](05-autoscaling.md) | Concept note |
| [Backpressure](06-backpressure.md) | Concept note |
| [Bottleneck Analysis](07-bottleneck-analysis.md) | Concept note |
| [Capacity Planning](08-capacity-planning.md) | Concept note |
| [Hot Partitions](09-hot-partitions.md) | Concept note |
| [Scaling Read Heavy Systems](10-scaling-read-heavy-systems.md) | Concept note |
| [Scaling Write Heavy Systems](11-scaling-write-heavy-systems.md) | Concept note |

## What You Should Know After Finishing

- Identify bottlenecks with simple calculations.
- Scale systems while preserving correctness.
- Discuss growth limits in case studies and mocks.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [What Is Scalability](01-what-is-scalability.md).

---
## Navigation

[⬅ Previous](../caching/README.md) | [🏠 Home](../README.md) | [➡ Next](01-what-is-scalability.md)
