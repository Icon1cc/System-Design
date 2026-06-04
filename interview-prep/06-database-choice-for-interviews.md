# Database Choice For Interviews

## Intuition

Database Choice For Interviews is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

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

### Interview Question 21: Estimate capacity for a social feed.

**Question:** Estimate capacity for a social feed.

**What interviewer is testing:** back-of-envelope math that changes architecture.

**Strong answer:** Estimate DAU, posts per user, reads per user, peak multiplier, payload size, storage growth, and fanout. Use numbers to justify timeline caches and hybrid fanout.

**Weak answer:** Use random large numbers that do not affect decisions.

**Follow-up questions:**

- Which estimate changes the design?
- What is peak QPS?
- How much storage grows daily?

**Common traps:** Doing math for show rather than design.

### Interview Question 22: Draw an architecture diagram in an interview.

**Question:** Draw an architecture diagram in an interview.

**What interviewer is testing:** communication, ownership, synchronous and asynchronous boundaries.

**Strong answer:** Draw clients, edge, services, caches, stores, queues, and external dependencies. Label source of truth, read path, write path, and async boundaries.

**Weak answer:** Draw boxes without arrows or ownership.

**Follow-up questions:**

- Where is the source of truth?
- Which arrows are synchronous?
- What fails first?

**Common traps:** Vague boxes such as "manager" or "processor."

### Interview Question 23: Handle a follow-up that changes consistency requirements.

**Question:** Handle a follow-up that changes consistency requirements.

**What interviewer is testing:** adaptability and tradeoff reasoning.

**Strong answer:** Restate the new constraint, identify which assumption broke, modify the smallest affected part, and explain the new latency, availability, or complexity cost.

**Weak answer:** Defend the original design no matter what changed.

**Follow-up questions:**

- What if traffic is 100x?
- What if writes need strong consistency?
- What if one region fails?

**Common traps:** Changing every component instead of the affected boundary.

### Interview Question 24: Identify senior signals in a system design interview.

**Question:** Identify senior signals in a system design interview.

**What interviewer is testing:** judgment, operational awareness, and simplicity.

**Strong answer:** Senior signals include scoping, data ownership, failure planning, migration paths, cost awareness, security, observability, and knowing what not to build.

**Weak answer:** Add every advanced component to look impressive.

**Follow-up questions:**

- What would you build first?
- What would you postpone?
- How would you operate it?

**Common traps:** Confusing complexity with seniority.


## Answer Calibration Rubric

| Signal | Calibration |
|---|---|
| What interviewer is testing | Can the candidate map access patterns and invariants to storage? |
| Strong answer | Strong candidates name source of truth, indexes, consistency, and derived stores. |
| Weak answer | Weak candidates pick SQL or NoSQL by slogan. |
| Common trap | Trap: ignoring migration, backfill, and rebuild paths. |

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

[⬅ Previous](05-api-design-for-interviews.md) | [🏠 Home](../README.md) | [➡ Next](07-caching-choice-for-interviews.md)
