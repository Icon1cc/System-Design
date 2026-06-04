# LinkedIn Feed

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can rank posts, job updates, and network activity. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: rank posts, job updates, and network activity.
- Provide APIs for clients and internal services.
- Persist durable state for professional feed, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for professional feed.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of a professional-network feed:

- **DAU**: 50M DAU; 5% concurrent at peak = 2.5M concurrent.
- **Core action rate**: 5 interactions + 30 feed reads per user per day.
- **Average QPS**: writes 50M x 5 / 86,400 = 2.9K/s; reads = 50M x 30 / 86,400 = 17K/s; peak ~85K reads/s.
- **Graph size**: 50M users x average 500 connections = 25B edges; second-degree fanout drives candidate generation cost.
- **Storage growth**: 250M new posts/comments/day x 1 KB = 250 GB/day at 3x replication = 750 GB/day.
- **Ranking compute**: each feed render scores ~300 candidates; candidate generation traverses second-degree edges with caching.
- **Dominant pressure**: graph traversal latency and ranking compute per feed render.
- **Design implication**: edge-store with adjacency lists in cache, candidate generation pre-computed and refreshed on connection events, ranking service horizontally scaled, fallback to chronological if ranking SLO breaches.

## API Design

```text
GET /v1/feed
POST /v1/posts
POST /v1/connections
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `posts(post_id, author_id, visibility)`
- `connections(user_id, connected_user_id)`
- `feed_candidates(user_id, post_id, reason)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
flowchart LR
    Writer[Post writer] --> Fanout[Fanout service]
    Fanout --> FeedCache[(Feed cache)]
    Viewer[Viewer] --> FeedAPI[Feed API]
    FeedAPI --> FeedCache
    FeedAPI --> Ranking[Ranking service]
    Ranking --> Viewer
```

## Detailed Component Design

Split the LinkedIn Feed design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Graph relationships plus feed candidate store and ranking features. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache first feed page and profile snippets. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Candidate generation separated from ranking and rendering. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Privacy filtering and personalized ranking latency. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a LinkedIn feed problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Professional graph, post store, visibility rules, company/page state, and moderation state. |
| Derived systems | Feed candidates, ranking features, notification fanout, search index, and engagement analytics. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Feed reads, graph traversal, and ranking feature computation dominate. Enterprise tenants and viral posts create skew. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache candidate sets and graph neighborhoods with invalidation on block, privacy, or connection changes. State what stale data means to the user. |
| Security boundary | Protect professional privacy, enterprise boundaries, blocked users, and moderation decisions. |

## Concrete Failure Scenarios

- Ranking failures should fall back to safe recency ordering. Privacy changes must be enforced even if candidate cache lags.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track feed p99, ranking timeouts, graph lookup latency, privacy-filter drops, and candidate freshness.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

More personalized ranking improves relevance but can hide freshness, increase latency, and make results harder to explain.

## Staff-Level Interview Drills

- How does feed design differ for companies versus people?
- How do connection changes affect cached candidates?
- What can be precomputed overnight versus computed online?

## Interview Explanation Script

"I will frame this as a LinkedIn Feed design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](14-google-search.md) | [🏠 Home](../README.md) | [➡ Next](16-uber-ride-sharing.md)
