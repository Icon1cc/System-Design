# Scalability

## Overview

Load balancing, horizontal and vertical scaling, autoscaling, backpressure, bottlenecks, capacity, and hot partitions.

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

- [What Is Scalability](01-what-is-scalability.md)
- [Load Balancing](02-load-balancing.md)
- [Horizontal Scaling](03-horizontal-scaling.md)
- [Vertical Scaling](04-vertical-scaling.md)
- [Autoscaling](05-autoscaling.md)
- [Backpressure](06-backpressure.md)
- [Bottleneck Analysis](07-bottleneck-analysis.md)
- [Capacity Planning](08-capacity-planning.md)
- [Hot Partitions](09-hot-partitions.md)
- [Scaling Read Heavy Systems](10-scaling-read-heavy-systems.md)
- [Scaling Write Heavy Systems](11-scaling-write-heavy-systems.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../caching/README.md) | [🏠 Home](../README.md) | [➡ Next](01-what-is-scalability.md)
