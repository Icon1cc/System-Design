# Tradeoff Discussion

## Intuition

Tradeoff Discussion is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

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


## Answer Calibration Rubric

| Signal | Calibration |
|---|---|
| What interviewer is testing | Can the candidate name what gets worse? |
| Strong answer | Strong candidates compare options against latency, consistency, cost, operability, and risk. |
| Weak answer | Weak candidates list pros and cons without choosing. |
| Common trap | Trap: refusing to make a decision. |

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

[⬅ Previous](08-scaling-choice-for-interviews.md) | [🏠 Home](../README.md) | [➡ Next](10-how-to-draw-architecture.md)
