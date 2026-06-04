# Messaging and Streaming

## Overview

Queues, pub-sub, event streaming, consumer groups, delivery semantics, dead letters, and event-driven architecture.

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

1. [Queues vs Streams](01-queues-vs-streams.md)
2. [Message Queues](02-message-queues.md)
3. [Pub-Sub](03-pub-sub.md)
4. [Event Streaming](04-event-streaming.md)
5. [Kafka-Style Architecture](05-kafka-style-architecture.md)
6. [Consumer Groups](06-consumer-groups.md)
7. [Delivery Semantics](07-delivery-semantics.md)
8. [Dead Letter Queues](08-dead-letter-queues.md)
9. [Event Driven Architecture](09-event-driven-architecture.md)
10. [Messaging Interview Patterns](10-messaging-interview-patterns.md)

## Files

- [Queues vs Streams](01-queues-vs-streams.md)
- [Message Queues](02-message-queues.md)
- [Pub-Sub](03-pub-sub.md)
- [Event Streaming](04-event-streaming.md)
- [Kafka-Style Architecture](05-kafka-style-architecture.md)
- [Consumer Groups](06-consumer-groups.md)
- [Delivery Semantics](07-delivery-semantics.md)
- [Dead Letter Queues](08-dead-letter-queues.md)
- [Event Driven Architecture](09-event-driven-architecture.md)
- [Messaging Interview Patterns](10-messaging-interview-patterns.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../distributed-systems/README.md) | [🏠 Home](../README.md) | [➡ Next](01-queues-vs-streams.md)
