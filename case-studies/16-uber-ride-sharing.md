# Uber Ride Sharing

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can match riders and drivers using location streams. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: match riders and drivers using location streams.
- Provide APIs for clients and internal services.
- Persist durable state for ride matching, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for ride matching.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of a ride-sharing system:

- **User base**: 100M riders, 5M drivers; 1M active drivers concurrently at peak.
- **Driver location updates**: 4 Hz per active driver = 4M updates/s sustained; 20M/s spikes during shift handovers.
- **Trip volume**: 20M trips/day = 230 trips/s average; ~1,200 trips/s peak in dense city evenings.
- **Match latency SLO**: < 2 s from rider request to driver assignment; matching window scans the geohash cells around the rider.
- **Storage growth**: location stream at 4M/s x 100 bytes = 400 MB/s = ~35 TB/day; archived after a short hot retention.
- **Geohash hot-cells**: a single Manhattan precision-7 cell can hit 5K updates/s on Saturday night; precision and load-shedding matter.
- **Dominant pressure**: location-stream ingest and hot-cell write contention during the matching window.
- **Design implication**: geosharded matching workers with consistent-hash failover, in-memory hot-cell store with TTL'd entries, compare-and-set on driver state to prevent double-dispatch, persistent trip ledger with state machine for billing accuracy.

## API Design

```text
POST /v1/rides
PUT /v1/drivers/{id}/location
POST /v1/rides/{id}/accept
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `drivers(driver_id, status, geohash, last_seen)`
- `rides(ride_id, rider_id, status, pickup)`
- `trip_events(ride_id, event_type, created_at)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
%% production-audit-diagram
flowchart LR
    Rider[Rider app] --> RideAPI[Ride request API]
    Driver[Driver app] --> LocationStream[Location stream]
    LocationStream --> GeoIndex[(Regional geo index)]
    RideAPI --> Matcher[Matching service]
    GeoIndex --> Matcher
    Matcher --> TripStore[(Trip state store)]
    Matcher --> Dispatch[Dispatch and offer queue]
    Dispatch --> Driver
    Driver --> Accept[Accept API]
    Accept --> TripStore
    TripStore --> Payment[Payment workflow]
```

## Detailed Component Design

Split the Uber Ride Sharing design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Geospatial index for active drivers; trip state in transactional store. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache nearby driver candidates only briefly because locations change rapidly. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Partition location streams by geohash; keep matching regional. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Location freshness, race conditions, and payment completion. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a Uber-style ride sharing problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Trip state machine, rider and driver identities, accepted match, fare state, and payment status. |
| Derived systems | Active driver geospatial index, ETA estimates, heat maps, surge features, and notification queues. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Location update ingestion, nearby-driver queries, and dispatch race handling dominate. Dense cities create hot geohashes. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache nearby candidates for seconds, not minutes. Use location freshness and driver status to discard stale matches. State what stale data means to the user. |
| Security boundary | Protect real-time location, prevent spoofing, enforce driver eligibility, and audit support actions. |

## Domain Deep Dive

- Keep matching regional and time-bound; stale location is dangerous when dispatching drivers.
- Model ride state transitions explicitly from requested to matched, accepted, in progress, completed, canceled, and disputed.
- Use geospatial partitioning carefully because dense city blocks can create hot cells.

## Concrete Failure Scenarios

- Two riders must not be assigned the same driver. Dispatch needs compare-and-set or reservation state with expiry.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track match latency, acceptance rate, stale-location rate, dispatch conflicts, ETA error, and payment completion latency.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Regional matching reduces latency and data movement but makes cross-region failover harder. Strong trip state prevents duplicate rides but adds coordination.

## Staff-Level Interview Drills

- How do you prevent double assignment of a driver?
- How do dense city hot spots change partitioning?
- What happens if payment succeeds but trip completion update fails?

## Interview Explanation Script

"I will frame this as a Uber Ride Sharing design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](15-linkedin-feed.md) | [🏠 Home](../README.md) | [➡ Next](17-airbnb-booking.md)
