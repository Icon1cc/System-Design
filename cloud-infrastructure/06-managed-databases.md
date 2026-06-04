# Managed Databases

## Intuition

Managed Databases matters when it changes a real design decision in deployment, managed services, networking, and cost. Use this topic to map architecture decisions onto deployable infrastructure with clear ownership, isolation, scaling, and cost controls.

When studying it, trace one concrete request, state transition, or operational event. Name the component that owns the decision, the data that can be stale, the dependency that can fail, and the action an operator would take during an incident.

## Explanation

Managed Databases focuses on the mechanism, guarantee, and operational tradeoff. A database is the source of truth for durable state. Choose it from access patterns, consistency needs, transaction boundaries, and operational maturity. Cloud infrastructure provides managed building blocks, but teams still own architecture, configuration, cost, and failure behavior.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.


## Topic-Specific Deep Dive

- **Database:** A database is the source of truth for durable state. Choose it from access patterns, consistency needs, transaction boundaries, and operational maturity.
- **Cloud:** Cloud infrastructure provides managed building blocks, but teams still own architecture, configuration, cost, and failure behavior.

## Why It Matters

Cloud infrastructure matters because service limits, regions, IAM, networking, managed databases, and cost shape what the architecture can actually operate. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Locate the exact workflow where managed databases matters.
2. Name the mechanism, the guarantee it provides, and the tradeoff it introduces in this workflow.
3. Identify the source of truth and any derived state.
4. Define the normal path and the failure path separately.
5. Choose the consistency, latency, durability, or delivery guarantee required by users.
6. Add safeguards such as timeouts, retries, idempotency, validation, or access checks where needed.
7. Measure the outcome with user-visible latency, error rate, saturation, correctness, and cost signals.


## Example

Deploy a service on paper, then name compute, network boundary, storage, autoscaling signal, rollout plan, and failure domain. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.


## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Managed Databases to test whether you can connect mechanism to consequence. A strong answer starts with the user requirement, explains why this mechanism is the simplest fit, names what it makes worse, and describes the metric or failure mode that would prove the choice is wrong.

A concise interview sentence is: "I would use this here because it protects this requirement, but I would watch this specific risk with this metric and change course if the signal crosses this threshold."


## Mini Exercise

Design a tiny service where managed databases is the central decision. Write the functional requirement, non-functional requirement, data model, happy path, failure path, and the first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> ManagedDatabases["Managed Databases"]
    ManagedDatabases --> Data[Data and state]
    ManagedDatabases --> Scale[Scale behavior]
    ManagedDatabases --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Name region, zone, network, IAM, and service limits.
- Define rollout, rollback, autoscaling, and cost guardrails.
- Watch capacity, saturation, error budgets, and spend.

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](05-load-balancers.md) | [🏠 Home](../README.md) | [➡ Next](07-object-storage.md)
