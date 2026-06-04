# Messaging and Streaming

## Overview

Queues, pub-sub, event streams, Kafka-style architecture, consumer groups, delivery semantics, dead-letter queues, and event-driven architecture.

## Why This Folder Matters

Messaging decouples work and absorbs bursts, but it also introduces lag, duplicates, ordering questions, and replay responsibilities.

## Who Should Read This Section

Use this section when work is slow, bursty, fanout-heavy, or safe to process asynchronously.

## What to Know Before Starting

Understand APIs, databases, retries, and basic distributed failure.

## How to Study

1. Separate commands, events, tasks, and streams.
2. Trace producer, broker, consumer, retry, dead-letter, and replay paths.
3. State the delivery guarantee and the idempotency requirement.

## Interview Focus

- Choose queues or streams based on workflow and replay needs.
- Explain at-least-once delivery, ordering, consumer groups, and dead letters.
- Name queue depth, lag, and duplicate-processing metrics.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- The async boundary has a clear reason.
- Consumers are idempotent where duplicate delivery is possible.
- Replay and poison-message handling are defined.

## Practice Exercise

Design notification delivery for email, SMS, and push. Include retries, dead letters, and user preference changes.

## Mermaid Map

```mermaid
flowchart LR
    N1[Producer]
    N2[Broker]
    N3[Consumer]
    N4[Retry]
    N5[Dead Letter]
    N6[Replay]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [Queues vs Streams](01-queues-vs-streams.md)
2. [Message Queues](02-message-queues.md)
3. [Pub Sub](03-pub-sub.md)
4. [Event Streaming](04-event-streaming.md)
5. [Kafka Style Architecture](05-kafka-style-architecture.md)
6. [Consumer Groups](06-consumer-groups.md)
7. [Delivery Semantics](07-delivery-semantics.md)
8. [Dead Letter Queues](08-dead-letter-queues.md)
9. [Event Driven Architecture](09-event-driven-architecture.md)
10. [Messaging Interview Patterns](10-messaging-interview-patterns.md)

## Files

| File | Purpose |
|---|---|
| [Queues vs Streams](01-queues-vs-streams.md) | Concept note |
| [Message Queues](02-message-queues.md) | Concept note |
| [Pub Sub](03-pub-sub.md) | Concept note |
| [Event Streaming](04-event-streaming.md) | Concept note |
| [Kafka Style Architecture](05-kafka-style-architecture.md) | Concept note |
| [Consumer Groups](06-consumer-groups.md) | Concept note |
| [Delivery Semantics](07-delivery-semantics.md) | Concept note |
| [Dead Letter Queues](08-dead-letter-queues.md) | Concept note |
| [Event Driven Architecture](09-event-driven-architecture.md) | Concept note |
| [Messaging Interview Patterns](10-messaging-interview-patterns.md) | Interview pattern review |

## What You Should Know After Finishing

- Use async work deliberately.
- Explain delivery and ordering semantics.
- Design resilient event-driven systems.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [Queues vs Streams](01-queues-vs-streams.md).

---
## Navigation

[⬅ Previous](../distributed-systems/README.md) | [🏠 Home](../README.md) | [➡ Next](01-queues-vs-streams.md)
