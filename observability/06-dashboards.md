# Dashboards

## Intuition

Dashboards is useful when you need to make a concrete design decision about production visibility, debugging, and actionable alerts. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a chat message send path across services, queues, workers, and storage. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Dashboards focuses on the mechanism, guarantee, and operational tradeoff. Observability answers why the system behaves a certain way. Logs, metrics, and traces should be designed with questions in mind.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Dashboards exist for: incident response (focused), executive (high-level), capacity (trend).
- Each dashboard has one audience and one purpose. Mixing them dilutes both.
- Layout: top-level health (RED/USE), drill-down per dependency, then resource detail. Read top to bottom.
- Hot spots first: errors and saturation panels at the top; less-urgent metrics below.
- Annotations: deploys, config changes, known incidents. Correlate metric changes to events.
- Avoid: dashboards with 50 panels (no one reads them), dashboards without owners (rot), dashboards that duplicate alerts (read-only is fine).
- Tooling: Grafana (open source), Datadog, New Relic, CloudWatch dashboards. Same hygiene rules apply.

## Why It Matters

Observability matters because logs, metrics, traces, alerts, and dashboards only help when they answer concrete operational questions. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a chat message send path across services, queues, workers, and storage.
2. Identify where Dashboards changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

<!-- example:hand-tailored -->

Concrete metric layouts for the three dashboard audiences in a typical web service.

**Incident-response dashboard** (focused, real-time, top-of-funnel):
- Top row: SLO error budget remaining (28-day window) and burn rate.
- Second row: request rate, error rate, p50/p95/p99 latency for top 5 endpoints.
- Third row: per-dependency saturation (DB connection pool, cache hit rate, queue depth, downstream service p95).
- Fourth row: deploy markers and config-change annotations on the time axis.
- Time range: last 6 hours by default, drill-down to last hour.
- Goal: an on-call engineer paged at 3 AM can answer "what is broken right now" in under 30 seconds.

**Capacity dashboard** (trend, weekly review):
- Top row: peak QPS per day for the last 30 days, with auto-scaling event annotations.
- Second row: storage growth per service, projected runway.
- Third row: cost per request, broken down by infra category.
- Fourth row: tail-latency trend (p99) over the last 30 days; flag drift > 10%.
- Time range: 30 days; drill-down to weekly.
- Goal: capacity planner can answer "where is the next bottleneck and when do we hit it" in 5 minutes.

**Executive dashboard** (high-level, monthly):
- Single row: monthly availability percentage, total user-impacting minutes.
- Single row: monthly cost vs budget.
- Single row: top 3 incident summaries with action-item completion rate.
- Time range: trailing 12 months.
- Goal: a director can understand health and trend in one screen, no drill-down expected.

The mistake to avoid: one dashboard with 50 panels trying to serve all three audiences. None of them get answered well.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Dashboards to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Dashboards to a chat message send path across services, queues, workers, and storage. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> Dashboards["Dashboards"]
    Dashboards --> Data[Data and state]
    Dashboards --> Scale[Scale behavior]
    Dashboards --> Failure[Failure handling]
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

[⬅ Previous](05-alerting.md) | [🏠 Home](../README.md) | [➡ Next](07-monitoring-user-experience.md)
