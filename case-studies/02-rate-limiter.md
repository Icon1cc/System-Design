# Rate Limiter

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can protect APIs from abusive or accidental traffic bursts. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: protect APIs from abusive or accidental traffic bursts.
- Provide APIs for clients and internal services.
- Persist durable state for rate limits, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for rate limits.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of a distributed rate limiter:

- **Throughput**: 1B API requests/day across all tenants = 11.6K QPS average; 60K QPS at peak.
- **Tenants and keys**: 100K tenants x 10 limit dimensions per tenant = 1M counter keys hot.
- **Counter ops**: each request triggers 1-2 counter reads + 1 increment; ~120K op/s peak.
- **Memory**: 1M keys x 100 bytes (window state + metadata) = 100 MB hot working set per region; cluster of 3 nodes for replication.
- **Latency budget**: must add < 5 ms p99 to every request, so the limiter sits in-process or behind a sub-ms RPC to a co-located service.
- **Dominant pressure**: counter read-modify-write contention on the hottest tenants.
- **Design implication**: shard counters by tenant_id, use atomic increments (Redis `INCRBY` with TTL or token-bucket script), and degrade open if the limiter is unreachable rather than failing the API.

## API Design

```text
POST /v1/limits/check
PUT /v1/policies/{policy_id}
GET /v1/usage/{subject_id}
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `policies(policy_id, limit, window, algorithm)`
- `counters(subject_id, policy_id, window_start, count)`
- `decisions(subject_id, allowed, reason, created_at)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
flowchart LR
    Client[Client] --> Gateway[API gateway]
    Gateway --> Limiter[Limiter service]
    Limiter --> Redis[(Counter store)]
    Limiter -->|allow| App[Application]
    Limiter -->|deny| TooMany[429 response]
```

## Detailed Component Design

Split the Rate Limiter design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Redis-style atomic counters or token buckets for hot decisions; durable policy store for configuration. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache policies locally with short TTLs; counters live in a fast shared store. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Shard counters by subject and policy; keep limiter close to the gateway. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Clock skew, hot API keys, and inconsistent decisions across regions. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a rate limiter problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Policy definitions and atomic usage counters for each subject, endpoint, tenant, and time window. |
| Derived systems | Local policy cache, decision logs, and abuse dashboards. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Decision latency is the product. Every protected request adds one limiter check, so counter storage hot keys matter more than policy writes. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache policies locally, but keep counters atomic in Redis, a purpose-built counter service, or sharded in-memory replicas with bounded inconsistency. State what stale data means to the user. |
| Security boundary | Protect against IP rotation, shared NAT unfairness, bot token farming, and tenant-level quota bypass. |

## Concrete Failure Scenarios

- Decide fail-open for low-risk endpoints and fail-closed for write, payment, login, or abuse-sensitive endpoints. Document the blast radius.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track allow/deny rate, counter-store p99, hot subjects, policy-cache staleness, and fail-open decisions.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Token bucket allows bursts and simpler operation. Sliding window is fairer but more expensive. Fixed window is cheap but creates boundary spikes.

## Staff-Level Interview Drills

- What happens if the counter store is unavailable?
- How do you prevent one tenant from creating hot counter keys?
- How would regional limits combine with a global tenant quota?

## Interview Explanation Script

"I will frame this as a Rate Limiter design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](01-url-shortener.md) | [🏠 Home](../README.md) | [➡ Next](03-pastebin.md)
