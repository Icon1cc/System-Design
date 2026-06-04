# Observability Cheatsheet

## Purpose

Use this as fast revision after studying the detailed notes. It is intentionally compact, but every point should connect to a real architecture decision.

## Core Rules

- Metrics show trends and saturation.
- Logs explain important events.
- Traces show request critical paths.
- Alerts should be actionable and symptom-based.
- Dashboards should answer operational questions.

## Decision Table

| Concept | Interview Use |
| --- | --- |
| Logs | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Metrics | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Traces | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Alerts | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| Dashboards | Ask what problem it solves, what risk it adds, and how you would observe it in production. |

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
  root((Observability))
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

[⬅ Previous](10-reliability-cheatsheet.md) | [🏠 Home](../README.md) | [➡ Next](12-security-cheatsheet.md)
