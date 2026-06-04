# Fundamentals

## Overview

Core vocabulary, workflows, state, latency, reliability, scalability, and interview mindset.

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

## Beginner Progression

- Start with users, workflows, data, latency, availability, and scaling vocabulary.
- Practice by explaining one request path without naming any vendor technology.
- Advance only when you can describe the source of truth, failure path, and tradeoff in plain language.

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

- [What Is System Design](01-what-is-system-design.md)
- [Why System Design Matters](02-why-system-design-matters.md)
- [How the Internet Works](03-how-the-internet-works.md)
- [Client Server Model](04-client-server-model.md)
- [Latency Throughput Bandwidth](05-latency-throughput-bandwidth.md)
- [Availability Reliability Scalability](06-availability-reliability-scalability.md)
- [Stateful vs Stateless Systems](07-stateful-vs-stateless-systems.md)
- [Synchronous vs Asynchronous Communication](08-synchronous-vs-asynchronous-communication.md)
- [Horizontal vs Vertical Scaling](09-horizontal-vs-vertical-scaling.md)
- [System Design Interview Mindset](10-system-design-interview-mindset.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../README.md) | [🏠 Home](../README.md) | [➡ Next](01-what-is-system-design.md)
