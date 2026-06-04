# Capacity Estimation

## Intuition

Capacity Estimation is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

## Explanation

This topic connects requirements, data flow, ownership, scale, failure handling, and operational signals. Treat each section as a way to justify a design decision instead of naming technology by habit.

## Why It Matters

This matters because system design interviews and production reviews both reward clear tradeoff reasoning. A useful answer explains what improves, what gets worse, and how the system will be measured after launch.

## Example

Trace one request through the normal path, then trace the same request through a retry, cache miss, overloaded dependency, or partial failure. The second trace usually reveals the real design tradeoff.

## Purpose

This file turns system design knowledge into interview behavior. Use it to practice realistic prompts, not memorized diagrams.

## How to Practice

1. Read the question and answer out loud before looking at the strong answer.
2. State assumptions and requirements first.
3. Name the source of truth and the main data flow.
4. Explain one bottleneck, one failure mode, one security concern, and one observability signal.
5. Rewrite the weakest part of your answer.

## Interview Question Sections

### Interview Question 9: Design an LLM agent platform.

**Question:** Design an LLM agent platform.

**What interviewer is testing:** tool permissions, run state, budgets, safety, memory, and auditability.

**Strong answer:** Use agent definitions, run state store, planner, tool router, sandboxed execution, approval gates, memory, budget limits, and evaluation logs. Make tool calls bounded and auditable.

**Weak answer:** Let the model call arbitrary tools with admin credentials.

**Follow-up questions:**

- How do you stop runaway loops?
- How do approvals work?
- How do you replay a failed run?

**Common traps:** Confusing model output with trusted authorization.

### Interview Question 10: Choose between SQL and NoSQL for a workload.

**Question:** Choose between SQL and NoSQL for a workload.

**What interviewer is testing:** access patterns, constraints, transactions, consistency, and operations.

**Strong answer:** Start with reads, writes, invariants, and scale. Use SQL for relationships, constraints, and transactions. Use NoSQL only when the dominant access pattern or scale justifies it.

**Weak answer:** Say NoSQL scales and SQL does not without a workload.

**Follow-up questions:**

- What would you choose for a ledger?
- What about sessions?
- Can one system use both?

**Common traps:** Choosing storage from popularity instead of access pattern.

### Interview Question 11: Explain cache invalidation for a product page.

**Question:** Explain cache invalidation for a product page.

**What interviewer is testing:** freshness, source of truth, write path, TTLs, and stampede protection.

**Strong answer:** Define cache keys, TTLs, write invalidation events, versioned keys where possible, and source-of-truth validation for critical actions such as checkout.

**Weak answer:** Cache every response with a random TTL.

**Follow-up questions:**

- What data must never be stale?
- What if invalidation is lost?
- How do you prevent stampedes?

**Common traps:** Caching price or authorization without revalidation.

### Interview Question 12: Scale a write-heavy event ingestion system.

**Question:** Scale a write-heavy event ingestion system.

**What interviewer is testing:** partitioning, batching, backpressure, idempotency, and write amplification.

**Strong answer:** Partition by tenant or event key, reduce secondary indexes, batch writes, use streams, apply backpressure, deduplicate events, and monitor per-partition load.

**Weak answer:** Add read replicas and hope writes improve.

**Follow-up questions:**

- What shard key would you use?
- How do you handle hot tenants?
- What can be dropped under overload?

**Common traps:** Forgetting indexes and replication increase write cost.


## Answer Calibration Rubric

| Signal | Calibration |
|---|---|
| What interviewer is testing | Can the candidate use rough math to change architecture? |
| Strong answer | Strong candidates estimate peak QPS, storage, bandwidth, fanout, and dominant resource. |
| Weak answer | Weak candidates calculate many numbers that do not affect the design. |
| Common trap | Trap: forgetting peak load and payload size. |

Use this rubric after each timed answer. If the answer does not include a requirement, source of truth, bottleneck, failure mode, and metric, it is not yet interview-ready.

## Practice Diagram

```mermaid
flowchart LR
    Prompt[Prompt] --> Clarify[Clarify]
    Clarify --> Data[Data model]
    Data --> Architecture[Architecture]
    Architecture --> DeepDive[Deep dive]
    DeepDive --> Tradeoffs[Tradeoffs]
    Tradeoffs --> Summary[Summary]
```

## Common Mistakes

- Starting with tools before requirements.
- Skipping the source of truth or ownership boundary.
- Ignoring retries, stale data, overload, security, or observability.
- Failing to explain the tradeoff and the metric that would validate it.

## Mini Exercise

Pick one question and answer it in seven minutes. Then write a three-sentence closing summary that names the tradeoff you accepted.

## Interview Angle

Use this topic to show judgment under constraints. Start from requirements, explain the mechanism, name the tradeoff, and state the metric or failure mode you would watch.

---
## Navigation

[⬅ Previous](02-requirements-gathering.md) | [🏠 Home](../README.md) | [➡ Next](04-back-of-the-envelope-calculations.md)
