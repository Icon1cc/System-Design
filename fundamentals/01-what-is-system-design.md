# What Is System Design

## Intuition

What Is System Design is useful when you need to make a concrete design decision about core system design reasoning. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a notes app request from browser action to stored state and back. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

System design turns product goals into components, data flows, contracts, and operational decisions.

A complete explanation also names the actors, source of truth, consistency expectation, latency target, scaling limit, failure behavior, and metric that proves the design works.

## Why It Matters

Real production systems fail through chains of effects. A slow query can create queue buildup, queue buildup can trigger retries, retries can overload the same dependency, and overload can become user-visible errors. What Is System Design matters because it gives engineers a concrete way to break that chain.

It also matters for collaboration. Teams can reason about ownership, contracts, metrics, and risks when the concept is explained in operational terms instead of vague claims.

## How It Works Step by Step

1. Start with a notes app request from browser action to stored state and back.
2. Identify where What Is System Design changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

- **System Design:** A photo app design begins with upload, storage, feed, sharing, and moderation.

When applying the concept, always ask what the system promises to users and what it deliberately does not promise. Most important tradeoffs live in that boundary.

## Common Mistakes

- Treating what is system design as a buzzword instead of a mechanism.
- Choosing technology before access patterns and source of truth are clear.
- Drawing only the happy path and skipping failure behavior.
- Ignoring latency percentiles, saturation, security, and observability.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use What Is System Design to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply What Is System Design to a notes app request from browser action to stored state and back. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Requirement[Requirement] --> WhatIsSystemDesign["What Is System Design"]
    WhatIsSystemDesign --> Data[Data ownership]
    WhatIsSystemDesign --> Scale[Scale behavior]
    WhatIsSystemDesign --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Applied Review Checklist

- Can you name the user promise in plain language?
- Can you identify state that must be durable and state that can be derived?
- Can you explain one failure mode without naming vendor tools?
- Can you connect the topic to latency, scale, or reliability?

## Quick Check

You understand this topic when you can explain it without naming a vendor product: problem, mechanism, tradeoff, failure mode, and production signal.

---
## Navigation

[⬅ Previous](README.md) | [🏠 Home](../README.md) | [➡ Next](02-why-system-design-matters.md)
