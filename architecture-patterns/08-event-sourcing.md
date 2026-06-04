# Event Sourcing

## Intuition

Event Sourcing is useful when you need to make a concrete design decision about service shape, team ownership, coupling, and migration. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a marketplace evolving from one deployable service to multiple bounded services. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Event Sourcing focuses on the mechanism, guarantee, and operational tradeoff. This topic belongs to architecture patterns. Focus on choosing service boundaries and evolution paths that fit team and product constraints, then connect the mechanism to latency, correctness, reliability, security, and cost.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- The source of truth is an append-only log of events. Current state is derived by replaying events.
- Strengths: full audit history, time travel (state at T), replay to fix derived bugs, perfect input for projections.
- Weaknesses: query against current state requires materialized views, schema evolution of events is challenging, learning curve.
- Snapshots: periodically save aggregate state to avoid replaying from time zero. Trade-off between snapshot frequency and storage.
- Event design: immutable, named in past tense, carries enough state, versioned schema.
- GDPR challenge: events contain personal data that may need deletion; common patterns are crypto-shredding (delete the key) or selective rewriting.
- Use when: audit and history are first-class needs (financial, compliance, collaborative editing). Avoid for simple CRUD.

## Why It Matters

Architecture patterns matter because the shape of services changes coordination cost, rollback strategy, observability, and failure blast radius. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a marketplace evolving from one deployable service to multiple bounded services.
2. Identify where Event Sourcing changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Move one workflow from a monolith to services, then name the data boundary, migration plan, rollback path, and operational cost. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Event Sourcing to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Event Sourcing to a marketplace evolving from one deployable service to multiple bounded services. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> EventSourcing["Event Sourcing"]
    EventSourcing --> Data[Data and state]
    EventSourcing --> Scale[Scale behavior]
    EventSourcing --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Choose the pattern from ownership and data boundaries.
- Explain migration and rollback behavior.
- Call out coupling, observability, and operational overhead.

## Applied Review Checklist

- Can you state the problem the pattern solves and the cost it adds?
- Can you explain data ownership and deployability?
- Can you avoid choosing microservices by default?
- Can you describe the migration or rollback path?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](07-cqrs.md) | [🏠 Home](../README.md) | [➡ Next](09-strangler-fig-pattern.md)
