# LLD Cheatsheet

## Purpose

Use this as fast revision after studying the detailed notes. It is intentionally compact, but every point should connect to a real architecture decision.

## Core Rules

- Assign behavior to the class that owns the invariant.
- Keep controllers thin.
- Depend on interfaces for volatile integrations.
- Use sequence diagrams for critical flows.
- Test invalid states and concurrency.

## Decision Table

| Concept | Interview Use |
| --- | --- |
| Classes | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Interfaces | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| SOLID | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Patterns | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Concurrency | Ask what problem it solves, what risk it adds, and how you would observe it in production. |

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
  root((LLD))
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

[⬅ Previous](13-hld-cheatsheet.md) | [🏠 Home](../README.md) | [➡ Next](15-interview-cheatsheet.md)
