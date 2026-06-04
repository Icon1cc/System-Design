# Object Oriented Design Basics

## Intuition

Object Oriented Design Basics is useful when you need to make a concrete design decision about object models, APIs, relationships, and extensibility. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a parking lot or rate limiter design with entities, classes, APIs, and sequence flow. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Object Oriented Design Basics focuses on the mechanism, guarantee, and operational tradeoff. Object-oriented design groups state and behavior. It works best when classes protect invariants and communicate through clear interfaces.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Four pillars: encapsulation (hide implementation), inheritance (share behavior), polymorphism (uniform interface), abstraction (hide complexity).
- Encapsulation: expose behavior via methods, hide state. Reduces coupling; internal representation can change without breaking callers.
- Inheritance: "is-a" relationship. Powerful but overused; deep inheritance hierarchies become fragile. Prefer composition for behavior reuse.
- Polymorphism: a call to a method dispatches to the correct implementation based on runtime type. Enables open/closed principle in practice.
- Abstraction: interfaces and abstract classes define contracts; clients depend on abstractions, not concretions.
- Practical advice: start with data (what the system knows) and behavior (what it does), then group into classes. Names matter.

## Why It Matters

LLD matters because shallow class lists miss invariants, invalid states, concurrency, and extension points. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a parking lot or rate limiter design with entities, classes, APIs, and sequence flow.
2. Identify where Object Oriented Design Basics changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Model one command in a domain, then identify entities, invariants, APIs, sequence flow, concurrency risk, and tests. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Object Oriented Design Basics to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Object Oriented Design Basics to a parking lot or rate limiter design with entities, classes, APIs, and sequence flow. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> ObjectOrientedDesignBasics["Object Oriented Design Basics"]
    ObjectOrientedDesignBasics --> Data[Data and state]
    ObjectOrientedDesignBasics --> Scale[Scale behavior]
    ObjectOrientedDesignBasics --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Name behavior-owning classes, not only data containers.
- Protect invariants and invalid state transitions.
- Show sequence diagrams, extension points, and tests.

## LLD Review Checklist

- Identify behavior-owning classes, value objects, interfaces, and repositories.
- State invariants, allowed state transitions, and where invalid states are prevented.
- Draw at least one sequence flow for the main command and one failure path.
- Name extension points and focused tests before adding more patterns.

## Applied Review Checklist

- Can you derive entities from requirements before naming patterns?
- Can you keep class responsibilities cohesive?
- Can you explain sequence flow and error behavior?
- Can you add extensibility without speculative abstractions?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](01-lld-overview.md) | [🏠 Home](../README.md) | [➡ Next](03-solid-principles.md)
