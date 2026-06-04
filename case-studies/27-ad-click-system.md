# Ad Click System

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can record ad impressions and clicks for billing and analytics. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: record ad impressions and clicks for billing and analytics.
- Provide APIs for clients and internal services.
- Persist durable state for ad clicks, ownership, status, and auditability.
- Support asynchronous work when processing is slow, bursty, or fanout-heavy.
- Provide operator visibility into important state transitions and failures.

## Non-Functional Requirements

- Keep common interactive requests within a few hundred milliseconds when dependencies are healthy.
- Preserve acknowledged user-visible writes and make retries safe.
- Scale stateless services horizontally.
- Avoid a single hot partition for the dominant read or write path.
- Enforce authentication, authorization, abuse protection, and data privacy.

## Assumptions

Assume a global product with uneven traffic, mobile and web clients, and a first version deployed in one primary region. Expand to multiple regions only after naming which data can be replicated asynchronously and which data needs stronger coordination.

## Capacity Estimation

Use numbers to shape the design:

- Start with 10 million daily active users unless the interviewer gives another number.
- Estimate average and peak reads, writes, storage growth, and bandwidth for ad clicks.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of an ad-click logging and attribution system:

- **Impressions**: 1B/day; ~12K/s average; 60K/s peak.
- **Click-through rate**: 1% baseline = 120 clicks/s average, 600 peak.
- **Conversions**: 1% of clicks convert = 1.2 conversions/s average; long-tail attribution windows (7-30 days).
- **Storage growth**: impressions at 200 bytes = ~200 GB/day; clicks ~250 MB/day; full event log retained for billing audit.
- **Attribution latency**: clicks should be billable within minutes; conversions joined within the attribution window via streaming join.
- **Fraud filtering**: must reject duplicate or invalid clicks before billing; idempotency keys per impression.
- **Dominant pressure**: exactly-once billing semantics under retries and the streaming join for conversion attribution.
- **Design implication**: append-only impression and click streams (Kafka or equivalent), idempotency on click ingest, streaming attribution joiner with windowed state, daily reconciliation for billing accuracy, separate fast counter store for advertiser dashboards.

## API Design

```text
POST /v1/impressions
POST /v1/clicks
GET /v1/reports
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `impressions(impression_id, campaign_id, user_id)`
- `clicks(click_id, impression_id, timestamp)`
- `billing_events(account_id, amount, status)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
flowchart LR
    Client[Client] --> API[API layer]
    API --> Service[Core service for Ad Click System]
    Service --> Cache[(Cache)]
    Service --> Store[(Primary data store)]
    Service --> Events[(Event pipeline)]
    Events --> Analytics[Analytics and monitoring]
```

## Detailed Component Design

Split the Ad Click System design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Event stream for high-volume ingestion; durable billing ledger for charged events. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache campaign configuration; avoid caching final billing decisions. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Partition streams by campaign/account and aggregate asynchronously. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Fraud detection, deduplication, and billing correctness. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a ad click tracking problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Ad impression and click events, campaign configuration, billing rules, and attribution windows. |
| Derived systems | Aggregated reports, fraud scores, budget counters, and real-time pacing state. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Event ingestion and aggregation dominate. Click spikes and bot traffic can exceed normal user traffic. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache campaign metadata and budget snapshots, but validate spend-impacting state with atomic counters or durable logs. State what stale data means to the user. |
| Security boundary | Fraud detection, bot filtering, advertiser isolation, and auditability are core requirements. |

## Concrete Failure Scenarios

- Duplicate clicks and delayed events must not overbill. Use event IDs, idempotent ingestion, and reconciliation.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track ingest lag, duplicate rate, fraud rejection, budget overspend, aggregation delay, and reconciliation mismatch.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Real-time reporting is valuable but expensive and approximate. Batch reconciliation is slower but more accurate for billing.

## Staff-Level Interview Drills

- How do you avoid charging twice for duplicate clicks?
- How do late events affect attribution?
- What is the difference between analytics and billing correctness?

## Interview Explanation Script

"I will frame this as a Ad Click System design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

## Follow-Up Questions

- Which data must be strongly consistent and which data can lag?
- What changes if traffic is 10 times larger?
- How would this design work across multiple regions?
- What is the first metric that would alert you to a bad user experience?
- How would you backfill, reprocess, or rebuild derived data?

## Interview Angle

Use this file to show judgment under constraints. Start from the user promise, make ownership explicit, choose the simplest viable design, and close with the risk and metric you would watch.

## Common Mistakes

- Designing derived caches or indexes as if they were the source of truth.
- Ignoring duplicate requests, retries, and idempotency.
- Skipping access control and abuse prevention.
- Forgetting to explain why the database choice fits the access pattern.
- Drawing asynchronous components without explaining ordering and replay.

## Mini Exercise

Change one constraint: 10x traffic, strict multi-region availability, or strong consistency for the main write. Explain exactly which component changes first and which tradeoff becomes worse.

---
## Navigation

[⬅ Previous](26-search-autocomplete.md) | [🏠 Home](../README.md) | [➡ Next](28-recommendation-system.md)
