# System Design Interview Guide

## Purpose

This guide explains how to turn the repository into interview performance. System design interviews reward structured thinking, clear communication, practical tradeoffs, and operational awareness.

## The Interview Loop

1. Clarify requirements and users.
2. Separate functional and non-functional requirements.
3. Estimate scale only enough to influence architecture.
4. Define APIs and data model.
5. Draw the high-level architecture.
6. Deep dive into bottlenecks and failure modes.
7. Discuss security, observability, cost, and tradeoffs.
8. Summarize the design and next improvements.

## What Strong Candidates Do

Strong candidates lead the conversation without ignoring the interviewer. They explain assumptions, ask useful questions, avoid premature technology choices, and connect every component to a requirement. They make tradeoffs visible and are comfortable saying that a simpler design is enough for the first version.

## What Weak Candidates Do

Weak candidates memorize diagrams, skip requirements, overcomplicate early, avoid numbers, ignore failure modes, or treat observability and security as optional. They often draw many boxes but cannot explain ownership, data flow, or operational behavior.

## Interview Decision Tree

```mermaid
flowchart TD
    Prompt[Receive prompt] --> Clarify[Clarify scope]
    Clarify --> Estimate[Estimate load]
    Estimate --> Data[Data model]
    Data --> APIs[API contract]
    APIs --> HLD[High-level design]
    HLD --> DeepDive[Deep dive]
    DeepDive --> Tradeoffs[Tradeoffs]
    Tradeoffs --> Summary[Summary]
```

## Final Advice

Speak in layers: product workflow, data, components, scaling, failure, operations, and tradeoffs. If you get stuck, return to the user action and follow the data.

---
## Navigation

[⬅ Previous](STUDY_PLAN.md) | [🏠 Home](README.md) | [➡ Next](case-studies/README.md)
