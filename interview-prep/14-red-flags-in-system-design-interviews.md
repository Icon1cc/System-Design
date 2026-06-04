# Red Flags In System Design Interviews

## Intuition

Red Flags In System Design Interviews is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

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

### Interview Question 53: Design autocomplete search.

**Question:** Design autocomplete search.

**What interviewer is testing:** prefix indexing, ranking, hot prefixes, freshness, and abuse.

**Strong answer:** Use prefix index or trie/FST, query popularity events, ranking, hot-prefix cache, async updates, and filtering for abuse or unsafe suggestions.

**Weak answer:** Run full text search from scratch on each keystroke.

**Follow-up questions:**

- How do you update trending terms?
- How do you handle hot prefixes?
- How do you filter unsafe suggestions?

**Common traps:** Ignoring latency per keystroke.

### Interview Question 54: Explain API pagination design.

**Question:** Explain API pagination design.

**What interviewer is testing:** large collections, stable ordering, indexes, and cursor safety.

**Strong answer:** Use cursor pagination with deterministic sort keys, bounded page size, filter validation, and indexes matching filters and order.

**Weak answer:** Return all rows or rely on offset forever.

**Follow-up questions:**

- What is inside the cursor?
- How do deletes affect pages?
- How do filters affect indexes?

**Common traps:** Sorting without a deterministic tie-breaker.

### Interview Question 55: Design disaster recovery for a database-backed service.

**Question:** Design disaster recovery for a database-backed service.

**What interviewer is testing:** RTO, RPO, backups, replication, restore testing, and runbooks.

**Strong answer:** Define RTO/RPO, schedule backups, replicate critical data, test restores, document failover, monitor backup freshness, and practice failback.

**Weak answer:** Assume the cloud provider makes recovery automatic.

**Follow-up questions:**

- How often do you test restore?
- What data can be lost?
- How do you fail back?

**Common traps:** Never testing backup restoration.

### Interview Question 56: Design authorization for a multi-tenant SaaS app.

**Question:** Design authorization for a multi-tenant SaaS app.

**What interviewer is testing:** tenant isolation, policy checks, query safety, and audit logs.

**Strong answer:** Carry tenant context through every request, enforce tenant filters at data boundaries, apply resource policies, use least privilege, and audit sensitive reads and writes.

**Weak answer:** Authenticate once and trust all downstream queries.

**Follow-up questions:**

- How do you prevent missing tenant filters?
- How do service accounts work?
- What gets audited?

**Common traps:** Relying on frontend tenant IDs.


## Answer Calibration Rubric

| Signal | Calibration |
|---|---|
| What interviewer is testing | Can the candidate avoid behaviors that reduce trust? |
| Strong answer | Strong candidates are explicit about assumptions, uncertainty, and tradeoffs. |
| Weak answer | Weak candidates overstate certainty and skip failure modes. |
| Common trap | Trap: sounding confident while the design has no correctness boundary. |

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

[⬅ Previous](13-senior-engineer-signals.md) | [🏠 Home](../README.md) | [➡ Next](15-final-revision-checklist.md)
