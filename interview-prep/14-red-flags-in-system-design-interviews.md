# Red Flags in System Design Interviews

## Purpose

Red Flags in System Design Interviews is a focused interview skill. It helps you convert architecture knowledge into a clear spoken design under time pressure.

## Beginner-Friendly Intuition

A system design interview is a structured conversation, not a trivia contest. Your job is to discover the problem, make reasonable assumptions, design a system that satisfies the most important requirements, and explain the tradeoffs clearly.

## Practical Framework

1. Clarify the product workflow and the users.
2. Separate functional requirements from non-functional requirements.
3. Estimate scale only deeply enough to influence design.
4. Define APIs and data models before naming infrastructure.
5. Draw the high-level design and explain data flow.
6. Discuss bottlenecks, failures, security, and observability.
7. Summarize tradeoffs and possible next iterations.

## Common Mistakes

- Treating the interview as a memorized case study recital.
- Spending too long on calculations that do not affect the architecture.
- Adding every possible component instead of solving the stated problem.
- Failing to explain why a tradeoff is acceptable.

## Interview Question Sections


### Interview Question 1: How would you reason about red flags in system design interviews?

**Question:** Design a system where red flags in system design interviews is the main architectural concern.

**What interviewer is testing:** The interviewer wants to see whether you clarify requirements, estimate scale, choose data and communication patterns deliberately, and explain tradeoffs under failure.

**Strong answer:** Start by defining functional and non-functional requirements. State assumptions, estimate traffic, draw the main components, explain the data model, then discuss scaling, reliability, observability, and security. Tie each technology choice to a requirement.

**Weak answer:** Immediately name a database, cache, or queue without explaining the user workflow, data ownership, or failure behavior.

**Follow-up questions:** What changes at 10 times the traffic? Which operation needs strong consistency? How would you detect a bad deployment? What would you simplify for a first version?

**Common traps:** Over-indexing on one technology, skipping capacity estimation, ignoring idempotency, and forgetting user-visible failure modes.

### Interview Question 2: How would you reason about red flags in system design interviews?

**Question:** Design a system where red flags in system design interviews is the main architectural concern.

**What interviewer is testing:** The interviewer wants to see whether you clarify requirements, estimate scale, choose data and communication patterns deliberately, and explain tradeoffs under failure.

**Strong answer:** Start by defining functional and non-functional requirements. State assumptions, estimate traffic, draw the main components, explain the data model, then discuss scaling, reliability, observability, and security. Tie each technology choice to a requirement.

**Weak answer:** Immediately name a database, cache, or queue without explaining the user workflow, data ownership, or failure behavior.

**Follow-up questions:** What changes at 10 times the traffic? Which operation needs strong consistency? How would you detect a bad deployment? What would you simplify for a first version?

**Common traps:** Over-indexing on one technology, skipping capacity estimation, ignoring idempotency, and forgetting user-visible failure modes.

### Interview Question 3: How would you reason about red flags in system design interviews?

**Question:** Design a system where red flags in system design interviews is the main architectural concern.

**What interviewer is testing:** The interviewer wants to see whether you clarify requirements, estimate scale, choose data and communication patterns deliberately, and explain tradeoffs under failure.

**Strong answer:** Start by defining functional and non-functional requirements. State assumptions, estimate traffic, draw the main components, explain the data model, then discuss scaling, reliability, observability, and security. Tie each technology choice to a requirement.

**Weak answer:** Immediately name a database, cache, or queue without explaining the user workflow, data ownership, or failure behavior.

**Follow-up questions:** What changes at 10 times the traffic? Which operation needs strong consistency? How would you detect a bad deployment? What would you simplify for a first version?

**Common traps:** Over-indexing on one technology, skipping capacity estimation, ignoring idempotency, and forgetting user-visible failure modes.


## Mini Exercise

Pick one case study and explain it in seven minutes. Record yourself or write the transcript. Remove every sentence that names a technology without explaining the requirement it serves.

## Mermaid Diagram

```mermaid
flowchart LR
    Clarify[Clarify requirements] --> Estimate[Estimate scale]
    Estimate --> APIs[Define APIs]
    APIs --> Data[Model data]
    Data --> Design[Draw architecture]
    Design --> Tradeoffs[Discuss tradeoffs]
    Tradeoffs --> Summary[Summarize clearly]
```

---
## Navigation

[⬅ Previous](13-senior-engineer-signals.md) | [🏠 Home](../README.md) | [➡ Next](15-final-revision-checklist.md)
