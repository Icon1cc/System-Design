# Cost Tradeoffs

## Intuition

Cost Tradeoffs is useful when you need to make a concrete design decision about complete architecture presentation and tradeoff reasoning. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a notification system with requirements, estimates, APIs, data, components, and failure handling. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Cost Tradeoffs focuses on the mechanism, guarantee, and operational tradeoff. Cost is an architecture constraint. Storage retention, data transfer, overprovisioning, and model inference can dominate bills.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Every architecture decision has a cost dimension: compute, storage, network, engineering time, operational burden.
- CDN: reduces origin compute and bandwidth costs; adds CDN cost. Net positive for read-heavy public content.
- Multi-region: adds ~3x infrastructure cost; justified by regulatory requirements or latency SLO for global users.
- Managed vs self-hosted: managed services cost 2-5x more per unit but save engineering operations time.
- Caching: in-memory cache costs RAM; saves DB compute. Justify with cache hit rate and DB cost per query.
- The senior signal: you can roughly size the monthly cost of your design and identify the top-three cost drivers.

## Why It Matters

HLD topics matter because senior interviews and production reviews test whether every box exists for a requirement and has an owner. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a notification system with requirements, estimates, APIs, data, components, and failure handling.
2. Identify where Cost Tradeoffs changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

<!-- example:hand-tailored -->

A worked monthly cost decomposition for the same 10M-DAU notification service used in capacity estimation.

**Compute (services + workers)**:
- Stateless API tier: 10 m5.large instances at ~$70 each = ~$700.
- Per-channel workers (push, email, SMS): 30 m5.large = ~$2,100.
- **Total compute: ~$2,800 per month.**

**Storage**:
- Operational DB (Postgres managed): 9 TB hot at $0.10 per GB-month = ~$900.
- Object storage for templates, attachments, audit log: ~1 TB at $0.023 per GB-month = ~$25.
- **Total storage: ~$925 per month.**

**Network**:
- Egress to providers: notifications are small; outbound bandwidth ~5 TB per month at $0.02 per GB = ~$100.
- Cross-region replication for HA: ~$200.
- **Total network: ~$300 per month.**

**Queue infrastructure**:
- Managed Kafka or Pub/Sub at 100M events per day x 30 days = 3B events per month, ~$2,000 per month.

**Third-party providers**:
- Push (FCM, APNs): free.
- Email (SES at $0.10 per 1,000): 25M x 30 = 750M per month / 1,000 x $0.10 = $75 per month. Practically free.
- **SMS (Twilio at ~$0.01 per message): 5M x 30 = 150M per month x $0.01 = $1.5M per month.**

**Observability**:
- Metrics, logs, traces ingest at scale: ~$3,000 per month.

**Total monthly cost**: ~$1.51M, dominated almost entirely by SMS.

**Top three cost drivers**:
1. SMS provider (~99% of total cost).
2. Observability ingest (~0.2%).
3. Queue infrastructure (~0.13%).

**Design implication**: every architecture decision must be evaluated through the SMS lens. Reducing SMS by 10% saves $150K per month, vastly more than any infrastructure optimization. Concrete moves: aggressive de-duplication of triggered SMS, fallback to push or email when push token is registered, regional SMS routing to cheaper carriers, batch SMS approvals instead of per-event.

The lesson: at most scales, infrastructure cost is a rounding error compared to per-unit external costs. Cost-tradeoff thinking starts with finding the dominant line, not optimizing the cheapest line.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Cost Tradeoffs to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Cost Tradeoffs to a notification system with requirements, estimates, APIs, data, components, and failure handling. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> CostTradeoffs["Cost Tradeoffs"]
    CostTradeoffs --> Data[Data and state]
    CostTradeoffs --> Scale[Scale behavior]
    CostTradeoffs --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Practical Interview Upgrade

- Tie cost to workload shape: storage, bandwidth, compute, memory, managed-service requests, and human operations.
- Name the cost of overengineering, not only cloud spend.
- Use retention, sampling, tiering, autoscaling, and caching with explicit quality tradeoffs.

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

[⬅ Previous](10-security-plan.md) | [🏠 Home](../README.md) | [➡ Next](12-how-to-present-hld-in-interviews.md)
