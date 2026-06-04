# Low-Level Design

## Overview

Object-oriented design, SOLID, design patterns, class diagrams, sequence diagrams, domain modeling, concurrency basics, extensibility, and LLD interview presentation.

## Why This Folder Matters

LLD tests whether you can turn requirements into maintainable objects, APIs, relationships, and extensible behavior without over-engineering.

## Who Should Read This Section

Use this section when preparing for object-oriented design interviews or designing internal application structure.

## What to Know Before Starting

Know basic programming, classes, interfaces, and API design.

## How to Study

1. Start from requirements and domain entities before naming patterns.
2. Draw relationships and sequence diagrams for the main workflow.
3. Check extensibility only after the simple design works.

## Interview Focus

- Explain entities, relationships, APIs, and sequence flow.
- Use SOLID and patterns to solve a named problem.
- Discuss concurrency, errors, and extensibility without bloating the design.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- The model has cohesive responsibilities.
- The design supports the required workflows.
- Patterns reduce complexity instead of decorating the answer.

## Practice Exercise

Design a parking lot or cache in 45 minutes. Include entities, APIs, class diagram, sequence diagram, and extension points.

## Mermaid Map

```mermaid
flowchart LR
    N1[Requirements]
    N2[Entities]
    N3[APIs]
    N4[Classes]
    N5[Sequence]
    N6[Extensions]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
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

| File | Purpose |
|---|---|
| [LLD Overview](01-lld-overview.md) | Foundational concept note |
| [Object Oriented Design Basics](02-object-oriented-design-basics.md) | Foundational concept note |
| [Solid Principles](03-solid-principles.md) | Concept note |
| [Design Patterns](04-design-patterns.md) | Concept note |
| [Class Diagrams](05-class-diagrams.md) | Concept note |
| [Sequence Diagrams](06-sequence-diagrams.md) | Concept note |
| [API and Domain Modeling](07-api-and-domain-modeling.md) | Concept note |
| [Concurrency Basics](08-concurrency-basics.md) | Foundational concept note |
| [Extensibility and Maintainability](09-extensibility-and-maintainability.md) | Concept note |
| [How to Present LLD in Interviews](10-how-to-present-lld-in-interviews.md) | Concept note |

## What You Should Know After Finishing

- Structure maintainable object designs.
- Communicate class and sequence diagrams clearly.
- Avoid pattern-driven over-design.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [LLD Overview](01-lld-overview.md).

---
## Navigation

[⬅ Previous](../high-level-design/README.md) | [🏠 Home](../README.md) | [➡ Next](01-lld-overview.md)
