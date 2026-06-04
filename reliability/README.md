# Reliability

## Overview

SLOs, fault tolerance, retries, timeouts, circuit breakers, redundancy, degradation, recovery, chaos, and incidents.

## Why This Folder Matters

This folder turns broad system design knowledge into concrete decisions. Study it by connecting each topic to a user workflow, a source of truth, a scaling limit, a failure mode, and an operational signal.

## How to Study

1. Read the files in numeric order.
2. Explain each topic out loud without looking at the notes.
3. Draw the main data flow or decision flow.
4. Complete the mini exercise in each file.
5. Revisit the common mistakes before practicing case studies or mocks.

## Interview Focus

- Start from requirements before naming components.
- Name the source of truth and any derived state.
- Explain latency, consistency, durability, cost, and operational tradeoffs.
- Cover failure handling, security, and observability.
- Close with the first bottleneck and the metric that would reveal it.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Tie the topic to a concrete workflow before memorizing terms.
- Explain ownership, tradeoff, failure behavior, and operational signal.
- Use the mini exercises and common mistakes to pressure-test understanding.

## Practice Exercise

Pick one file from this folder and summarize it in five minutes. Include intuition, mechanism, why it matters, one example, one interview tradeoff, one common mistake, and one follow-up question.

## Senior Review Lens

- Tie every reliability mechanism to a user-visible promise and a blast radius.
- Expect follow-ups about overload, retries, regional failure, rollback, and incident ownership.
- A senior answer names what degrades, what fails closed, and what gets paged.

## Mermaid Map

```mermaid
flowchart LR
    Read[Read in order] --> Explain[Explain out loud]
    Explain --> Draw[Draw the flow]
    Draw --> Exercise[Do the mini exercise]
    Exercise --> Review[Review mistakes]
    Review --> Practice[Use in cases or mocks]
```

## Recommended Reading Order

1. [Reliability Basics](01-reliability-basics.md)
2. [Slos Slis Slas](02-slos-slis-slas.md)
3. [Fault Tolerance](03-fault-tolerance.md)
4. [Retries Timeouts Circuit Breakers](04-retries-timeouts-circuit-breakers.md)
5. [Redundancy](05-redundancy.md)
6. [Graceful Degradation](06-graceful-degradation.md)
7. [Disaster Recovery](07-disaster-recovery.md)
8. [Chaos Engineering](08-chaos-engineering.md)
9. [Incident Response](09-incident-response.md)
10. [Reliability Interview Patterns](10-reliability-interview-patterns.md)

## Files

- [Reliability Basics](01-reliability-basics.md)
- [Slos Slis Slas](02-slos-slis-slas.md)
- [Fault Tolerance](03-fault-tolerance.md)
- [Retries Timeouts Circuit Breakers](04-retries-timeouts-circuit-breakers.md)
- [Redundancy](05-redundancy.md)
- [Graceful Degradation](06-graceful-degradation.md)
- [Disaster Recovery](07-disaster-recovery.md)
- [Chaos Engineering](08-chaos-engineering.md)
- [Incident Response](09-incident-response.md)
- [Reliability Interview Patterns](10-reliability-interview-patterns.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../architecture-patterns/README.md) | [🏠 Home](../README.md) | [➡ Next](01-reliability-basics.md)
