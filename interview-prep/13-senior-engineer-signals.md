# Senior Engineer Signals

## Purpose

This file turns system design knowledge into interview behavior. Use it to practice realistic prompts, not memorized diagrams.

## How to Practice

1. Read the question and answer out loud before looking at the strong answer.
2. State assumptions and requirements first.
3. Name the source of truth and the main data flow.
4. Explain one bottleneck, one failure mode, one security concern, and one observability signal.
5. Rewrite the weakest part of your answer.

## Interview Question Sections

### Interview Question 49: Design observability for a new checkout service.

**Question:** Design observability for a new checkout service.

**What interviewer is testing:** metrics, logs, traces, alerts, dashboards, and runbooks.

**Strong answer:** Track request rate, success rate, p95/p99 latency, dependency errors, payment provider latency, queue depth, and idempotency conflicts. Log state transitions and propagate trace IDs.

**Weak answer:** Add print logs everywhere.

**Follow-up questions:**

- Which alert pages a human?
- What is the dashboard top row?
- How do traces cross queues?

**Common traps:** Alerting on causes before user symptoms.

### Interview Question 50: Handle retries safely in an unreliable network.

**Question:** Handle retries safely in an unreliable network.

**What interviewer is testing:** timeouts, backoff, jitter, idempotency, and retry storms.

**Strong answer:** Set deadlines, retry only transient failures, use exponential backoff with jitter, make writes idempotent, and stop using retry budgets or circuit breakers.

**Weak answer:** Retry every failure immediately forever.

**Follow-up questions:**

- Which errors are retryable?
- How do you prevent duplicate writes?
- What if the dependency is overloaded?

**Common traps:** Retries that amplify outages.

### Interview Question 51: Choose a shard key for a multi-tenant database.

**Question:** Choose a shard key for a multi-tenant database.

**What interviewer is testing:** distribution, locality, tenant skew, hot partitions, and resharding.

**Strong answer:** Choose a key that spreads load while preserving common query locality. Consider tenant size, time ranges, celebrity users, and future resharding.

**Weak answer:** Use auto-increment IDs for every workload.

**Follow-up questions:**

- What if one tenant is huge?
- How do range queries work?
- How do you reshard?

**Common traps:** Optimizing distribution while destroying query locality.

### Interview Question 52: Design a multi-region architecture.

**Question:** Design a multi-region architecture.

**What interviewer is testing:** latency, availability, data ownership, replication, failover, and conflicts.

**Strong answer:** Classify data by consistency need, choose active-passive or active-active, route users regionally, replicate asynchronously where safe, and define failover and conflict rules.

**Weak answer:** Deploy the same database everywhere and assume consistency is solved.

**Follow-up questions:**

- Which writes are regional?
- What are RTO and RPO?
- How do you handle conflicts?

**Common traps:** Ignoring data residency and replica lag.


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

## Mini Exercise

Pick one question and answer it in seven minutes. Then write a three-sentence closing summary that names the tradeoff you accepted.

---
## Navigation

[⬅ Previous](12-common-big-tech-patterns.md) | [🏠 Home](../README.md) | [➡ Next](14-red-flags-in-system-design-interviews.md)
