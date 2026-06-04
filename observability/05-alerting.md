# Alerting

## Intuition

Alerting is useful when you need to make a concrete design decision about production visibility, debugging, and actionable alerts. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a chat message send path across services, queues, workers, and storage. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Alerting focuses on the mechanism, guarantee, and operational tradeoff. Observability answers why the system behaves a certain way. Logs, metrics, and traces should be designed with questions in mind.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Alerts must be actionable and aligned to SLOs. "Disk 80%" without action plan = noise.
- Alert on user-visible symptoms first (latency, errors), internal metrics second.
- Multi-window, multi-burn-rate: page on fast SLO burn (e.g., 14.4x burn for 1h consumes 2% of monthly budget) and slow burn (e.g., 6x for 6h).
- Thresholds: prefer percentile-based (p99 > 500ms) over averages; prefer relative (5% increase from baseline) over absolute when seasonality matters.
- Alert routing: page for actionable, ticket for non-urgent, dashboard for awareness. Different signals deserve different urgencies.
- Anti-patterns: alert on every metric (alarm fatigue), alert on infrequent events (noisy false positives), alert without runbook link.
- Tooling: PagerDuty, Opsgenie, VictorOps for paging; Alertmanager, Datadog Monitors, Grafana Alerts for definition.

## Why It Matters

Observability matters because logs, metrics, traces, alerts, and dashboards only help when they answer concrete operational questions. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a chat message send path across services, queues, workers, and storage.
2. Identify where Alerting changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Debug a slow checkout or chat send by following correlation IDs, traces, queue lag, dependency errors, and user-impact metrics. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Alerting to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Alerting to a chat message send path across services, queues, workers, and storage. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> Alerting["Alerting"]
    Alerting --> Data[Data and state]
    Alerting --> Scale[Scale behavior]
    Alerting --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Start from the question the operator must answer.
- Choose metrics, logs, and traces with cardinality in mind.
- Alert on user impact and actionable saturation.

## Applied Review Checklist

- Can you choose logs, metrics, traces, and events for the right job?
- Can you track latency, errors, saturation, and correctness?
- Can you connect traces across sync and async boundaries?
- Can you define an alert that points to a useful runbook action?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](04-tracing.md) | [🏠 Home](../README.md) | [➡ Next](06-dashboards.md)
