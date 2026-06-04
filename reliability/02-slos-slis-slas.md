# SLOs, SLIs, and SLAs

## Intuition

SLOs, SLIs, and SLAs matters when it changes a real design decision in failure planning and user-visible resilience. Use this topic to keep the product useful when dependencies are slow, unavailable, overloaded, or returning bad data.

When studying it, trace one concrete request, state transition, or operational event. Name the component that owns the decision, the data that can be stale, the dependency that can fail, and the action an operator would take during an incident.

## Explanation

SLOs, SLIs, and SLAs focuses on the mechanism, guarantee, and operational tradeoff. Reliability is user trust over time. It includes design, operations, incident response, and learning from failures. SLOs define measurable reliability targets. They guide alerting, error budgets, and engineering priorities.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.


## Topic-Specific Deep Dive

- **Reliability:** Reliability is user trust over time. It includes design, operations, incident response, and learning from failures.
- **SLO:** SLOs define measurable reliability targets. They guide alerting, error budgets, and engineering priorities.

## Why It Matters

Reliability matters because real failures are partial and cascading, and recovery must protect the user promise instead of only restarting components. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Locate the exact workflow where slos, slis, and slas matters.
2. Name the mechanism, the guarantee it provides, and the tradeoff it introduces in this workflow.
3. Identify the source of truth and any derived state.
4. Define the normal path and the failure path separately.
5. Choose the consistency, latency, durability, or delivery guarantee required by users.
6. Add safeguards such as timeouts, retries, idempotency, validation, or access checks where needed.
7. Measure the outcome with user-visible latency, error rate, saturation, correctness, and cost signals.


## Example

Take a dependency outage and define timeout, retry, fallback, degradation, alert, runbook, and recovery behavior. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.


## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use SLOs, SLIs, and SLAs to test whether you can connect mechanism to consequence. A strong answer starts with the user requirement, explains why this mechanism is the simplest fit, names what it makes worse, and describes the metric or failure mode that would prove the choice is wrong.

A concise interview sentence is: "I would use this here because it protects this requirement, but I would watch this specific risk with this metric and change course if the signal crosses this threshold."


## Mini Exercise

Design a tiny service where slos, slis, and slas is the central decision. Write the functional requirement, non-functional requirement, data model, happy path, failure path, and the first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> SLOsSLIsandSLAs["SLOs, SLIs, and SLAs"]
    SLOsSLIsandSLAs --> Data[Data and state]
    SLOsSLIsandSLAs --> Scale[Scale behavior]
    SLOsSLIsandSLAs --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Tie every mechanism to a user-visible SLO.
- Bound retries, timeouts, and queue buildup.
- Define degradation, rollback, and incident signals.

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](01-reliability-basics.md) | [🏠 Home](../README.md) | [➡ Next](03-fault-tolerance.md)
