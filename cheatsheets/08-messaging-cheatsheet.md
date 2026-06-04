# Messaging Cheatsheet

## Purpose

Use this as fast revision after studying the detailed notes. It is intentionally compact, but every point should connect to a real architecture decision.

## Core Rules

- Queues distribute tasks to workers.
- Streams retain event history for replay.
- At-least-once delivery requires idempotent consumers.
- Consumer groups scale processing.
- Dead-letter queues need owners and replay plans.

## Decision Table

| Concept | Interview Use |
| --- | --- |
| Queues | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Pub-sub | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Streams | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Offsets | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| DLQs | Ask what problem it solves, what risk it adds, and how you would observe it in production. |

## Common Tradeoffs

| Choice | Improves | Costs |
| --- | --- | --- |
| Simple baseline | Speed, clarity, debuggability | Lower ceiling before next bottleneck |
| Cache or derived view | Read latency and backend load | Staleness and invalidation complexity |
| Queue or stream | Burst handling and decoupling | Delayed completion and duplicate handling |
| Partitioning | Write or storage scale | Routing, rebalancing, and hot-key risk |
| Stronger consistency | Correctness and user trust | Latency, coordination, or lower availability |

## Interview Moves

- Say the requirement before the component.
- Name the source of truth before derived stores.
- Explain one failure mode for every critical dependency.
- Tie scale choices to rough numbers.
- Close with the tradeoff you accepted.

## Mermaid Memory Map

```mermaid
mindmap
  root((Messaging))
    Requirements
    Data
    Scale
    Failure
    Security
    Observability
    Tradeoffs
```

## Mini Exercise

Use this cheatsheet to review one case study. Mark every cache, queue, database, and external dependency with the tradeoff it introduces.

---
## Navigation

[⬅ Previous](07-distributed-systems-cheatsheet.md) | [🏠 Home](../README.md) | [➡ Next](09-storage-cheatsheet.md)
