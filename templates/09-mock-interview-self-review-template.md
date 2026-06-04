# Mock Interview Self Review Template

## Intuition

Use this template as a reusable thinking scaffold, not as text to paste into an answer. Every blank should become a concrete assumption, number, API, invariant, or tradeoff.

## Explanation

Templates help when they preserve order: requirements before components, data ownership before storage choices, and failure behavior before final polish.

## Why It Matters

Templates matter because they reduce omissions, but they become harmful when they hide weak assumptions or produce generic diagrams.

## Example

Fill the template for one familiar product, then delete any section that does not change a decision and strengthen the sections that reveal risk.

## When to Use This Template

Use this template when you need a repeatable structure for architecture thinking. Fill it in with concrete assumptions, numbers, diagrams, and tradeoffs. Do not treat it as a checklist to paste into every answer without judgment.

## Context

- Problem: describe the user-facing workflow and outcome.
- Users: name primary actors and their most important action.
- Primary workflow: write the happy path in one sentence.
- Out of scope: list features intentionally deferred.
- Existing constraints: note latency, compliance, data, team, or platform limits.

## Requirements

### Functional Requirements

- Requirement 1: concrete behavior the system must provide.
- Requirement 2: second required behavior or workflow.
- Requirement 3: third required behavior or workflow.

### Non-Functional Requirements

- Availability: target and degraded-mode expectation.
- Latency: p95 or p99 target for the critical path.
- Throughput: average and peak request or job rate.
- Durability: acknowledged data loss tolerance and recovery target.
- Security: auth, authorization, privacy, abuse, and audit constraints.
- Cost: budget driver and expected optimization lever.

## Capacity Estimation

- Daily active users: assumed user count and active ratio.
- Requests per user per day: reads, writes, and burst behavior.
- Read/write ratio: dominant path and design implication.
- Peak multiplier: expected burst over average traffic.
- Average payload size: request, response, and stored record sizes.
- Storage growth per day: raw and replicated growth.
- Retention: deletion, archival, and compliance period.

## API and Data Model

```text
POST /v1/resources
GET /v1/resources/{id}
GET /v1/resources?cursor={cursor}&limit={limit}
```

Entities:

- Entity: domain object that owns important state.
- Important fields: identifiers, status, owner, timestamps, and invariants.
- Indexes: access-pattern driven primary and secondary indexes.
- Ownership: service or team responsible for correctness.

## Architecture Diagram

```mermaid
flowchart LR
    Client[Client] --> API[API layer]
    API --> Service[Service]
    Service --> Store[(Store)]
    Service --> Cache[(Cache)]
    Service --> Queue[(Queue)]
    Queue --> Worker[Worker]
```

## Tradeoff Analysis

| Option | Benefits | Costs | When to Choose |
| --- | --- | --- | --- |
| Simple baseline | Easy to build and debug | Limited scale | Early stage or low traffic |
| Cached reads | Lower latency and load | Stale data risk | Read-heavy workloads |
| Async processing | Smooths bursts | Delayed completion | Slow or bursty workflows |
| Partitioning | Scales storage and writes | Operational complexity | Data no longer fits one node |

## Failure Handling

- Timeout policy: per-dependency deadline and user-visible behavior.
- Retry policy: bounded retries with backoff, jitter, and idempotency.
- Idempotency strategy: key, storage, result replay, and expiry.
- Degradation behavior: optional features to disable before core workflow fails.
- Recovery process: replay, rebuild, backfill, failover, or manual repair path.

## Observability

- Metrics: user-impact, saturation, correctness, and cost signals.
- Logs: structured events with correlation IDs and safe fields.
- Traces: critical path spans across services and async boundaries.
- Alerts: actionable user-impact or error-budget signals.
- Dashboards: views for traffic, errors, latency, saturation, and business health.

## Template Quality Checks

- Every filled field should change a design decision or clarify a constraint.
- Replace generic service and database labels with ownership-specific names.
- Keep source-of-truth state, derived state, async work, and failure behavior explicit.

## Final Summary

Write a short paragraph explaining the design, the main tradeoff, and the first bottleneck you would expect.

## Interview Angle

Use this file to show judgment under constraints. Start from the user promise, make ownership explicit, choose the simplest viable design, and close with the risk and metric you would watch.

## Common Mistakes

- Starting with tools before requirements.
- Skipping the source of truth or ownership boundary.
- Ignoring retries, stale data, overload, security, or observability.
- Failing to explain the tradeoff and the metric that would validate it.

## Mini Exercise

Write a five-minute answer using this file. Include the user workflow, source of truth, one boundary decision, one failure mode, one tradeoff, and one metric.

---
## Navigation

[⬅ Previous](08-case-study-template.md) | [🏠 Home](../README.md) | [➡ Next](10-architecture-decision-record-template.md)
