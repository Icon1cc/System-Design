# Horizontal vs Vertical Scaling

## Intuition

Horizontal vs Vertical Scaling is useful when you need to make a concrete design decision about core system design reasoning. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a notes app request from browser action to stored state and back. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Horizontal vs Vertical Scaling focuses on the mechanism, guarantee, and operational tradeoff. Horizontal scaling adds more machines or instances. It works best when requests are independent and data ownership is well-partitioned. Vertical scaling adds CPU, memory, or disk to a machine. It is simple, but eventually hits physical and cost limits.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Vertical = bigger machine. Horizontal = more machines. Vertical is simpler but bounded by hardware and single-point-of-failure risk; horizontal is unlimited but requires distribution.
- Most systems start vertical (cheaper, simpler) and go horizontal once a single machine is no longer enough. The transition cost is real and worth deferring.
- Stateless tiers go horizontal trivially. Stateful tiers need a sharding scheme, leader/follower replication, or a managed store.
- Scaling math: vertical doubles cost roughly linearly until you hit a wall; horizontal scales linearly with marginal coordination overhead until cross-shard joins or queries appear.
- A common mistake: assuming horizontal scaling solves contention. If 90% of traffic hits one row or partition, adding nodes does not help. Fix the hot key first.
- Operational truth: horizontal systems require automated provisioning, deployment, and recovery. Manual ops do not scale past a handful of nodes.

## Why It Matters

Fundamental topics matter because weak assumptions about users, state, latency, or scale make every later design look cleaner than it really is. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a notes app request from browser action to stored state and back.
2. Identify where Horizontal vs Vertical Scaling changes the design.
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

Interviewers use Horizontal vs Vertical Scaling to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Horizontal vs Vertical Scaling to a notes app request from browser action to stored state and back. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> HorizontalvsVerticalScaling["Horizontal vs Vertical Scaling"]
    HorizontalvsVerticalScaling --> Data[Data and state]
    HorizontalvsVerticalScaling --> Scale[Scale behavior]
    HorizontalvsVerticalScaling --> Failure[Failure handling]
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

[⬅ Previous](08-synchronous-vs-asynchronous-communication.md) | [🏠 Home](../README.md) | [➡ Next](10-system-design-interview-mindset.md)
