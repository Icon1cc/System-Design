# Cloud Infrastructure Quiz

## Intuition

Use this quiz to expose gaps in reasoning, not only recall. A correct answer should still be connected to a workflow, owner, failure mode, and metric.

## Explanation

After answering, explain why the tempting wrong answer is attractive and what production failure it would create. That turns recall into design judgment.

## Why It Matters

Quizzes matter because shallow confidence is common in system design. The answer key should make you practice applying concepts under constraints.

## Example

For each missed question, rewrite it as a scenario from a case study and answer with a requirement, tradeoff, and signal.

## How to Use This Quiz

Answer without looking at notes. Then read every explanation, including the questions you got right. The goal is to strengthen reasoning, not only recall terms.

## Questions

1. In cloud infrastructure, what should you clarify first?
   A. The user workflow and success criteria
   B. The newest database product
   C. The cloud vendor region
   D. The final class names
2. In cloud infrastructure, what does a source of truth mean?
   A. The durable place that owns correct state
   B. Any cache with recent data
   C. A dashboard screenshot
   D. A frontend field name
3. In cloud infrastructure, why use idempotency?
   A. To make retries safe from duplicate effects
   B. To make requests slower
   C. To avoid authentication
   D. To remove all databases
4. In cloud infrastructure, when is caching risky?
   A. When stale data can cause incorrect or unsafe actions
   B. When reads are repeated
   C. When data has a clear TTL
   D. When the cache key is stable
5. In cloud infrastructure, what does a queue improve?
   A. Burst smoothing and producer-consumer decoupling
   B. Immediate strong consistency
   C. Zero-latency processing
   D. Automatic security
6. In cloud infrastructure, what is a common scaling bottleneck?
   A. A hot key or partition receiving uneven traffic
   B. A well-distributed shard key
   C. A small static asset
   D. A documented API contract
7. In cloud infrastructure, why track p95 or p99 latency?
   A. Tail latency shapes real user experience under fanout and load
   B. It always equals average latency
   C. It replaces correctness checks
   D. It proves a database is relational
8. In cloud infrastructure, what should alerts represent?
   A. User-impacting symptoms or exhausted error budgets
   B. Every debug log line
   C. Only CPU temperature
   D. Only successful requests
9. In cloud infrastructure, what is least privilege?
   A. Giving services only the permissions they need
   B. Sharing one admin token everywhere
   C. Skipping authorization for internal APIs
   D. Encrypting only logs
10. In cloud infrastructure, how should tradeoffs be presented?
   A. State the benefit, cost, monitoring signal, and revisit condition
   B. Claim the design has no downside
   C. List tools alphabetically
   D. Avoid mentioning failure

## Answer Key and Explanations

1. **A. The user workflow and success criteria.** Explanation: Clarifying workflow and success criteria prevents technology-driven designs. Use the workflow to anchor scope before picking databases, queues, caches, models, or regions.
2. **A. The durable place that owns correct state.** Explanation: Derived systems can be rebuilt; the source of truth owns correctness. Name the store or log that owns correctness; caches, indexes, and analytics are derived.
3. **A. To make retries safe from duplicate effects.** Explanation: Retries happen in real systems, so unsafe operations need duplicate protection. Attach idempotency to a request key and persisted outcome, not only to client behavior.
4. **A. When stale data can cause incorrect or unsafe actions.** Explanation: Caching must define freshness and invalidation. Define cache key, TTL, invalidation event, and user-visible stale behavior.
5. **A. Burst smoothing and producer-consumer decoupling.** Explanation: Queues delay work and require retry handling. Also describe ordering, duplicate handling, poison messages, and backlog alerts.
6. **A. A hot key or partition receiving uneven traffic.** Explanation: Average traffic can hide concentrated load. Use a partition key and load-shedding plan rather than relying on averages.
7. **A. Tail latency shapes real user experience under fanout and load.** Explanation: Tail latency exposes slow paths hidden by averages. Watch fanout, dependency tails, and queue wait because averages hide user pain.
8. **A. User-impacting symptoms or exhausted error budgets.** Explanation: Good alerts point to action and user impact. A good alert maps to an action, owner, and runbook.
9. **A. Giving services only the permissions they need.** Explanation: Least privilege limits blast radius. Scope service credentials and verify authorization at resource boundaries.
10. **A. State the benefit, cost, monitoring signal, and revisit condition.** Explanation: Strong interviews make tradeoffs explicit and measurable. State the accepted downside and the metric that would make you revisit it.

## Scenario Drill

**Question:** A regional failover works but costs spike. What do you inspect?

**Strong answer:** Autoscaling policy, overprovisioning, cross-region traffic, managed-service limits, and storage replication.

**Trap to avoid:** Do not answer with a product name or tool name before naming the workflow, owner, tradeoff, and signal.

## Common Mistakes

- Starting with tools before requirements.
- Skipping the source of truth or ownership boundary.
- Ignoring retries, stale data, overload, security, or observability.
- Failing to explain the tradeoff and the metric that would validate it.

## Mini Exercise

Write one additional question about cloud infrastructure that tests tradeoff reasoning. Include the answer and explain why the tempting wrong answer is wrong.

## Interview Angle

Use this file to show judgment under constraints. Start from the user promise, make ownership explicit, choose the simplest viable design, and close with the risk and metric you would watch.

---
## Navigation

[⬅ Previous](13-performance-quiz.md) | [🏠 Home](../README.md) | [➡ Next](15-hld-quiz.md)
