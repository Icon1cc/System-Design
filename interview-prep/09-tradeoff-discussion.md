# Tradeoff Discussion

## Purpose

This file turns system design knowledge into interview behavior. Use it to practice realistic prompts, not memorized diagrams.

## How to Practice

1. Read the question and answer out loud before looking at the strong answer.
2. State assumptions and requirements first.
3. Name the source of truth and the main data flow.
4. Explain one bottleneck, one failure mode, one security concern, and one observability signal.
5. Rewrite the weakest part of your answer.

## Interview Question Sections

### Interview Question 33: Design a distributed cache.

**Question:** Design a distributed cache.

**What interviewer is testing:** consistent hashing, replication, hot keys, node churn, and stampede protection.

**Strong answer:** Use consistent hashing or proxy routing, replicate important keys, handle node joins/leaves, apply TTLs, and protect the database from mass misses.

**Weak answer:** Use one cache node and assume it scales.

**Follow-up questions:**

- How do nodes join?
- How do you handle hot keys?
- What happens after cache flush?

**Common traps:** Ignoring stampedes after cache loss.

### Interview Question 34: Design backpressure for an overloaded service.

**Question:** Design backpressure for an overloaded service.

**What interviewer is testing:** overload control, bounded queues, load shedding, and client behavior.

**Strong answer:** Define saturation signals, bound queues, shed low-priority requests, return explicit errors or slow producers, and recover gradually.

**Weak answer:** Accept all requests until the process crashes.

**Follow-up questions:**

- Which requests drop first?
- What signal triggers backpressure?
- How should clients retry?

**Common traps:** Letting retries bypass backpressure.

### Interview Question 35: Design audit logs.

**Question:** Design audit logs.

**What interviewer is testing:** security, integrity, retention, and queryability.

**Strong answer:** Record actor, resource, action, timestamp, outcome, and correlation ID for sensitive actions. Store append-only logs with access control and retention.

**Weak answer:** Log only errors and skip successful sensitive reads.

**Follow-up questions:**

- Who can read audit logs?
- How are logs protected?
- How long are they retained?

**Common traps:** Including secrets in audit payloads.

### Interview Question 36: Migrate a monolith to microservices.

**Question:** Migrate a monolith to microservices.

**What interviewer is testing:** incremental migration, boundaries, data ownership, and rollback.

**Strong answer:** Use strangler pattern, choose a clear capability, route a slice to the new service, migrate data carefully, verify parity, and retire old paths gradually.

**Weak answer:** Rewrite the whole system at once.

**Follow-up questions:**

- Which service comes first?
- How do you migrate data?
- How do you roll back?

**Common traps:** Splitting code while keeping shared mutable data.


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

[⬅ Previous](08-scaling-choice-for-interviews.md) | [🏠 Home](../README.md) | [➡ Next](10-how-to-draw-architecture.md)
