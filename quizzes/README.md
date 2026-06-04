# Quizzes

## Overview

Topic quizzes with answer explanations for checking recall and tradeoff reasoning.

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

- Every quiz answer should be explainable as a production scenario.
- Review correct answers too, because the explanation is where design judgment improves.
- Convert missed questions into a case-study follow-up or mock-interview drill.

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

1. [Fundamentals Quiz](01-fundamentals-quiz.md)
2. [Networking Quiz](02-networking-quiz.md)
3. [API Design Quiz](03-api-design-quiz.md)
4. [Databases Quiz](04-databases-quiz.md)
5. [Caching Quiz](05-caching-quiz.md)
6. [Scalability Quiz](06-scalability-quiz.md)
7. [Distributed Systems Quiz](07-distributed-systems-quiz.md)
8. [Messaging Streaming Quiz](08-messaging-streaming-quiz.md)
9. [Storage Systems Quiz](09-storage-systems-quiz.md)
10. [Reliability Quiz](10-reliability-quiz.md)
11. [Observability Quiz](11-observability-quiz.md)
12. [Security Quiz](12-security-quiz.md)
13. [Performance Quiz](13-performance-quiz.md)
14. [Cloud Infrastructure Quiz](14-cloud-infrastructure-quiz.md)
15. [HLD Quiz](15-hld-quiz.md)
16. [LLD Quiz](16-lld-quiz.md)
17. [Case Study Quiz](17-case-study-quiz.md)
18. [AI System Design Quiz](18-ai-system-design-quiz.md)
19. [Interview Strategy Quiz](19-interview-strategy-quiz.md)
20. [Final Review Quiz](20-final-review-quiz.md)

## Files

- [Fundamentals Quiz](01-fundamentals-quiz.md)
- [Networking Quiz](02-networking-quiz.md)
- [API Design Quiz](03-api-design-quiz.md)
- [Databases Quiz](04-databases-quiz.md)
- [Caching Quiz](05-caching-quiz.md)
- [Scalability Quiz](06-scalability-quiz.md)
- [Distributed Systems Quiz](07-distributed-systems-quiz.md)
- [Messaging Streaming Quiz](08-messaging-streaming-quiz.md)
- [Storage Systems Quiz](09-storage-systems-quiz.md)
- [Reliability Quiz](10-reliability-quiz.md)
- [Observability Quiz](11-observability-quiz.md)
- [Security Quiz](12-security-quiz.md)
- [Performance Quiz](13-performance-quiz.md)
- [Cloud Infrastructure Quiz](14-cloud-infrastructure-quiz.md)
- [HLD Quiz](15-hld-quiz.md)
- [LLD Quiz](16-lld-quiz.md)
- [Case Study Quiz](17-case-study-quiz.md)
- [AI System Design Quiz](18-ai-system-design-quiz.md)
- [Interview Strategy Quiz](19-interview-strategy-quiz.md)
- [Final Review Quiz](20-final-review-quiz.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../mocks/README.md) | [🏠 Home](../README.md) | [➡ Next](01-fundamentals-quiz.md)
