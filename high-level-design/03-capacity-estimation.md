# Capacity Estimation

## Intuition

Capacity Estimation is a practical system design concept, not a vocabulary word to memorize. Think of it as a tool for answering one concrete question: how should a real system move data, protect correctness, serve users quickly, and continue working when something goes wrong?

A beginner-friendly way to study it is to trace one user action from start to finish. Ask where the request starts, which component owns the decision, where state is stored, what can be cached, what can be delayed, and what happens if a dependency is slow or unavailable.

## Explanation

Capacity Estimation is about the concrete mechanism behind Cap, Capacity. CAP explains that during a network partition a distributed data system must choose between serving all requests and preserving strong consistency. Capacity estimates translate product usage into architecture pressure. Rough numbers are enough when they change decisions.

In an architecture, this means deciding where capacity estimation appears in the read path or write path, what guarantee it provides, what state it owns, and what happens when the mechanism is slow, stale, duplicated, or unavailable. A useful design names both the benefit and the cost.


## Topic-Specific Deep Dive

- **Cap:** CAP explains that during a network partition a distributed data system must choose between serving all requests and preserving strong consistency.
- **Capacity:** Capacity estimates translate product usage into architecture pressure. Rough numbers are enough when they change decisions.

## Why It Matters

Real teams care about communicating product architecture, data flow, scale, and tradeoffs clearly. This topic matters because production systems fail in connected ways. A slow database query can create queue buildup. Queue buildup can trigger retries. Retries can overload the same database. A strong engineer can see those loops before they become incidents.

The concept also affects teamwork. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Locate the exact workflow where capacity estimation matters.
2. Name the mechanism: CAP explains that during a network partition a distributed data system must choose between serving all requests and preserving strong consistency. Capacity estimates translate product usage into architecture pressure. Rough numbers are enough when they change decisions.
3. Identify the source of truth and any derived state.
4. Define the normal path and the failure path separately.
5. Choose the consistency, latency, durability, or delivery guarantee required by users.
6. Add safeguards such as timeouts, retries, idempotency, validation, or access checks where needed.
7. Measure the outcome with user-visible latency, error rate, saturation, correctness, and cost signals.


## Example

Consider a production team deciding how to use capacity estimation in a high-traffic feature. The team first identifies the user promise, then applies the mechanism: CAP explains that during a network partition a distributed data system must choose between serving all requests and preserving strong consistency. Capacity estimates translate product usage into architecture pressure. Rough numbers are enough when they change decisions.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.


## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Capacity Estimation to test whether you can connect mechanism to consequence. A strong answer starts with the requirement, explains Cap, Capacity, names the tradeoff, and describes the metric or failure mode that would prove the design is working or broken.

A concise interview sentence is: "For this requirement, capacity estimation helps because of this mechanism, but I would watch this risk and mitigate it this way."


## Mini Exercise

Design a tiny service where capacity estimation is the central decision. Write the functional requirement, non-functional requirement, data model, happy path, failure path, and the first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> CapacityEstimation["Capacity Estimation"]
    CapacityEstimation --> Data[Data and state]
    CapacityEstimation --> Scale[Scale behavior]
    CapacityEstimation --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Practical Interview Upgrade

- Estimate only numbers that change the design: QPS, peak multiplier, payload size, storage growth, and fanout.
- Call out the dominant resource: CPU, memory, disk, network, external API quota, or human operations.
- Use estimates to justify partitioning, cache placement, queue depth, and retention.

## Design Pressure Test

Before moving on, answer: what breaks first at 10x load, what data can be stale, what operation must be idempotent, and what alert catches user pain before executives do?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](02-requirements-functional-non-functional.md) | [🏠 Home](../README.md) | [➡ Next](04-api-contracts.md)
