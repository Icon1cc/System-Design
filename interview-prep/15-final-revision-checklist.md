# Final Revision Checklist

## Purpose

This file turns system design knowledge into interview behavior. Use it to practice realistic prompts, not memorized diagrams.

## How to Practice

1. Read the question and answer out loud before looking at the strong answer.
2. State assumptions and requirements first.
3. Name the source of truth and the main data flow.
4. Explain one bottleneck, one failure mode, one security concern, and one observability signal.
5. Rewrite the weakest part of your answer.

## Interview Question Sections

### Interview Question 57: Estimate capacity for a social feed.

**Question:** Estimate capacity for a social feed.

**What interviewer is testing:** back-of-envelope math that changes architecture.

**Strong answer:** Estimate DAU, posts per user, reads per user, peak multiplier, payload size, storage growth, and fanout. Use numbers to justify timeline caches and hybrid fanout.

**Weak answer:** Use random large numbers that do not affect decisions.

**Follow-up questions:**

- Which estimate changes the design?
- What is peak QPS?
- How much storage grows daily?

**Common traps:** Doing math for show rather than design.

### Interview Question 58: Draw an architecture diagram in an interview.

**Question:** Draw an architecture diagram in an interview.

**What interviewer is testing:** communication, ownership, synchronous and asynchronous boundaries.

**Strong answer:** Draw clients, edge, services, caches, stores, queues, and external dependencies. Label source of truth, read path, write path, and async boundaries.

**Weak answer:** Draw boxes without arrows or ownership.

**Follow-up questions:**

- Where is the source of truth?
- Which arrows are synchronous?
- What fails first?

**Common traps:** Vague boxes such as "manager" or "processor."

### Interview Question 59: Handle a follow-up that changes consistency requirements.

**Question:** Handle a follow-up that changes consistency requirements.

**What interviewer is testing:** adaptability and tradeoff reasoning.

**Strong answer:** Restate the new constraint, identify which assumption broke, modify the smallest affected part, and explain the new latency, availability, or complexity cost.

**Weak answer:** Defend the original design no matter what changed.

**Follow-up questions:**

- What if traffic is 100x?
- What if writes need strong consistency?
- What if one region fails?

**Common traps:** Changing every component instead of the affected boundary.

### Interview Question 60: Identify senior signals in a system design interview.

**Question:** Identify senior signals in a system design interview.

**What interviewer is testing:** judgment, operational awareness, and simplicity.

**Strong answer:** Senior signals include scoping, data ownership, failure planning, migration paths, cost awareness, security, observability, and knowing what not to build.

**Weak answer:** Add every advanced component to look impressive.

**Follow-up questions:**

- What would you build first?
- What would you postpone?
- How would you operate it?

**Common traps:** Confusing complexity with seniority.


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

[⬅ Previous](14-red-flags-in-system-design-interviews.md) | [🏠 Home](../README.md) | [➡ Next](../mocks/01-url-shortener-mock.md)
