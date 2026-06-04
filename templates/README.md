# Templates

## Overview

Reusable worksheets for interviews, HLD, LLD, capacity estimates, APIs, data models, tradeoffs, case studies, mocks, and ADRs.

## Why This Folder Matters

This folder turns broad system design knowledge into concrete decisions. Study it by connecting each topic to a user workflow, a source of truth, a scaling limit, a failure mode, and an operational signal.

## How to Study

1. Read the files in numeric order.
2. Explain each topic out loud without looking at the notes.
3. Draw the main data flow or decision flow.
4. Complete the mini exercise in each file.
5. Revisit the common mistakes before practicing case studies or mocks.

## Interview Focus

- Start from requirements before naming components.
- Name the source of truth and any derived state.
- Explain latency, consistency, durability, cost, and operational tradeoffs.
- Cover failure handling, security, and observability.
- Close with the first bottleneck and the metric that would reveal it.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Every template field should be filled with concrete assumptions, numbers, APIs, and tradeoffs.
- Delete irrelevant sections rather than padding an answer.
- Use templates to prevent omissions, not to force every design into the same shape.

## Practice Exercise

Pick one file from this folder and summarize it in five minutes. Include intuition, mechanism, why it matters, one example, one interview tradeoff, one common mistake, and one follow-up question.

## Mermaid Map

```mermaid
flowchart LR
    Read[Read in order] --> Explain[Explain out loud]
    Explain --> Draw[Draw the flow]
    Draw --> Exercise[Do the mini exercise]
    Exercise --> Review[Review mistakes]
    Review --> Practice[Use in cases or mocks]
```

## Recommended Reading Order

1. [System Design Interview Template](01-system-design-interview-template.md)
2. [HLD Template](02-hld-template.md)
3. [LLD Template](03-lld-template.md)
4. [Capacity Estimation Template](04-capacity-estimation-template.md)
5. [API Design Template](05-api-design-template.md)
6. [Data Model Template](06-data-model-template.md)
7. [Tradeoff Analysis Template](07-tradeoff-analysis-template.md)
8. [Case Study Template](08-case-study-template.md)
9. [Mock Interview Self Review Template](09-mock-interview-self-review-template.md)
10. [Architecture Decision Record Template](10-architecture-decision-record-template.md)

## Files

- [System Design Interview Template](01-system-design-interview-template.md)
- [HLD Template](02-hld-template.md)
- [LLD Template](03-lld-template.md)
- [Capacity Estimation Template](04-capacity-estimation-template.md)
- [API Design Template](05-api-design-template.md)
- [Data Model Template](06-data-model-template.md)
- [Tradeoff Analysis Template](07-tradeoff-analysis-template.md)
- [Case Study Template](08-case-study-template.md)
- [Mock Interview Self Review Template](09-mock-interview-self-review-template.md)
- [Architecture Decision Record Template](10-architecture-decision-record-template.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../cheatsheets/README.md) | [🏠 Home](../README.md) | [➡ Next](01-system-design-interview-template.md)
