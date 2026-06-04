# Messaging Streaming Quiz

## How to Use This Quiz

Answer without looking at notes. Then read every explanation, including the questions you got right. The goal is to strengthen reasoning, not only recall terms.

## Questions

1. In messaging streaming, what should you clarify first?
   A. The user workflow and success criteria
   B. The newest database product
   C. The cloud vendor region
   D. The final class names
2. In messaging streaming, what does a source of truth mean?
   A. The durable place that owns correct state
   B. Any cache with recent data
   C. A dashboard screenshot
   D. A frontend field name
3. In messaging streaming, why use idempotency?
   A. To make retries safe from duplicate effects
   B. To make requests slower
   C. To avoid authentication
   D. To remove all databases
4. In messaging streaming, when is caching risky?
   A. When stale data can cause incorrect or unsafe actions
   B. When reads are repeated
   C. When data has a clear TTL
   D. When the cache key is stable
5. In messaging streaming, what does a queue improve?
   A. Burst smoothing and producer-consumer decoupling
   B. Immediate strong consistency
   C. Zero-latency processing
   D. Automatic security
6. In messaging streaming, what is a common scaling bottleneck?
   A. A hot key or partition receiving uneven traffic
   B. A well-distributed shard key
   C. A small static asset
   D. A documented API contract
7. In messaging streaming, why track p95 or p99 latency?
   A. Tail latency shapes real user experience under fanout and load
   B. It always equals average latency
   C. It replaces correctness checks
   D. It proves a database is relational
8. In messaging streaming, what should alerts represent?
   A. User-impacting symptoms or exhausted error budgets
   B. Every debug log line
   C. Only CPU temperature
   D. Only successful requests
9. In messaging streaming, what is least privilege?
   A. Giving services only the permissions they need
   B. Sharing one admin token everywhere
   C. Skipping authorization for internal APIs
   D. Encrypting only logs
10. In messaging streaming, how should tradeoffs be presented?
   A. State the benefit, cost, monitoring signal, and revisit condition
   B. Claim the design has no downside
   C. List tools alphabetically
   D. Avoid mentioning failure

## Answer Key and Explanations

1. **A. The user workflow and success criteria.** Explanation: Clarifying workflow and success criteria prevents technology-driven designs. In messaging streaming, this principle keeps the design tied to real requirements instead of memorized components.
2. **A. The durable place that owns correct state.** Explanation: Derived systems can be rebuilt; the source of truth owns correctness. In messaging streaming, this principle keeps the design tied to real requirements instead of memorized components.
3. **A. To make retries safe from duplicate effects.** Explanation: Retries happen in real systems, so unsafe operations need duplicate protection. In messaging streaming, this principle keeps the design tied to real requirements instead of memorized components.
4. **A. When stale data can cause incorrect or unsafe actions.** Explanation: Caching must define freshness and invalidation. In messaging streaming, this principle keeps the design tied to real requirements instead of memorized components.
5. **A. Burst smoothing and producer-consumer decoupling.** Explanation: Queues delay work and require retry handling. In messaging streaming, this principle keeps the design tied to real requirements instead of memorized components.
6. **A. A hot key or partition receiving uneven traffic.** Explanation: Average traffic can hide concentrated load. In messaging streaming, this principle keeps the design tied to real requirements instead of memorized components.
7. **A. Tail latency shapes real user experience under fanout and load.** Explanation: Tail latency exposes slow paths hidden by averages. In messaging streaming, this principle keeps the design tied to real requirements instead of memorized components.
8. **A. User-impacting symptoms or exhausted error budgets.** Explanation: Good alerts point to action and user impact. In messaging streaming, this principle keeps the design tied to real requirements instead of memorized components.
9. **A. Giving services only the permissions they need.** Explanation: Least privilege limits blast radius. In messaging streaming, this principle keeps the design tied to real requirements instead of memorized components.
10. **A. State the benefit, cost, monitoring signal, and revisit condition.** Explanation: Strong interviews make tradeoffs explicit and measurable. In messaging streaming, this principle keeps the design tied to real requirements instead of memorized components.

## Mini Exercise

Write one additional question about messaging streaming that tests tradeoff reasoning. Include the answer and explain why the tempting wrong answer is wrong.

---
## Navigation

[⬅ Previous](07-distributed-systems-quiz.md) | [🏠 Home](../README.md) | [➡ Next](09-storage-systems-quiz.md)
