# Mock Interview Self Review Template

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

---
## Navigation

[⬅ Previous](08-case-study-template.md) | [🏠 Home](../README.md) | [➡ Next](10-architecture-decision-record-template.md)
