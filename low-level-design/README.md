# Low-Level Design

## Overview

Object-oriented design, SOLID, patterns, diagrams, domain modeling, concurrency, extensibility, and presentation.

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

- Every LLD answer should include classes that own behavior, not only data.
- State invariants, state transitions, APIs, sequence flow, concurrency risk, and extension points.
- Name focused tests for invalid states, duplicate commands, and boundary failures.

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

1. [LLD Overview](01-lld-overview.md)
2. [Object Oriented Design Basics](02-object-oriented-design-basics.md)
3. [Solid Principles](03-solid-principles.md)
4. [Design Patterns](04-design-patterns.md)
5. [Class Diagrams](05-class-diagrams.md)
6. [Sequence Diagrams](06-sequence-diagrams.md)
7. [API and Domain Modeling](07-api-and-domain-modeling.md)
8. [Concurrency Basics](08-concurrency-basics.md)
9. [Extensibility and Maintainability](09-extensibility-and-maintainability.md)
10. [How to Present LLD in Interviews](10-how-to-present-lld-in-interviews.md)

## Files

- [LLD Overview](01-lld-overview.md)
- [Object Oriented Design Basics](02-object-oriented-design-basics.md)
- [Solid Principles](03-solid-principles.md)
- [Design Patterns](04-design-patterns.md)
- [Class Diagrams](05-class-diagrams.md)
- [Sequence Diagrams](06-sequence-diagrams.md)
- [API and Domain Modeling](07-api-and-domain-modeling.md)
- [Concurrency Basics](08-concurrency-basics.md)
- [Extensibility and Maintainability](09-extensibility-and-maintainability.md)
- [How to Present LLD in Interviews](10-how-to-present-lld-in-interviews.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../high-level-design/README.md) | [🏠 Home](../README.md) | [➡ Next](01-lld-overview.md)
