# Caching Cheatsheet

## Intuition

Use this cheatsheet for fast recall after deeper study. Every line should trigger a design decision, a risk, and a production signal.

## Explanation

A cheatsheet is useful only if it compresses judgment, not if it replaces reasoning. Read each rule as a prompt to explain when to use it, what it makes worse, and how to validate it.

## Why It Matters

Cheatsheets matter when interviews are close because they keep important decisions visible without encouraging tool-first answers.

## Example

Pick one row, apply it to a case study, and state the requirement it protects, the failure it introduces, and the metric that would catch a bad choice.

## Purpose

Use this as fast revision after studying the detailed notes. It is intentionally compact, but every point should connect to a real architecture decision.

## Core Rules

- Cache hot expensive reads.
- Define cache key, TTL, and invalidation.
- Protect the source from stampedes.
- Do not trust stale cache for critical writes.
- Measure hit rate and stale-read impact.

## Decision Table

| Concept | Interview Use |
| --- | --- |
| Cache-aside | Use for read-heavy data with explicit miss, TTL, and invalidation behavior. |
| Write-through | Use when cache and store should update together at the cost of write latency. |
| Invalidation | Use to explain what event removes stale data and what happens if it is missed. |
| Eviction | Use to discuss memory pressure, hot keys, and cache replacement policy. |
| Distributed cache | Use for shared low-latency reads while naming partitioning, replication, and failure behavior. |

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
  root((Caching))
    Requirements
    Data
    Scale
    Failure
    Security
    Observability
    Tradeoffs
```

## Senior Review Questions

- Which requirement makes this concept necessary?
- What breaks first if the assumption behind it is wrong?
- Which user-facing metric and internal saturation signal would validate the choice?

## Common Mistakes

- Starting with tools before requirements.
- Skipping the source of truth or ownership boundary.
- Ignoring retries, stale data, overload, security, or observability.
- Failing to explain the tradeoff and the metric that would validate it.

## Mini Exercise

Use this cheatsheet to review one case study. Mark every cache, queue, database, and external dependency with the tradeoff it introduces.

## Interview Angle

Use this file to show judgment under constraints. Start from the user promise, make ownership explicit, choose the simplest viable design, and close with the risk and metric you would watch.

---
## Navigation

[⬅ Previous](04-database-cheatsheet.md) | [🏠 Home](../README.md) | [➡ Next](06-scalability-cheatsheet.md)
