# Cheatsheets

## Overview

Compact review pages for quickly refreshing major system design topics.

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

- Every cheatsheet line should map to a requirement, risk, and metric.
- Use these files for recall after deeper study, not as substitutes for case-study practice.
- If a row feels generic, apply it to a concrete case before marking it learned.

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

1. [System Design Basics Cheatsheet](01-system-design-basics-cheatsheet.md)
2. [Networking Cheatsheet](02-networking-cheatsheet.md)
3. [API Design Cheatsheet](03-api-design-cheatsheet.md)
4. [Database Cheatsheet](04-database-cheatsheet.md)
5. [Caching Cheatsheet](05-caching-cheatsheet.md)
6. [Scalability Cheatsheet](06-scalability-cheatsheet.md)
7. [Distributed Systems Cheatsheet](07-distributed-systems-cheatsheet.md)
8. [Messaging Cheatsheet](08-messaging-cheatsheet.md)
9. [Storage Cheatsheet](09-storage-cheatsheet.md)
10. [Reliability Cheatsheet](10-reliability-cheatsheet.md)
11. [Observability Cheatsheet](11-observability-cheatsheet.md)
12. [Security Cheatsheet](12-security-cheatsheet.md)
13. [HLD Cheatsheet](13-hld-cheatsheet.md)
14. [LLD Cheatsheet](14-lld-cheatsheet.md)
15. [Interview Cheatsheet](15-interview-cheatsheet.md)

## Files

- [System Design Basics Cheatsheet](01-system-design-basics-cheatsheet.md)
- [Networking Cheatsheet](02-networking-cheatsheet.md)
- [API Design Cheatsheet](03-api-design-cheatsheet.md)
- [Database Cheatsheet](04-database-cheatsheet.md)
- [Caching Cheatsheet](05-caching-cheatsheet.md)
- [Scalability Cheatsheet](06-scalability-cheatsheet.md)
- [Distributed Systems Cheatsheet](07-distributed-systems-cheatsheet.md)
- [Messaging Cheatsheet](08-messaging-cheatsheet.md)
- [Storage Cheatsheet](09-storage-cheatsheet.md)
- [Reliability Cheatsheet](10-reliability-cheatsheet.md)
- [Observability Cheatsheet](11-observability-cheatsheet.md)
- [Security Cheatsheet](12-security-cheatsheet.md)
- [HLD Cheatsheet](13-hld-cheatsheet.md)
- [LLD Cheatsheet](14-lld-cheatsheet.md)
- [Interview Cheatsheet](15-interview-cheatsheet.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../quizzes/README.md) | [🏠 Home](../README.md) | [➡ Next](01-system-design-basics-cheatsheet.md)
