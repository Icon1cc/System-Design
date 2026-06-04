# Authentication and Authorization

## Beginner-Friendly Intuition

Authentication and Authorization is a practical system design concept, not a vocabulary word to memorize. Think of it as a tool for answering one concrete question: how should a real system move data, protect correctness, serve users quickly, and continue working when something goes wrong?

A beginner-friendly way to study it is to trace one user action from start to finish. Ask where the request starts, which component owns the decision, where state is stored, what can be cached, what can be delayed, and what happens if a dependency is slow or unavailable.

## Formal Explanation

Authentication and Authorization is about the concrete mechanism behind Authentication, Authorization. Authentication proves who the caller is. It does not by itself prove what the caller may do. Authorization decides whether an authenticated caller can perform an action on a resource.

In an architecture, this means deciding where authentication and authorization appears in the read path or write path, what guarantee it provides, what state it owns, and what happens when the mechanism is slow, stale, duplicated, or unavailable. A useful design names both the benefit and the cost.


## Topic-Specific Deep Dive

- **Authentication:** Authentication proves who the caller is. It does not by itself prove what the caller may do.
- **Authorization:** Authorization decides whether an authenticated caller can perform an action on a resource.

## Why the Concept Matters in Real Jobs

Real teams care about building stable contracts that clients and services can use safely over time. This topic matters because production systems fail in connected ways. A slow database query can create queue buildup. Queue buildup can trigger retries. Retries can overload the same database. A strong engineer can see those loops before they become incidents.

The concept also affects teamwork. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Locate the exact workflow where authentication and authorization matters.
2. Name the mechanism: Authentication proves who the caller is. It does not by itself prove what the caller may do. Authorization decides whether an authenticated caller can perform an action on a resource.
3. Identify the source of truth and any derived state.
4. Define the normal path and the failure path separately.
5. Choose the consistency, latency, durability, or delivery guarantee required by users.
6. Add safeguards such as timeouts, retries, idempotency, validation, or access checks where needed.
7. Measure the outcome with user-visible latency, error rate, saturation, correctness, and cost signals.


## Real-World Example

Consider a production team deciding how to use authentication and authorization in a high-traffic feature. The team first identifies the user promise, then applies the mechanism: Authentication proves who the caller is. It does not by itself prove what the caller may do. Authorization decides whether an authenticated caller can perform an action on a resource.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.


## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Authentication and Authorization to test whether you can connect mechanism to consequence. A strong answer starts with the requirement, explains Authentication, Authorization, names the tradeoff, and describes the metric or failure mode that would prove the design is working or broken.

A concise interview sentence is: "For this requirement, authentication and authorization helps because of this mechanism, but I would watch this risk and mitigate it this way."


## Mini Exercise

Design a tiny service where authentication and authorization is the central decision. Write the functional requirement, non-functional requirement, data model, happy path, failure path, and the first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> AuthenticationandAuthorization["Authentication and Authorization"]
    AuthenticationandAuthorization --> Data[Data and state]
    AuthenticationandAuthorization --> Scale[Scale behavior]
    AuthenticationandAuthorization --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](08-rate-limiting.md) | [🏠 Home](../README.md) | [➡ Next](10-api-design-interview-patterns.md)
