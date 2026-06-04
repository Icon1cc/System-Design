# URL Shortener

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can turn long URLs into compact redirectable codes. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: turn long URLs into compact redirectable codes.
- Provide APIs for clients and internal services.
- Persist durable state for short links, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for short links.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of a URL shortener:

- **DAU and concurrency**: 100M DAU; assume 1% concurrent at peak = 1M concurrent users.
- **Core action rate**: 0.1 short-URL creations + 10 redirects per user per day.
- **Average write QPS**: 100M x 0.1 / 86,400 = 116 writes/s; reads = 100M x 10 / 86,400 = 11.6K QPS.
- **Peak QPS** (5x burst): writes ~580/s, reads ~58K/s.
- **Storage growth**: 10M new short URLs/day x 500 bytes = 5 GB/day; 1-year footprint with replication factor 3 ~5.5 TB.
- **Bandwidth at peak**: 58K QPS x 200 byte redirect response = ~93 Mbps origin if no cache.
- **Dominant pressure**: read traffic; redirects must be cache hits with sub-10ms p99.
- **Design implication**: drives an in-memory hot redirect cache with high hit rate, write path optimized for unique-id generation, and TTL-based expiration to bound storage growth.

## API Design

```text
POST /v1/links
GET /{short_code}
PATCH /v1/links/{short_code}
GET /v1/links/{short_code}/stats
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `links(short_code, long_url, owner_id, expires_at, created_at)`
- `click_events(short_code, country, device, referrer, clicked_at)`
- `abuse_reports(short_code, reason, status)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
flowchart LR
    User[User] --> API[Shorten API]
    API --> Generator[Key generator]
    Generator --> DB[(URL mapping store)]
    User --> Redirect[Redirect service]
    Redirect --> Cache[(Hot URL cache)]
    Redirect --> DB
    Redirect --> Analytics[Click analytics]
```

## Detailed Component Design

Split the URL Shortener design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Key-value lookup by short code with a relational table for ownership and analytics events streamed separately. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache hot redirects at the edge and in an application cache; never cache unsafe or blocked links for too long. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Redirect reads dominate, so scale redirect services and CDN/cache layers before write APIs. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Hot celebrity links and abuse detection latency. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a URL shortener problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | URL mapping row keyed by short code, with owner, destination, expiry, status, and abuse state. |
| Derived systems | Redirect cache, click analytics, search/admin views, and abuse classifiers. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Redirect QPS and hot-link skew dominate. Creation writes are small, while analytics events can exceed mapping writes by orders of magnitude. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache enabled mappings by short code with fast purge on disable. Do not put click analytics on the redirect critical path. State what stale data means to the user. |
| Security boundary | Validate destinations, rate limit creation, scan malware/phishing, and keep an operator path for emergency disable. |

## Concrete Failure Scenarios

- A cache miss storm or disabled malicious link must not overload the mapping store. Serve stale only for known safe enabled links and make takedown invalidation explicit.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track redirect p99, cache hit rate, mapping-store saturation, takedown propagation delay, and click-event backlog.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Random keys avoid collisions but are less human friendly. Custom aliases improve product value but need ownership checks and collision handling.

## Staff-Level Interview Drills

- How would you handle one short link receiving 10 million requests per minute?
- How fast can a malicious link be disabled globally?
- What analytics are allowed to lag without hurting redirect latency?

## Interview Explanation Script

"I will frame this as a URL Shortener design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](README.md) | [🏠 Home](../README.md) | [➡ Next](02-rate-limiter.md)
