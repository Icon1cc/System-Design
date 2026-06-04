# Caching Choice For Interviews

## Intuition

Use this note to turn system design knowledge into interview behavior. The goal is to lead with structure while still adapting to the interviewer.

## Explanation

Practice each technique as an observable behavior: a clarification question, a scoped estimate, a source-of-truth statement, a bottleneck callout, or a tradeoff summary.

## Why It Matters

Interview prep matters because strong architecture knowledge can look weak if it arrives out of order, ignores follow-ups, or fails to communicate tradeoffs.

## Example

Answer a prompt out loud, then score whether you stated users, requirements, estimates, APIs, data ownership, failure mode, metric, and tradeoff.

## Purpose

This file turns system design knowledge into interview behavior. Use it to practice realistic prompts, not memorized diagrams.

## How to Practice

1. Read the question and answer out loud before looking at the strong answer.
2. State assumptions and requirements first.
3. Name the source of truth and the main data flow.
4. Explain one bottleneck, one failure mode, one security concern, and one observability signal.
5. Rewrite the weakest part of your answer.

## Interview Question Sections

### Interview Question 25: Design low-level classes for a rate limiter.

**Question:** Design low-level classes for a rate limiter.

**What interviewer is testing:** domain modeling, algorithm interfaces, time, and testability.

**Strong answer:** Model policy, algorithm interface, token bucket or sliding window state, decision result, clock abstraction, repository, and service. Keep state updates atomic.

**Weak answer:** Put all logic in one controller function.

**Follow-up questions:**

- How do you swap algorithms?
- How do you test time?
- How do counters persist?

**Common traps:** Making time a hidden global dependency.

### Interview Question 26: Design a notification system.

**Question:** Design a notification system.

**What interviewer is testing:** channel abstraction, preferences, retries, templates, and provider isolation.

**Strong answer:** Model templates, preferences, notification records, delivery attempts, channel senders, queues by channel, and provider failover. Make delivery idempotent.

**Weak answer:** Call email providers directly from every product service.

**Follow-up questions:**

- How do users opt out?
- How do you avoid duplicate sends?
- How do SMS limits work?

**Common traps:** Ignoring preferences during retries.

### Interview Question 27: Design feature flags.

**Question:** Design feature flags.

**What interviewer is testing:** configuration safety, rollout, targeting, and rollback.

**Strong answer:** Store typed flag definitions, evaluate with user context, roll out gradually, audit changes, cache configs safely, and provide emergency rollback.

**Weak answer:** Use environment variables and redeploy for every flag.

**Follow-up questions:**

- How do you prevent bad config?
- How do you target tenants?
- How do you evaluate flags offline?

**Common traps:** Letting flags become permanent hidden complexity.

### Interview Question 28: Design logging and metrics ingestion.

**Question:** Design logging and metrics ingestion.

**What interviewer is testing:** high-throughput writes, partitioning, retention, cardinality, and query cost.

**Strong answer:** Use ingestion gateways, streams, tenant and time partitioning, hot and cold storage, selected indexes, quotas, and ingestion-lag monitoring.

**Weak answer:** Store every log in one relational table forever.

**Follow-up questions:**

- How do you control cardinality?
- How do you query recent errors?
- What can you drop under overload?

**Common traps:** Letting one tenant exhaust shared capacity.


## Answer Calibration Rubric

| Signal | Calibration |
|---|---|
| What interviewer is testing | Can the candidate use caching without breaking correctness? |
| Strong answer | Strong candidates define keys, TTLs, invalidation, stale meaning, and purge paths. |
| Weak answer | Weak candidates add Redis everywhere. |
| Common trap | Trap: caching authorization-sensitive or financial state blindly. |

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

Use this file to show judgment under constraints. Start from the user promise, make ownership explicit, choose the simplest viable design, and close with the risk and metric you would watch.

---
## Navigation

[⬅ Previous](06-database-choice-for-interviews.md) | [🏠 Home](../README.md) | [➡ Next](08-scaling-choice-for-interviews.md)
