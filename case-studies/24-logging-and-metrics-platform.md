# Logging and Metrics Platform

## Intuition

Logging and Metrics Platform is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

## Explanation

This topic connects requirements, data flow, ownership, scale, failure handling, and operational signals. Treat each section as a way to justify a design decision instead of naming technology by habit.

## Why It Matters

This matters because system design interviews and production reviews both reward clear tradeoff reasoning. A useful answer explains what improves, what gets worse, and how the system will be measured after launch.

## Example

Trace one request through the normal path, then trace the same request through a retry, cache miss, overloaded dependency, or partial failure. The second trace usually reveals the real design tradeoff.

## Problem Statement

Design a production-grade system that can ingest logs and metrics, query them, and alert on them. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: ingest logs and metrics, query them, and alert on them.
- Provide APIs for clients and internal services.
- Persist durable state for observability platform, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for observability platform.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## API Design

```text
POST /v1/logs
POST /v1/metrics
GET /v1/query
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `log_events(tenant_id, stream, timestamp, body)`
- `metric_samples(tenant_id, series, timestamp, value)`
- `alert_rules(rule_id, expression)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
flowchart LR
    Client[Client] --> API[API layer]
    API --> Service[Core service for Logging and Metrics Platform]
    Service --> Cache[(Cache)]
    Service --> Store[(Primary data store)]
    Service --> Events[(Event pipeline)]
    Events --> Analytics[Analytics and monitoring]
```

## Detailed Component Design

The API gateway authenticates callers, applies rate limits, validates request shape, and forwards accepted work. The core service owns business rules and writes the source of truth. Background workers handle retries, fanout, aggregation, moderation, indexing, notification, or external provider calls depending on the workflow. Derived systems such as caches, search indexes, analytics stores, and recommendation stores should be rebuildable from durable records or event logs.

## Database Choice

Append-only log storage, time-series metrics store, and query indexes. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache dashboards and frequent queries; never hide ingestion lag. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Partition by tenant and time; control cardinality and retention. Add read replicas, partitions, queues, and regional deployment only when the estimates or failure requirements justify them. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is High-cardinality metrics, ingestion spikes, and query cost. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a logging and metrics platform problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Ingested telemetry records, tenant configuration, retention policy, and alert rules. |
| Derived systems | Aggregations, dashboards, indexes, anomaly results, and alert notification state. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Write ingestion, cardinality, compression, and retention dominate. Query load is spiky during incidents. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache dashboard queries and common aggregations. Limit high-cardinality labels before they poison storage and query cost. State what stale data means to the user. |
| Security boundary | Enforce tenant isolation, redact secrets, protect logs containing PII, and audit query access. |

## Concrete Failure Scenarios

- Telemetry ingestion should shed low-priority data before affecting critical control paths. Alert pipelines need dedupe and suppression.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- The platform must observe itself: ingest lag, dropped samples, query p99, cardinality growth, alert delay, and storage cost.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

High-resolution metrics improve debugging but explode cost. Sampling and aggregation reduce cost but hide rare events.

## Staff-Level Interview Drills

- How do you control metric cardinality?
- What happens if ingestion falls behind during an incident?
- How are alerts deduplicated and routed?

## Interview Explanation Script

"I will clarify the core workflow and scale, then design APIs and the data model before drawing infrastructure. I will keep source-of-truth writes correct, use derived systems for speed, isolate slow work asynchronously, and explain how the design handles retries, failure, security, and observability."

## Follow-Up Questions

- Which data must be strongly consistent and which data can lag?
- What changes if traffic is 10 times larger?
- How would this design work across multiple regions?
- What is the first metric that would alert you to a bad user experience?
- How would you backfill, reprocess, or rebuild derived data?

## Interview Angle

Use this topic to show judgment under constraints. Start from requirements, explain the mechanism, name the tradeoff, and state the metric or failure mode you would watch.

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

[⬅ Previous](23-dropbox-google-drive.md) | [🏠 Home](../README.md) | [➡ Next](25-distributed-cache.md)
