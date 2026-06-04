# Message Brokers

## Intuition

Message Brokers is useful when you need to make a concrete design decision about deployable infrastructure, managed services, cost, and operations. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a URL shortener mapped to compute, load balancers, databases, object storage, and queues. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Message Brokers focuses on the mechanism, guarantee, and operational tradeoff. Cloud infrastructure provides managed building blocks, but teams still own architecture, configuration, cost, and failure behavior.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Managed queues: SQS (AWS), Cloud Tasks (GCP), Azure Service Bus. No cluster management; just send and receive.
- Managed streams: Kinesis (AWS), Cloud Pub/Sub (GCP), Azure Event Hubs. Kafka-like with managed retention and scaling.
- SQS tradeoffs: simple, no ordering by default (FIFO queues do order), at-least-once delivery, max 256KB payload, max 14-day retention.
- Kinesis: ordered per shard, 7-day retention by default (extended up to 365 days), replay, pay per shard-hour.
- EventBridge: serverless event bus for routing cloud events between services by rule patterns. Excellent for loosely coupled microservice fanout.
- Selection: SQS for task queues and job scheduling; Kinesis/Pub/Sub for ordered streams and replay; EventBridge for cross-service event routing.
- Managed vs self-hosted Kafka: managed (MSK, Confluent Cloud) has lower ops burden but higher cost; self-hosted gives more control at ops complexity.

## Why It Matters

Cloud infrastructure matters because service limits, regions, IAM, networking, managed databases, and cost shape what the architecture can actually operate. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a URL shortener mapped to compute, load balancers, databases, object storage, and queues.
2. Identify where Message Brokers changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Deploy a service on paper, then name compute, network boundary, storage, autoscaling signal, rollout plan, and failure domain. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Message Brokers to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Message Brokers to a URL shortener mapped to compute, load balancers, databases, object storage, and queues. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> MessageBrokers["Message Brokers"]
    MessageBrokers --> Data[Data and state]
    MessageBrokers --> Scale[Scale behavior]
    MessageBrokers --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Name region, zone, network, IAM, and service limits.
- Define rollout, rollback, autoscaling, and cost guardrails.
- Watch capacity, saturation, error budgets, and spend.

## Applied Review Checklist

- Can you map every architecture box to an infrastructure primitive?
- Can you state what the team operates and what is managed?
- Can you connect cost, scaling, reliability, and deployment behavior?
- Can you include rollback, monitoring, and infrastructure ownership?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](07-object-storage.md) | [🏠 Home](../README.md) | [➡ Next](09-infrastructure-as-code.md)
