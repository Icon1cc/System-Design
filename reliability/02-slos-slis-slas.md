# SLOs, SLIs, and SLAs

## Intuition

SLOs, SLIs, and SLAs is useful when you need to make a concrete design decision about failure handling, user promises, and recovery. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace checkout when payment, inventory, email, or a regional dependency degrades. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

SLOs, SLIs, and SLAs focuses on the mechanism, guarantee, and operational tradeoff. Reliability is user trust over time. It includes design, operations, incident response, and learning from failures. SLOs define measurable reliability targets. They guide alerting, error budgets, and engineering priorities.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- SLI = Service Level Indicator: measurable signal (latency, error rate, throughput).
- SLO = Service Level Objective: target for an SLI (99.9% of requests in <200ms over 28 days).
- SLA = Service Level Agreement: contractual commitment to customers, with penalties; usually weaker than internal SLO.
- Error budget = 1 - SLO. 99.9% SLO = 43m/month error budget. Drives release cadence: budget exhausted -> freeze.
- Choose SLIs that reflect user experience, not internal metrics: success rate of feed renders, not CPU usage.
- Multi-window, multi-burn-rate alerts: page on fast burn (5% in 1h) and slow burn (10% in 6h). Avoids alarm fatigue.
- The senior point: SLOs are a forcing function for prioritization, not a vanity metric.

## Why It Matters

Reliability matters because real failures are partial and cascading, and recovery must protect the user promise instead of only restarting components. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with checkout when payment, inventory, email, or a regional dependency degrades.
2. Identify where SLOs, SLIs, and SLAs changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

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

Interviewers use SLOs, SLIs, and SLAs to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply SLOs, SLIs, and SLAs to checkout when payment, inventory, email, or a regional dependency degrades. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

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

## Applied Review Checklist

- Can you define the SLO or user-visible reliability target?
- Can you bound retries with timeout, backoff, jitter, and idempotency?
- Can you explain graceful degradation and disaster recovery?
- Can you name the alert and operator action?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](01-reliability-basics.md) | [🏠 Home](../README.md) | [➡ Next](03-fault-tolerance.md)
