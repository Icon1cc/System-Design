# Stateful vs Stateless Systems

## Intuition

Stateful vs Stateless Systems is useful when you need to make a concrete design decision about core system design reasoning. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a notes app request from browser action to stored state and back. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Stateful vs Stateless Systems focuses on the mechanism, guarantee, and operational tradeoff. A stateless service stores no session-specific data locally between requests, which makes horizontal scaling and replacement easier. A stateful service keeps important memory or durable state tied to an instance. It can be powerful, but failover and scaling need careful design.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Stateless services are interchangeable; any instance can handle any request. They scale by adding instances and load-balance trivially.
- Stateful services hold session, cache, or storage state local to the instance. They scale by sharding and require careful failover.
- Move state to the edges: client (cookies, local storage, JWTs), or to a dedicated store (DB, cache, queue). Keep services stateless wherever feasible.
- Sticky sessions are an anti-pattern at scale - one node loses its sessions on restart. Use a session store instead.
- Statefulness has degrees: in-memory cache (cheap to lose), in-memory queue (data loss), shard-local data (expensive failover). Each needs a different recovery story.
- The senior question: where is the source of truth, and what is recovered vs. lost on instance crash?

## Why It Matters

Fundamental topics matter because weak assumptions about users, state, latency, or scale make every later design look cleaner than it really is. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a notes app request from browser action to stored state and back.
2. Identify where Stateful vs Stateless Systems changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Apply it to a familiar product such as notes, chat, or checkout, then identify the user action, state owner, latency target, and first failure point. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Stateful vs Stateless Systems to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Stateful vs Stateless Systems to a notes app request from browser action to stored state and back. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> StatefulvsStatelessSystems["Stateful vs Stateless Systems"]
    StatefulvsStatelessSystems --> Data[Data and state]
    StatefulvsStatelessSystems --> Scale[Scale behavior]
    StatefulvsStatelessSystems --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Tie every definition to a concrete user workflow.
- Name the source of truth and the state that can be derived.
- Explain one failure mode and one metric before moving to patterns.

## Applied Review Checklist

- Can you name the user promise in plain language?
- Can you identify state that must be durable and state that can be derived?
- Can you explain one failure mode without naming vendor tools?
- Can you connect the topic to latency, scale, or reliability?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](06-availability-reliability-scalability.md) | [🏠 Home](../README.md) | [➡ Next](08-synchronous-vs-asynchronous-communication.md)
