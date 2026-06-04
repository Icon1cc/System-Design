# Performance

## Overview

Latency budgets, throughput, profiling, database speed, cache performance, network performance, tail latency, and tests.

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

## Senior Review Lens

- Optimize the percentile that matters to users, not the easiest average.
- Separate CPU, memory, disk, network, lock contention, queueing, and dependency latency.
- A senior answer states the measurement plan before proposing the optimization.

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

- [Performance Basics](01-performance-basics.md)
- [Latency Budgeting](02-latency-budgeting.md)
- [Throughput Optimization](03-throughput-optimization.md)
- [Profiling](04-profiling.md)
- [Database Performance](05-database-performance.md)
- [Cache Performance](06-cache-performance.md)
- [Network Performance](07-network-performance.md)
- [Tail Latency](08-tail-latency.md)
- [Performance Testing](09-performance-testing.md)
- [Performance Interview Patterns](10-performance-interview-patterns.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../security/README.md) | [🏠 Home](../README.md) | [➡ Next](01-performance-basics.md)
