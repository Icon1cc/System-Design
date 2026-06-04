# Observability

## Overview

Logging, metrics, tracing, alerting, dashboards, user experience monitoring, and debugging distributed systems.

## Why This Folder Matters

You cannot operate what you cannot understand. Observability connects architecture decisions to production behavior and user impact.

## Who Should Read This Section

Use this section when you need to debug, monitor, or explain how operators know a system is healthy.

## What to Know Before Starting

Understand request flow, service boundaries, and failure handling.

## How to Study

1. Separate logs, metrics, traces, events, and dashboards by purpose.
2. Define golden signals for one real workflow.
3. Trace one user request across services and async work.

## Interview Focus

- Add observability to every critical path, not as a final checkbox.
- Explain p95, p99, saturation, error budget, and queue lag.
- State what alert fires first and what an operator does next.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Every critical workflow has latency, error, saturation, and correctness signals.
- Traces connect synchronous and asynchronous work where practical.
- Alerts are actionable and tied to user impact.

## Practice Exercise

Define logs, metrics, traces, dashboards, and alerts for a chat message send path.

## Mermaid Map

```mermaid
flowchart LR
    N1[Logs]
    N2[Metrics]
    N3[Traces]
    N4[Dashboards]
    N5[Alerts]
    N6[Runbooks]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [Observability Basics](01-observability-basics.md)
2. [Logging](02-logging.md)
3. [Metrics](03-metrics.md)
4. [Tracing](04-tracing.md)
5. [Alerting](05-alerting.md)
6. [Dashboards](06-dashboards.md)
7. [Monitoring User Experience](07-monitoring-user-experience.md)
8. [Debugging Distributed Systems](08-debugging-distributed-systems.md)
9. [Observability Interview Patterns](09-observability-interview-patterns.md)

## Files

| File | Purpose |
|---|---|
| [Observability Basics](01-observability-basics.md) | Foundational concept note |
| [Logging](02-logging.md) | Concept note |
| [Metrics](03-metrics.md) | Concept note |
| [Tracing](04-tracing.md) | Concept note |
| [Alerting](05-alerting.md) | Concept note |
| [Dashboards](06-dashboards.md) | Concept note |
| [Monitoring User Experience](07-monitoring-user-experience.md) | Concept note |
| [Debugging Distributed Systems](08-debugging-distributed-systems.md) | Concept note |
| [Observability Interview Patterns](09-observability-interview-patterns.md) | Interview pattern review |

## What You Should Know After Finishing

- Instrument designs with practical signals.
- Debug failures across service boundaries.
- Explain operational readiness in interviews.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [Observability Basics](01-observability-basics.md).

---
## Navigation

[⬅ Previous](../reliability/README.md) | [🏠 Home](../README.md) | [➡ Next](01-observability-basics.md)
