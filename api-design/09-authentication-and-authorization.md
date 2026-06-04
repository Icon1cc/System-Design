# Authentication and Authorization

## Intuition

Authentication and Authorization is useful when you need to make a concrete design decision about service contracts and client-visible behavior. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a booking API with create, confirm, cancel, list, and retry flows. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Authentication and Authorization focuses on the mechanism, guarantee, and operational tradeoff. Authentication proves who the caller is. It does not by itself prove what the caller may do. Authorization decides whether an authenticated caller can perform an action on a resource.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Authentication = who you are; authorization = what you can do. Different mechanisms, different failure modes.
- Token types: API keys (long-lived, simple, revocable), JWTs (self-describing, expirable, hard to revoke before expiry), OAuth tokens (delegated, scoped).
- Always use HTTPS; never accept tokens in URL query strings (logs, referers leak them); use headers (`Authorization: Bearer ...`).
- Authorization patterns: RBAC (role-based, simple), ABAC (attribute-based, flexible), ReBAC (relationship-based, used by Zanzibar/SpiceDB for multi-tenant graph permissions).
- Refresh tokens vs access tokens: short-lived access tokens (minutes) with longer refresh tokens (days/weeks) limit blast radius on theft.
- Audit logs for every auth event; alarm on unusual patterns (token reuse from multiple geos, sudden privilege changes).

## Why It Matters

API choices matter because unclear contracts create duplicate writes, fragile clients, slow migrations, and security gaps. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a booking API with create, confirm, cancel, list, and retry flows.
2. Identify where Authentication and Authorization changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Design one unsafe write and one paginated read, then explain status codes, idempotency keys, authorization, and backward compatibility. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Authentication and Authorization to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Authentication and Authorization to a booking API with create, confirm, cancel, list, and retry flows. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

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

## Staff-Level Review Lens

- State the workflow before the endpoint.
- Define idempotency, pagination, errors, and authorization explicitly.
- Explain how the contract evolves without breaking clients.

## Applied Review Checklist

- Can you name the resource owner and allowed state transitions?
- Can you make unsafe writes idempotent?
- Can you define pagination, validation, and error behavior?
- Can you explain how the contract evolves without breaking old clients?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](08-rate-limiting.md) | [🏠 Home](../README.md) | [➡ Next](10-api-design-interview-patterns.md)
