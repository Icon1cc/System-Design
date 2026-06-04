# Component Design

## Intuition

Component Design is useful when you need to make a concrete design decision about complete architecture presentation and tradeoff reasoning. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a notification system with requirements, estimates, APIs, data, components, and failure handling. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Component Design focuses on the mechanism, guarantee, and operational tradeoff. Component design assigns responsibility. Each box in a diagram should own a clear behavior and have a reason to exist.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Decompose into: user-facing API layer, business logic services, async workers, data stores, external integrations.
- Name the owner of each component. Every component has one team, one deployment unit, one on-call rotation.
- Interaction pattern for each edge: sync (HTTP/gRPC), async (queue/stream), or event-driven.
- Data flow direction: who reads from whom, who writes to whom. Avoid circular dependencies.
- Failure isolation: if component A fails, which components degrade and which fail hard?
- The senior signal: you can explain the component diagram in 60 seconds without referring to the implementation details.

## Why It Matters

HLD topics matter because senior interviews and production reviews test whether every box exists for a requirement and has an owner. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a notification system with requirements, estimates, APIs, data, components, and failure handling.
2. Identify where Component Design changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Design one product flow, then state requirements, estimates, API, data model, read path, write path, failure path, and first bottleneck. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Component Design to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Component Design to a notification system with requirements, estimates, APIs, data, components, and failure handling. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> ComponentDesign["Component Design"]
    ComponentDesign --> Data[Data and state]
    ComponentDesign --> Scale[Scale behavior]
    ComponentDesign --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Practical Interview Upgrade

- Draw ownership boundaries: which component validates, stores, computes, fans out, and observes.
- Keep slow or bursty work asynchronous only when delayed completion is acceptable.
- Explain the failure behavior at each boundary.

## Design Pressure Test

Before moving on, answer: what breaks first at 10x load, what data can be stale, what operation must be idempotent, and what alert catches user pain before executives do?

## HLD Production Checklist

- State the primary user workflow, explicit exclusions, and the non-functional target that shapes the design.
- Use estimates to justify the first cache, queue, partition, replica, or regional boundary.
- Name source-of-truth data, derived stores, idempotent operations, and rebuild paths.
- Close with the first bottleneck, failure mode, security boundary, observability signal, and accepted tradeoff.

## Applied Review Checklist

- Can you connect every component to a requirement?
- Can you name source-of-truth and derived stores?
- Can you show read, write, async, and failure paths?
- Can you close with bottleneck, metric, security boundary, and tradeoff?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](05-data-modeling.md) | [🏠 Home](../README.md) | [➡ Next](07-scaling-strategy.md)
