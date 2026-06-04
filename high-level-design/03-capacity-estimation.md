# Capacity Estimation

## Intuition

Capacity Estimation is useful when you need to make a concrete design decision about complete architecture presentation and tradeoff reasoning. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a notification system with requirements, estimates, APIs, data, components, and failure handling. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Capacity Estimation focuses on turning product usage into design-changing numbers. Estimate QPS, peak multiplier, payload size, storage growth, bandwidth, fanout, queue depth, and external quota only when they influence architecture choices.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Estimation goal: determine dominant pressures (reads, writes, storage, bandwidth, compute) to justify component choices.
- Formula chain: DAU -> daily ops -> QPS (÷86400) -> peak QPS (x5) -> storage growth (ops x bytes) -> bandwidth (QPS x payload).
- Orders of magnitude matter more than exact numbers: 1K vs 10K vs 100K QPS drive completely different architecture choices.
- Name the dominant pressure: "write-heavy with high fanout" drives a different design than "read-heavy with cacheable responses".
- Avoid false precision: "11,574 QPS" signals bad calibration. "~10K QPS" is the right answer.
- Use estimates to size: cache working set, partition count, connection pool, queue depth, CDN egress budget.

## Why It Matters

HLD topics matter because senior interviews and production reviews test whether every box exists for a requirement and has an owner. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a notification system with requirements, estimates, APIs, data, components, and failure handling.
2. Identify where Capacity Estimation changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

<!-- example:hand-tailored -->

A worked end-to-end estimation for a notification service at 10M DAU.

**Inputs**:
- 10M daily active users.
- Average 10 notifications per user per day (mix of push, email, SMS).
- Mix: 70% push (free), 25% email (cheap), 5% SMS (paid, $0.01 per message).

**Step 1, daily ops**: 10M x 10 = 100M notifications per day.

**Step 2, average QPS**: 100M / 86,400 = ~1,160 notifications per second.

**Step 3, peak QPS** (5x burst for marketing campaigns and morning send windows): ~5,800 per second.

**Step 4, channel breakdown at peak**:
- Push: 5,800 x 0.70 = ~4,060 per second.
- Email: 5,800 x 0.25 = ~1,450 per second.
- SMS: 5,800 x 0.05 = ~290 per second.

**Step 5, storage growth**: 100M records per day x 1 KB per record (id, user, channel, template, status, attempts, timestamp) = 100 GB per day. With 30-day retention and replication factor 3 = 9 TB of hot operational data; older records archived.

**Step 6, bandwidth**: notifications themselves are small (less than 1 KB body). Outbound to providers is bounded by per-provider API limits, not bandwidth.

**Step 7, cost-driving dimension**: SMS at 5M per day x $0.01 = $50K per day = $1.5M per month. SMS dwarfs every other cost line.

**Step 8, dominant pressure**: external provider rate limits (FCM, APNs, SES, SMS gateway) and per-user-channel quotas. Compute and storage are not the bottleneck at this scale.

**Step 9, design implication**: durable queue per channel sized for 5x burst; per-provider worker pool with bounded concurrency and circuit breaker; rate limit per user per channel to prevent spam and cost runaway; SMS budget cap with automatic fallback to email or push.

This example shows the calculation chain in action. Numbers are interview-scale anchors; the point is to demonstrate which line item dominates and why that drives the architecture.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Capacity Estimation to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Capacity Estimation to a notification system with requirements, estimates, APIs, data, components, and failure handling. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> CapacityEstimation["Capacity Estimation"]
    CapacityEstimation --> Data[Data and state]
    CapacityEstimation --> Scale[Scale behavior]
    CapacityEstimation --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Practical Interview Upgrade

- Estimate only numbers that change the design: QPS, peak multiplier, payload size, storage growth, and fanout.
- Call out the dominant resource: CPU, memory, disk, network, external API quota, or human operations.
- Use estimates to justify partitioning, cache placement, queue depth, and retention.

## Design Pressure Test

Before moving on, answer: what breaks first at 10x load, what data can be stale, what operation must be idempotent, and what alert catches user pain before executives do?

## HLD Production Checklist

- State the primary user workflow, explicit exclusions, and the non-functional target that shapes the design.
- Use estimates to justify the first cache, queue, partition, replica, or regional boundary.
- Name source-of-truth data, derived stores, idempotent operations, and rebuild paths.
- Close with the first bottleneck, failure mode, security boundary, observability signal, and accepted tradeoff.

## Applied Review Checklist

- Can you connect every component to a requirement?
- Can you name source-of-truth and derived stores?
- Can you show read, write, async, and failure paths?
- Can you close with bottleneck, metric, security boundary, and tradeoff?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](02-requirements-functional-non-functional.md) | [🏠 Home](../README.md) | [➡ Next](04-api-contracts.md)
