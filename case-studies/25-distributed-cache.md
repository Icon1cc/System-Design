# Distributed Cache

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can provide low-latency shared key-value caching. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: provide low-latency shared key-value caching.
- Provide APIs for clients and internal services.
- Persist durable state for distributed cache, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for distributed cache.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of a distributed cache like a Memcached or Redis tier:

- **Throughput**: 10M ops/s aggregate across the cluster at peak.
- **Hot working set**: 1 TB across 50 nodes (20 GB/node); 100 byte average key + 1 KB average value.
- **Per-node QPS**: 200K ops/s/node sustained, 500K burst.
- **Latency SLO**: < 1 ms p99 for in-region client; degrades caching value above 5 ms.
- **Eviction rate**: working set churn ~5%/min on hot keys = 50 GB/min evicted across the cluster; eviction algorithm matters.
- **Replication**: read replicas for hot keys; consistent-hash ring for partitioning by key.
- **Dominant pressure**: per-node memory bandwidth, network round-trip, and hot-key skew.
- **Design implication**: consistent hashing with vnodes, in-memory store with policy-driven eviction (W-TinyLFU or LRU), client-side request coalescing for hot keys, async replication for read scaling, careful TTL management to bound staleness.

## API Design

```text
GET /v1/cache/{key}
PUT /v1/cache/{key}
DELETE /v1/cache/{key}
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `cache_entries(key, value, ttl, version)`
- `nodes(node_id, status, hash_range)`
- `evictions(key, reason, time)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
flowchart LR
    Client[Client] --> API[API layer]
    API --> Service[Core service for Distributed Cache]
    Service --> Cache[(Cache)]
    Service --> Store[(Primary data store)]
    Service --> Events[(Event pipeline)]
    Events --> Analytics[Analytics and monitoring]
```

## Detailed Component Design

Split the Distributed Cache design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

In-memory nodes with consistent hashing and optional persistence for recovery. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

The system itself is the cache; metadata about nodes must be strongly managed. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Use consistent hashing, replication, and client-side routing or proxy routing. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Hot keys, node churn, and stale replicated values. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a distributed cache problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Cache configuration, ownership ring, health state, and optional backing store for authoritative data. |
| Derived systems | Replica placement, hot-key telemetry, eviction stats, and client routing maps. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Read QPS, hot keys, memory pressure, and network bandwidth dominate. Write traffic matters for invalidation and replication. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | This is the cache, so explain TTLs, eviction, consistency, replication, warmup, and stale-read semantics clearly. State what stale data means to the user. |
| Security boundary | Protect tenant isolation, encrypt sensitive values, and prevent cache poisoning from untrusted clients. |

## Concrete Failure Scenarios

- Node loss must remap keys without a total cache miss storm. Hot keys need replication or request coalescing.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track hit rate, p99 get/set latency, eviction rate, memory fragmentation, key skew, and remap storms.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Replication improves availability and hot-key handling but increases memory and write amplification. Consistent hashing limits remapping but complicates balancing.

## Staff-Level Interview Drills

- How does the cluster rebalance after node failure?
- How do you handle a single extremely hot key?
- What stale data is acceptable?

## Interview Explanation Script

"I will frame this as a Distributed Cache design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](24-logging-and-metrics-platform.md) | [🏠 Home](../README.md) | [➡ Next](26-search-autocomplete.md)
