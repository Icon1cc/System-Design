# What Is System Design

## Intuition

What Is System Design is best learned by following one real user action through a system. A user clicks, uploads, pays, searches, sends a message, or asks an AI assistant for help. The system must decide where the request goes, which data is trusted, how long the user waits, and what happens when one component is slow or broken.

In this topic area, you are learning basic system design thinking: users, workflows, data, limits, and tradeoffs. Treat the concept as a decision tool: it should help you simplify a design, explain a tradeoff, or avoid a production failure.

## Explanation

System design turns product goals into components, data flows, contracts, and operational decisions.

A complete explanation also names the actors, source of truth, consistency expectation, latency target, scaling limit, failure behavior, and metric that proves the design works.

## Why It Matters

Real production systems fail through chains of effects. A slow query can create queue buildup, queue buildup can trigger retries, retries can overload the same dependency, and overload can become user-visible errors. What Is System Design matters because it gives engineers a concrete way to break that chain.

It also matters for collaboration. Teams can reason about ownership, contracts, metrics, and risks when the concept is explained in operational terms instead of vague claims.

## How It Works Step by Step

1. Clarify goals.
2. Define data ownership.
3. Draw read and write paths.
4. Name failures.
5. Name the invariant or success condition.
6. Measure the user-visible signal.
7. Revisit the decision when scale or risk changes.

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

Interviewers use What Is System Design to test whether you can reason from requirements to consequences. A strong answer says what problem the concept solves, why it fits the stated scale, what tradeoff it introduces, and which signal you would monitor after launch.

A useful sentence pattern is: "I would use this because it improves this requirement, but it introduces this risk, so I would mitigate it this way and monitor this metric."

## Mini Exercise

Design a small service where what is system design is the main decision. Write the read path, write path, source of truth, failure path, and one metric that would tell you the design is not working.

## Beginner Learning Path

- Start with one user action, such as sending a message.
- Draw the request path, the data that changes, and the response path.
- Only then ask what happens when traffic grows or a dependency fails.

A useful beginner test is to explain the concept using one concrete workflow, then explain the first thing that breaks when traffic, data size, or failure probability increases.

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

## Quick Check

You understand this topic when you can explain it without naming a vendor product: problem, mechanism, tradeoff, failure mode, and production signal.

---
## Navigation

[⬅ Previous](README.md) | [🏠 Home](../README.md) | [➡ Next](02-why-system-design-matters.md)
