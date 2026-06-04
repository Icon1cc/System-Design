# Retries Timeouts Circuit Breakers

## Intuition

Retries Timeouts Circuit Breakers is useful when you need to make a concrete design decision about failure handling, user promises, and recovery. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace checkout when payment, inventory, email, or a regional dependency degrades. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Retries Timeouts Circuit Breakers focuses on the mechanism, guarantee, and operational tradeoff. Reliability is user trust over time. It includes design, operations, incident response, and learning from failures. Circuit breakers stop repeated calls to a failing dependency so the system can degrade instead of collapse.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Timeout: every dependency call has one. Without it, slow calls hang threads, cascade pressure upstream.
- Timeout selection: dependency p99 + safety margin. Cascading budget: each layer's timeout < its caller's remaining budget.
- Retry: only on transient failures (5xx, timeout, network). Never on 4xx (client error). Never blindly retry POSTs without idempotency keys.
- Backoff: `delay = base * 2^attempt`, capped. Jitter prevents synchronized retries (full jitter: `uniform(0, delay)`; decorrelated jitter: `uniform(base, prev*3)`).
- Numerical example: base=100ms, max=10s, 5 attempts -> delays ~100ms, 200ms, 400ms, 800ms, 1.6s with full jitter. Total wait ~3s upper bound.
- Retry budget (SRE): cap retries at 10% of base traffic. Without budget, retries amplify a small failure into a large outage.
- Circuit breaker: closed (pass) -> open (fail fast after N failures) -> half-open (probe with one request) -> closed if probe succeeds.
- Tools: resilience4j, Hystrix (deprecated), Polly, Envoy outlier detection, Istio.

## Why It Matters

Reliability matters because real failures are partial and cascading, and recovery must protect the user promise instead of only restarting components. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with checkout when payment, inventory, email, or a regional dependency degrades.
2. Identify where Retries Timeouts Circuit Breakers changes the design.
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

Interviewers use Retries Timeouts Circuit Breakers to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Retries Timeouts Circuit Breakers to checkout when payment, inventory, email, or a regional dependency degrades. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> RetriesTimeoutsCircuitBreakers["Retries Timeouts Circuit Breakers"]
    RetriesTimeoutsCircuitBreakers --> Data[Data and state]
    RetriesTimeoutsCircuitBreakers --> Scale[Scale behavior]
    RetriesTimeoutsCircuitBreakers --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Senior Engineer Lens

- Retries are load multipliers unless bounded by deadlines, jitter, budgets, and idempotency.
- Circuit breakers protect dependencies but must define fallback and recovery behavior.
- Watch retry rate, timeout rate, breaker open duration, and downstream saturation together.

In a senior interview, connect the mechanism to blast radius, rollout, ownership, and the first operational signal that proves the design is failing.

## Applied Review Checklist

- Can you define the SLO or user-visible reliability target?
- Can you bound retries with timeout, backoff, jitter, and idempotency?
- Can you explain graceful degradation and disaster recovery?
- Can you name the alert and operator action?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](03-fault-tolerance.md) | [🏠 Home](../README.md) | [➡ Next](05-redundancy.md)
