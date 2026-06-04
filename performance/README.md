# Performance

## Overview

Performance basics, latency budgeting, throughput optimization, profiling, database, cache, network performance, tail latency, and testing.

## Why This Folder Matters

Performance work is useful only when it protects a user-visible target. This folder teaches how to budget, measure, and improve latency and throughput without guessing.

## Who Should Read This Section

Use this section when a system is slow, expensive, or near saturation.

## What to Know Before Starting

Understand request flow, databases, caching, and basic metrics.

## How to Study

1. Define the user-visible latency or throughput target.
2. Break the request into a latency budget and identify the slowest dependency.
3. Use profiling and load tests to validate improvements.

## Interview Focus

- Discuss p50, p95, p99, throughput, saturation, and load testing.
- Explain database, cache, and network performance tradeoffs.
- Avoid optimizing before measuring.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Performance claims are tied to measurements.
- Tail latency and saturation are considered.
- Optimizations preserve correctness and reliability.

## Practice Exercise

Create a latency budget for search autocomplete, then identify which component must improve first.

## Mermaid Map

```mermaid
flowchart LR
    N1[Target]
    N2[Budget]
    N3[Measure]
    N4[Bottleneck]
    N5[Optimize]
    N6[Verify]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [Performance Basics](01-performance-basics.md)
2. [Latency Budgeting](02-latency-budgeting.md)
3. [Throughput Optimization](03-throughput-optimization.md)
4. [Profiling](04-profiling.md)
5. [Database Performance](05-database-performance.md)
6. [Cache Performance](06-cache-performance.md)
7. [Network Performance](07-network-performance.md)
8. [Tail Latency](08-tail-latency.md)
9. [Performance Testing](09-performance-testing.md)
10. [Performance Interview Patterns](10-performance-interview-patterns.md)

## Files

| File | Purpose |
|---|---|
| [Performance Basics](01-performance-basics.md) | Foundational concept note |
| [Latency Budgeting](02-latency-budgeting.md) | Concept note |
| [Throughput Optimization](03-throughput-optimization.md) | Concept note |
| [Profiling](04-profiling.md) | Concept note |
| [Database Performance](05-database-performance.md) | Concept note |
| [Cache Performance](06-cache-performance.md) | Concept note |
| [Network Performance](07-network-performance.md) | Concept note |
| [Tail Latency](08-tail-latency.md) | Concept note |
| [Performance Testing](09-performance-testing.md) | Concept note |
| [Performance Interview Patterns](10-performance-interview-patterns.md) | Interview pattern review |

## What You Should Know After Finishing

- Reason about performance with data.
- Explain tail latency and bottlenecks.
- Make optimization tradeoffs in interviews.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [Performance Basics](01-performance-basics.md).

---
## Navigation

[⬅ Previous](../security/README.md) | [🏠 Home](../README.md) | [➡ Next](01-performance-basics.md)
