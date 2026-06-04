# Cloud Infrastructure Quiz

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

1. **A. The user workflow and success criteria.** Explanation: Clarifying workflow and success criteria prevents technology-driven designs. In cloud infrastructure, this principle keeps the design tied to real requirements instead of memorized components.
2. **A. The durable place that owns correct state.** Explanation: Derived systems can be rebuilt; the source of truth owns correctness. In cloud infrastructure, this principle keeps the design tied to real requirements instead of memorized components.
3. **A. To make retries safe from duplicate effects.** Explanation: Retries happen in real systems, so unsafe operations need duplicate protection. In cloud infrastructure, this principle keeps the design tied to real requirements instead of memorized components.
4. **A. When stale data can cause incorrect or unsafe actions.** Explanation: Caching must define freshness and invalidation. In cloud infrastructure, this principle keeps the design tied to real requirements instead of memorized components.
5. **A. Burst smoothing and producer-consumer decoupling.** Explanation: Queues delay work and require retry handling. In cloud infrastructure, this principle keeps the design tied to real requirements instead of memorized components.
6. **A. A hot key or partition receiving uneven traffic.** Explanation: Average traffic can hide concentrated load. In cloud infrastructure, this principle keeps the design tied to real requirements instead of memorized components.
7. **A. Tail latency shapes real user experience under fanout and load.** Explanation: Tail latency exposes slow paths hidden by averages. In cloud infrastructure, this principle keeps the design tied to real requirements instead of memorized components.
8. **A. User-impacting symptoms or exhausted error budgets.** Explanation: Good alerts point to action and user impact. In cloud infrastructure, this principle keeps the design tied to real requirements instead of memorized components.
9. **A. Giving services only the permissions they need.** Explanation: Least privilege limits blast radius. In cloud infrastructure, this principle keeps the design tied to real requirements instead of memorized components.
10. **A. State the benefit, cost, monitoring signal, and revisit condition.** Explanation: Strong interviews make tradeoffs explicit and measurable. In cloud infrastructure, this principle keeps the design tied to real requirements instead of memorized components.

## Mini Exercise

Write one additional question about cloud infrastructure that tests tradeoff reasoning. Include the answer and explain why the tempting wrong answer is wrong.

---
## Navigation

[⬅ Previous](13-performance-quiz.md) | [🏠 Home](../README.md) | [➡ Next](15-hld-quiz.md)
