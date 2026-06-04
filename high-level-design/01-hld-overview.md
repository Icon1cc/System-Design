# High-Level Design Overview

## Intuition

High-Level Design Overview is useful when you need to make a concrete design decision about complete architecture presentation and tradeoff reasoning. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a notification system with requirements, estimates, APIs, data, components, and failure handling. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

High-Level Design Overview focuses on the mechanism, guarantee, and operational tradeoff. This topic belongs to high-level design. Focus on communicating product architecture, data flow, scale, and tradeoffs clearly, then connect the mechanism to latency, correctness, reliability, security, and cost.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- HLD = the high-level architecture that satisfies requirements: components, data flows, APIs, storage, scaling strategy.
- Scope it with a user workflow, not a technology inventory. Start from "user does X" and work backwards.
- The five-part skeleton: requirements, capacity, API, data model, architecture diagram. Cover all five before diving into any one.
- Source of truth first: name every store and which is canonical for each piece of state before adding caches, queues, or derived views.
- HLD is a communication artifact: it needs to be explainable in five minutes, with the diagram and the tradeoffs visible.

## Why It Matters

HLD topics matter because senior interviews and production reviews test whether every box exists for a requirement and has an owner. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a notification system with requirements, estimates, APIs, data, components, and failure handling.
2. Identify where High-Level Design Overview changes the design.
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

Interviewers use High-Level Design Overview to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply High-Level Design Overview to a notification system with requirements, estimates, APIs, data, components, and failure handling. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> HighLevelDesignOverview["High-Level Design Overview"]
    HighLevelDesignOverview --> Data[Data and state]
    HighLevelDesignOverview --> Scale[Scale behavior]
    HighLevelDesignOverview --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Practical Interview Upgrade

- Separate the product workflow from infrastructure boxes before drawing.
- Name the source of truth and every derived store.
- Use one deep dive to prove the architecture is not a memorized diagram.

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

[⬅ Previous](README.md) | [🏠 Home](../README.md) | [➡ Next](02-requirements-functional-non-functional.md)
