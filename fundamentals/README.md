# Fundamentals

## Overview

Core vocabulary for users, workflows, state, latency, reliability, scalability, and the interview mindset.

## Why This Folder Matters

System design gets easier when every later topic can be tied back to a user promise, a source of truth, and a failure mode. This folder builds that base before introducing specialized infrastructure.

## Who Should Read This Section

Start here if you are new to system design, returning after a break, or struggling to explain why components exist in a design.

## What to Know Before Starting

Basic programming experience and familiarity with client and server applications are enough.

## How to Study

1. Read the files in numeric order because each term depends on the previous mental model.
2. After each file, explain the user workflow, state boundary, and failure path without notes.
3. Draw one small request path before moving to the next file.

## Interview Focus

- Clarify users, workflows, and success criteria before drawing infrastructure.
- Name the source of truth, derived data, and first scaling limit.
- Explain latency, availability, reliability, and statefulness in plain language.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- You can define each term with a real product example.
- You can explain what changes at 10x traffic.
- You can state one metric that proves the design is healthy.

## Practice Exercise

Pick a familiar app and describe it using users, clients, servers, state, latency, availability, scaling, and one failure scenario.

## Mermaid Map

```mermaid
flowchart LR
    N1[Users]
    N2[Workflows]
    N3[State]
    N4[Latency]
    N5[Scale]
    N6[Failure]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [What Is System Design](01-what-is-system-design.md)
2. [Why System Design Matters](02-why-system-design-matters.md)
3. [How the Internet Works](03-how-the-internet-works.md)
4. [Client Server Model](04-client-server-model.md)
5. [Latency Throughput Bandwidth](05-latency-throughput-bandwidth.md)
6. [Availability Reliability Scalability](06-availability-reliability-scalability.md)
7. [Stateful vs Stateless Systems](07-stateful-vs-stateless-systems.md)
8. [Synchronous vs Asynchronous Communication](08-synchronous-vs-asynchronous-communication.md)
9. [Horizontal vs Vertical Scaling](09-horizontal-vs-vertical-scaling.md)
10. [System Design Interview Mindset](10-system-design-interview-mindset.md)

## Files

| File | Purpose |
|---|---|
| [What Is System Design](01-what-is-system-design.md) | Concept note |
| [Why System Design Matters](02-why-system-design-matters.md) | Concept note |
| [How the Internet Works](03-how-the-internet-works.md) | Concept note |
| [Client Server Model](04-client-server-model.md) | Concept note |
| [Latency Throughput Bandwidth](05-latency-throughput-bandwidth.md) | Concept note |
| [Availability Reliability Scalability](06-availability-reliability-scalability.md) | Concept note |
| [Stateful vs Stateless Systems](07-stateful-vs-stateless-systems.md) | Concept note |
| [Synchronous vs Asynchronous Communication](08-synchronous-vs-asynchronous-communication.md) | Concept note |
| [Horizontal vs Vertical Scaling](09-horizontal-vs-vertical-scaling.md) | Concept note |
| [System Design Interview Mindset](10-system-design-interview-mindset.md) | Concept note |

## What You Should Know After Finishing

- Explain system design as a set of explicit tradeoffs.
- Use consistent vocabulary across later folders.
- Avoid jumping to tools before requirements.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [What Is System Design](01-what-is-system-design.md).

---
## Navigation

[⬅ Previous](../README.md) | [🏠 Home](../README.md) | [➡ Next](01-what-is-system-design.md)
