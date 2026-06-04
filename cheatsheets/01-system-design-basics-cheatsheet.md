# System Design Basics Cheatsheet

## Purpose

Use this as fast revision after studying the detailed notes. It is intentionally compact, but every point should connect to a real architecture decision.

## Core Rules

- Start from the user workflow.
- Name the source of truth.
- Draw read and write paths.
- Estimate only numbers that change design.
- Discuss failure before optimization.

## Decision Table

| Concept | Interview Use |
| --- | --- |
| Requirements | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Data ownership | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Bottlenecks | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Tradeoffs | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Operations | Ask what problem it solves, what risk it adds, and how you would observe it in production. |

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
  root((System Design Basics))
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

[⬅ Previous](../quizzes/20-final-review-quiz.md) | [🏠 Home](../README.md) | [➡ Next](02-networking-cheatsheet.md)
