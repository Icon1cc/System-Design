# Networking Cheatsheet

## Intuition

Networking Cheatsheet is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

## Explanation

This topic connects requirements, data flow, ownership, scale, failure handling, and operational signals. Treat each section as a way to justify a design decision instead of naming technology by habit.

## Why It Matters

This matters because system design interviews and production reviews both reward clear tradeoff reasoning. A useful answer explains what improves, what gets worse, and how the system will be measured after launch.

## Example

Trace one request through the normal path, then trace the same request through a retry, cache miss, overloaded dependency, or partial failure. The second trace usually reveals the real design tradeoff.

## Purpose

Use this as fast revision after studying the detailed notes. It is intentionally compact, but every point should connect to a real architecture decision.

## Core Rules

- DNS maps names to addresses and can be cached.
- TCP gives ordered reliability; UDP gives lower overhead.
- HTTPS uses TLS for confidentiality and integrity.
- Proxies and load balancers add routing and policy layers.
- CDNs reduce latency and origin load for cacheable content.

## Decision Table

| Concept | Interview Use |
| --- | --- |
| DNS | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| TCP/UDP | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| HTTP/HTTPS | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| TLS | Ask what problem it solves, what risk it adds, and how you would observe it in production. |
| CDN | Ask what problem it solves, what risk it adds, and how you would observe it in production. |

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
  root((Networking))
    Requirements
    Data
    Scale
    Failure
    Security
    Observability
    Tradeoffs
```

## Common Mistakes

- Starting with tools before requirements.
- Skipping the source of truth or ownership boundary.
- Ignoring retries, stale data, overload, security, or observability.
- Failing to explain the tradeoff and the metric that would validate it.

## Mini Exercise

Use this cheatsheet to review one case study. Mark every cache, queue, database, and external dependency with the tradeoff it introduces.

## Interview Angle

Use this topic to show judgment under constraints. Start from requirements, explain the mechanism, name the tradeoff, and state the metric or failure mode you would watch.

---
## Navigation

[⬅ Previous](01-system-design-basics-cheatsheet.md) | [🏠 Home](../README.md) | [➡ Next](03-api-design-cheatsheet.md)
