# Requirements Functional Non Functional

## Intuition

Requirements Functional Non Functional matters when it changes a real design decision in end-to-end architecture communication. Use this topic to turn requirements into a complete architecture story with APIs, data, components, scaling, failures, and tradeoffs.

When studying it, trace one concrete request, state transition, or operational event. Name the component that owns the decision, the data that can be stale, the dependency that can fail, and the action an operator would take during an incident.

## Explanation

Requirements Functional Non Functional focuses on the mechanism, guarantee, and operational tradeoff. Requirements separate what the product must do from how well it must do it. They prevent architecture from drifting into guesswork.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.


## Topic-Specific Deep Dive

- **Requirements:** Requirements separate what the product must do from how well it must do it. They prevent architecture from drifting into guesswork.

## Why It Matters

HLD topics matter because senior interviews and production reviews test whether every box exists for a requirement and has an owner. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Locate the exact workflow where requirements functional non functional matters.
2. Name the mechanism, the guarantee it provides, and the tradeoff it introduces in this workflow.
3. Identify the source of truth and any derived state.
4. Define the normal path and the failure path separately.
5. Choose the consistency, latency, durability, or delivery guarantee required by users.
6. Add safeguards such as timeouts, retries, idempotency, validation, or access checks where needed.
7. Measure the outcome with user-visible latency, error rate, saturation, correctness, and cost signals.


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

Interviewers use Requirements Functional Non Functional to test whether you can connect mechanism to consequence. A strong answer starts with the user requirement, explains why this mechanism is the simplest fit, names what it makes worse, and describes the metric or failure mode that would prove the choice is wrong.

A concise interview sentence is: "I would use this here because it protects this requirement, but I would watch this specific risk with this metric and change course if the signal crosses this threshold."


## Mini Exercise

Design a tiny service where requirements functional non functional is the central decision. Write the functional requirement, non-functional requirement, data model, happy path, failure path, and the first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> RequirementsFunctionalNonFunctional["Requirements Functional Non Functional"]
    RequirementsFunctionalNonFunctional --> Data[Data and state]
    RequirementsFunctionalNonFunctional --> Scale[Scale behavior]
    RequirementsFunctionalNonFunctional --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Practical Interview Upgrade

- Convert vague requirements into observable behavior: latency target, durability expectation, consistency need, and abuse boundary.
- Ask which users, workflows, and data types are out of scope.
- State the tradeoff created by each non-functional requirement.

## Design Pressure Test

Before moving on, answer: what breaks first at 10x load, what data can be stale, what operation must be idempotent, and what alert catches user pain before executives do?

## HLD Production Checklist

- State the primary user workflow, explicit exclusions, and the non-functional target that shapes the design.
- Use estimates to justify the first cache, queue, partition, replica, or regional boundary.
- Name source-of-truth data, derived stores, idempotent operations, and rebuild paths.
- Close with the first bottleneck, failure mode, security boundary, observability signal, and accepted tradeoff.

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](01-hld-overview.md) | [🏠 Home](../README.md) | [➡ Next](03-capacity-estimation.md)
