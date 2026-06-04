# Reliability

## Overview

Reliability basics, SLOs, fault tolerance, retries, timeouts, circuit breakers, redundancy, degradation, disaster recovery, chaos engineering, and incidents.

## Why This Folder Matters

Reliable systems keep the user promise during expected failure. This folder turns failure handling into explicit design choices instead of afterthoughts.

## Who Should Read This Section

Use this section when failures, on-call risk, incident response, or uptime targets matter.

## What to Know Before Starting

Understand APIs, databases, caching, and distributed systems basics.

## How to Study

1. Define the user-visible reliability target before adding mechanisms.
2. Trace timeout, retry, circuit breaker, fallback, and recovery behavior.
3. Connect each reliability choice to an SLO or incident scenario.

## Interview Focus

- Explain retries with bounds, backoff, jitter, and idempotency.
- Discuss graceful degradation and disaster recovery.
- Name alerts and runbook actions, not only architecture boxes.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- The design fails predictably instead of cascading.
- Critical workflows have recovery and rollback plans.
- Reliability is measured with user-visible signals.

## Practice Exercise

Write a failure plan for checkout when inventory, payment, or email delivery is degraded.

## Mermaid Map

```mermaid
flowchart LR
    N1[SLO]
    N2[Failure]
    N3[Timeout]
    N4[Retry]
    N5[Fallback]
    N6[Recovery]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [Reliability Basics](01-reliability-basics.md)
2. [SLOs SLIs SLAs](02-slos-slis-slas.md)
3. [Fault Tolerance](03-fault-tolerance.md)
4. [Retries Timeouts Circuit Breakers](04-retries-timeouts-circuit-breakers.md)
5. [Redundancy](05-redundancy.md)
6. [Graceful Degradation](06-graceful-degradation.md)
7. [Disaster Recovery](07-disaster-recovery.md)
8. [Chaos Engineering](08-chaos-engineering.md)
9. [Incident Response](09-incident-response.md)
10. [Reliability Interview Patterns](10-reliability-interview-patterns.md)

## Files

| File | Purpose |
|---|---|
| [Reliability Basics](01-reliability-basics.md) | Foundational concept note |
| [SLOs SLIs SLAs](02-slos-slis-slas.md) | Concept note |
| [Fault Tolerance](03-fault-tolerance.md) | Concept note |
| [Retries Timeouts Circuit Breakers](04-retries-timeouts-circuit-breakers.md) | Concept note |
| [Redundancy](05-redundancy.md) | Concept note |
| [Graceful Degradation](06-graceful-degradation.md) | Concept note |
| [Disaster Recovery](07-disaster-recovery.md) | Concept note |
| [Chaos Engineering](08-chaos-engineering.md) | Concept note |
| [Incident Response](09-incident-response.md) | Concept note |
| [Reliability Interview Patterns](10-reliability-interview-patterns.md) | Interview pattern review |

## What You Should Know After Finishing

- Design for partial failure.
- Use reliability patterns without creating retry storms.
- Discuss incident behavior in interviews.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [Reliability Basics](01-reliability-basics.md).

---
## Navigation

[⬅ Previous](../architecture-patterns/README.md) | [🏠 Home](../README.md) | [➡ Next](01-reliability-basics.md)
