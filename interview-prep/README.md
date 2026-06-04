# Interview Preparation

## Overview

Frameworks, requirements, estimation, API and database choices, caching, scaling, drawing, tradeoffs, follow-ups, and senior signals.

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

- Tie the topic to a concrete workflow before memorizing terms.
- Explain ownership, tradeoff, failure behavior, and operational signal.
- Use the mini exercises and common mistakes to pressure-test understanding.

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

1. [System Design Interview Framework](01-system-design-interview-framework.md)
2. [Requirements Gathering](02-requirements-gathering.md)
3. [Capacity Estimation](03-capacity-estimation.md)
4. [Back of the Envelope Calculations](04-back-of-the-envelope-calculations.md)
5. [API Design for Interviews](05-api-design-for-interviews.md)
6. [Database Choice for Interviews](06-database-choice-for-interviews.md)
7. [Caching Choice for Interviews](07-caching-choice-for-interviews.md)
8. [Scaling Choice for Interviews](08-scaling-choice-for-interviews.md)
9. [Tradeoff Discussion](09-tradeoff-discussion.md)
10. [How to Draw Architecture](10-how-to-draw-architecture.md)
11. [How to Handle Follow Ups](11-how-to-handle-follow-ups.md)
12. [Common Big Tech Patterns](12-common-big-tech-patterns.md)
13. [Senior Engineer Signals](13-senior-engineer-signals.md)
14. [Red Flags in System Design Interviews](14-red-flags-in-system-design-interviews.md)
15. [Final Revision Checklist](15-final-revision-checklist.md)

## Files

- [System Design Interview Framework](01-system-design-interview-framework.md)
- [Requirements Gathering](02-requirements-gathering.md)
- [Capacity Estimation](03-capacity-estimation.md)
- [Back of the Envelope Calculations](04-back-of-the-envelope-calculations.md)
- [API Design for Interviews](05-api-design-for-interviews.md)
- [Database Choice for Interviews](06-database-choice-for-interviews.md)
- [Caching Choice for Interviews](07-caching-choice-for-interviews.md)
- [Scaling Choice for Interviews](08-scaling-choice-for-interviews.md)
- [Tradeoff Discussion](09-tradeoff-discussion.md)
- [How to Draw Architecture](10-how-to-draw-architecture.md)
- [How to Handle Follow Ups](11-how-to-handle-follow-ups.md)
- [Common Big Tech Patterns](12-common-big-tech-patterns.md)
- [Senior Engineer Signals](13-senior-engineer-signals.md)
- [Red Flags in System Design Interviews](14-red-flags-in-system-design-interviews.md)
- [Final Revision Checklist](15-final-revision-checklist.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../case-studies/README.md) | [🏠 Home](../README.md) | [➡ Next](01-system-design-interview-framework.md)
