# Twitter X Feed

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can publish posts and build ranked timelines. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: publish posts and build ranked timelines.
- Provide APIs for clients and internal services.
- Persist durable state for social feed, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for social feed.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of a Twitter-style feed:

- **DAU and concurrency**: 250M DAU; 5% concurrent at peak = 12.5M concurrent.
- **Core action rate**: 2 posts + 50 timeline reads per user per day.
- **Average QPS**: posts 250M x 2 / 86,400 = 5.8K/s; reads 250M x 50 / 86,400 = 145K/s.
- **Peak QPS** (5x): posts ~29K/s, reads ~725K/s.
- **Storage growth**: 500M posts/day x 280 bytes = 140 GB/day text + media references; with 3x = 420 GB/day.
- **Fanout amplification**: average 200 followers means each post writes to 200 home timelines = 1.16M timeline writes/s avg, 5.8M/s peak.
- **Celebrity skew**: a 100M-follower account posting once = 100M timeline writes; would saturate fanout queues without hybrid pull.
- **Dominant pressure**: fanout writes to follower timelines and tail latency on celebrity reads.
- **Design implication**: hybrid fanout-on-write for normal users, fanout-on-read merge for celebrities (threshold ~100K followers), pre-ranked timeline cache with bounded length, and write-amplification budgets per producer.

## API Design

```text
POST /v1/posts
GET /v1/feed
POST /v1/follows
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `posts(post_id, author_id, body, created_at)`
- `follows(follower_id, followee_id)`
- `timeline_entries(user_id, post_id, rank, created_at)`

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

Split the Twitter X Feed design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Posts in durable store; follows in graph-friendly store; timelines in cache/materialized table. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache home timelines and author profiles; invalidate or append on new posts. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Hybrid fanout: push for normal users, pull for celebrity users. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Celebrity fanout, ranking freshness, and abuse moderation. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Domain-Specific Gotchas

- **Hybrid fanout threshold**: switch from fanout-on-write to fanout-on-read at ~100K followers. Below that, write amplification is bounded; above that, a single celebrity post writes 1M+ timeline entries and saturates the queue. The threshold is tunable per region and per writer load.
- **Tombstone deletion semantics**: deleted posts must clear from cached timelines within seconds. Use tombstone records that timeline reads filter out, plus a TTL-bounded async invalidation across timeline shards.
- **Ranking timeout fallback**: if the ranking service exceeds its 100ms p95 budget, fall back to chronological order or a previously cached ranked timeline. Never block feed render on ranking.
- **Deletion visibility window**: privacy and legal requirements demand deletions reflect within minutes globally; combine immediate write-side tombstone with worst-case TTL on cached entries.
- **Celebrity reply trees**: reply fanout from a celebrity post can itself become a hot partition. Apply the same hybrid model recursively for replies of replies.

<!-- gotchas:hand-tailored -->

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a Twitter/X feed problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Post store, follow graph, visibility policy, and author account state. |
| Derived systems | Home timeline cache, ranking features, search index, notifications, and analytics. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Read-heavy feed traffic, celebrity fanout, and write bursts dominate. Hot authors create uneven load. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache home timelines and author timelines separately. Invalidate or filter when posts are deleted or visibility changes. State what stale data means to the user. |
| Security boundary | Enforce blocks, mutes, protected accounts, spam limits, and account compromise controls. |

## Concrete Failure Scenarios

- Fanout worker lag should degrade freshness, not block posting. Timeline caches must filter deleted or private content at read time if invalidation lags.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track timeline generation latency, fanout lag, cache hit rate, celebrity queue depth, and ranking feature freshness.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Push fanout gives fast reads for normal users. Pull avoids write explosions for celebrities. Hybrid is usually the interview answer.

## Staff-Level Interview Drills

- How do celebrity accounts change the architecture?
- Where do privacy and deletion filters run?
- What ranking features can lag without breaking correctness?

## Interview Explanation Script

"I will frame this as a Twitter X Feed design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](08-whatsapp-messenger.md) | [🏠 Home](../README.md) | [➡ Next](10-facebook-news-feed.md)
