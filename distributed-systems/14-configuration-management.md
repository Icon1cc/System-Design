# Configuration Management

## Intuition

Configuration Management is useful when you need to make a concrete design decision about coordination, ordering, and partial failure. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace an order pipeline spanning inventory, payment, fulfillment, and notifications. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Configuration Management focuses on the mechanism, guarantee, and operational tradeoff. This topic belongs to distributed systems. Focus on coordinating independent machines despite partial failure, imperfect clocks, and network partitions, then connect the mechanism to latency, correctness, reliability, security, and cost.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Centralized config store (etcd, Consul, Spring Cloud Config, AWS AppConfig, LaunchDarkly, Unleash) lets you change behavior without redeploy.
- Use for: feature flags, rate limits, log levels, A/B test cohorts, kill switches, maintenance modes.
- Push vs pull: push has latency advantage; pull has reliability advantage (cache last-known-good locally). Most production systems pull with cached fallback.
- Versioning + audit: every config change is a deploy event - track who, when, why, and have rollback.
- Schema validation at write time: prevent typos that bring down production.
- Failure mode: config service down and clients have no local cache - clients fail to start. Always cache last-known-good locally and bootstrap from cache.

## Why It Matters

Distributed systems topics matter because correctness can fail even when every single node appears healthy. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with an order pipeline spanning inventory, payment, fulfillment, and notifications.
2. Identify where Configuration Management changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

<!-- example:hand-tailored -->

A concrete bad-config rollout incident and the mitigation pattern.

**Setup**: feature-flag service pushes a config change "max_concurrent_uploads = 0" by mistake instead of "200". 50K uploads in flight start failing immediately.

**What happens without safeguards**:
- All clients pull new config within 30 seconds.
- Uploads start failing with rate-limit errors.
- Support tickets flood in within 2 minutes.
- Engineer rolls back via the same config service. Push takes another 30 seconds. Total impact: ~5 minutes.

**With staged rollout**:
- Config change is canaried at 1% for 10 minutes.
- Synthetic checks notice elevated upload-failure metric within 1 minute.
- Auto-rollback fires before the change reaches the other 99%.
- Total impact: ~1% of users for 60 seconds.

**With local cache and validation**:
- Each client validates the new config against a schema (`max_concurrent_uploads >= 1`).
- Clients reject the invalid config and continue with the last-known-good cached config.
- Total impact: zero, because the bad config never takes effect.

**Lessons**: every config change is a deploy. Use staged rollout, schema validation, and local cached fallback. Audit and version every change so rollback is one click. The senior signal is treating config infrastructure with the same rigor as code deploys.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Configuration Management to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Configuration Management to an order pipeline spanning inventory, payment, fulfillment, and notifications. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> ConfigurationManagement["Configuration Management"]
    ConfigurationManagement --> Data[Data and state]
    ConfigurationManagement --> Scale[Scale behavior]
    ConfigurationManagement --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Name the consistency guarantee and failure assumption.
- Explain quorum, ordering, clock, or ownership behavior.
- Watch partition, replay, and recovery signals.

## Applied Review Checklist

- Can you state the invariant that coordination protects?
- Can you handle duplicate, delayed, reordered, or lost messages?
- Can you explain partition behavior and recovery?
- Can you justify why simpler ownership is not enough?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](13-service-discovery.md) | [🏠 Home](../README.md) | [➡ Next](15-distributed-systems-interview-patterns.md)
