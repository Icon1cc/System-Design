# Kafka-Style Architecture

## Intuition

Kafka-Style Architecture is useful when you need to make a concrete design decision about asynchronous delivery, fanout, replay, and lag. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace notification delivery across email, SMS, push, retries, and dead letters. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Kafka-Style Architecture focuses on the mechanism, guarantee, and operational tradeoff. Kafka-style streams retain ordered logs by partition. They support replay, consumer groups, and high-throughput event processing.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Brokers: hold partitions; replicate to followers. Leader handles reads/writes for a partition; followers replicate.
- Producers: send records with key (-> partition) and value. Acks: 0 (fire-forget), 1 (leader only), all (in-sync replicas).
- Consumers: pull from partition with offset; commit offset to track progress. Consumer group balances partitions across members.
- Replication factor (RF): typically 3. min.insync.replicas (typically 2) prevents writes if too few replicas alive.
- Log compaction: keep latest value per key, compact old versions; useful for state-snapshot streams.
- Operational signals: under-replicated partitions, leader-election rate, consumer lag, ISR shrinks.
- Alternatives with similar shape: Pulsar (separated compute/storage), Kinesis (managed), Redpanda (Kafka-compatible, no JVM).

## Why It Matters

Messaging choices matter because queues and streams move complexity from request latency into delivery guarantees, retries, and operations. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with notification delivery across email, SMS, push, retries, and dead letters.
2. Identify where Kafka-Style Architecture changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Design async notification or analytics ingestion, then define ordering key, retry policy, dead-letter handling, and consumer lag alerts. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Kafka-Style Architecture to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Kafka-Style Architecture to notification delivery across email, SMS, push, retries, and dead letters. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Producers[Producers] --> Broker1[Broker partition 0]
    Producers --> Broker2[Broker partition 1]
    Broker1 --> GroupA[Consumer group A]
    Broker2 --> GroupA
    Broker1 --> GroupB[Consumer group B]
    Broker2 --> GroupB
```

## Staff-Level Review Lens

- Define delivery semantics and idempotent consumers.
- Name ordering, replay, retention, and dead-letter policy.
- Watch queue depth, lag, retry rate, and poison-message volume.

## Applied Review Checklist

- Can you distinguish tasks, commands, events, and streams?
- Can you state delivery semantics and idempotency needs?
- Can you define retry, dead-letter, replay, and ordering behavior?
- Can you monitor lag, queue depth, poison messages, and duplicate work?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](04-event-streaming.md) | [🏠 Home](../README.md) | [➡ Next](06-consumer-groups.md)
