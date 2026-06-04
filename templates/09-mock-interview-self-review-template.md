# Mock Interview Self Review Template

## Intuition

Mock Interview Self Review Template is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

## Explanation

This topic connects requirements, data flow, ownership, scale, failure handling, and operational signals. Treat each section as a way to justify a design decision instead of naming technology by habit.

## Why It Matters

This matters because system design interviews and production reviews both reward clear tradeoff reasoning. A useful answer explains what improves, what gets worse, and how the system will be measured after launch.

## Example

Trace one request through the normal path, then trace the same request through a retry, cache miss, overloaded dependency, or partial failure. The second trace usually reveals the real design tradeoff.

## When to Use This Template

Use this template when you need a repeatable structure for architecture thinking. Fill it in with concrete assumptions, numbers, diagrams, and tradeoffs. Do not treat it as a checklist to paste into every answer without judgment.

## Context

- Problem:
- Users:
- Primary workflow:
- Out of scope:
- Existing constraints:

## Requirements

### Functional Requirements

- Requirement 1:
- Requirement 2:
- Requirement 3:

### Non-Functional Requirements

- Availability:
- Latency:
- Throughput:
- Durability:
- Security:
- Cost:

## Capacity Estimation

- Daily active users:
- Requests per user per day:
- Read/write ratio:
- Peak multiplier:
- Average payload size:
- Storage growth per day:
- Retention:

## API and Data Model

```text
POST /v1/resources
GET /v1/resources/{id}
GET /v1/resources?cursor={cursor}&limit={limit}
```

Entities:

- Entity:
- Important fields:
- Indexes:
- Ownership:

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

- Timeout policy:
- Retry policy:
- Idempotency strategy:
- Degradation behavior:
- Recovery process:

## Observability

- Metrics:
- Logs:
- Traces:
- Alerts:
- Dashboards:

## Final Summary

Write a short paragraph explaining the design, the main tradeoff, and the first bottleneck you would expect.

## Interview Angle

Use this topic to show judgment under constraints. Start from requirements, explain the mechanism, name the tradeoff, and state the metric or failure mode you would watch.

## Common Mistakes

- Starting with tools before requirements.
- Skipping the source of truth or ownership boundary.
- Ignoring retries, stale data, overload, security, or observability.
- Failing to explain the tradeoff and the metric that would validate it.

## Mini Exercise

Write a five-minute answer for this topic. Include the user workflow, one data model choice, one failure mode, one tradeoff, and one metric.

---
## Navigation

[⬅ Previous](08-case-study-template.md) | [🏠 Home](../README.md) | [➡ Next](10-architecture-decision-record-template.md)
