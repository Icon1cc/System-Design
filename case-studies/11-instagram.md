# Instagram

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can upload media and serve personalized image/video feeds. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: upload media and serve personalized image/video feeds.
- Provide APIs for clients and internal services.
- Persist durable state for photo feed, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for photo feed.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of Instagram:

- **DAU**: 500M DAU; 10% concurrent at peak = 50M concurrent.
- **Core action rate**: 1 post + 50 image/video views per user per day.
- **Average QPS**: posts 500M / 86,400 = 5.8K/s; views = 500M x 50 / 86,400 = 290K/s.
- **Peak QPS** (5x): posts ~29K/s, views ~1.45M/s.
- **Storage growth**: 500M posts/day x 3 MB media + 1 KB metadata + derivatives = ~5 MB/post = 2.5 PB/day raw; 3x replication for durability + erasure coding for cold tier.
- **Bandwidth at peak**: 1.45M views/s x 500 KB rendered = 5.8 Tbps origin; CDN cache > 95% reduces origin to < 300 Gbps.
- **Dominant pressure**: media egress and feed ranking for the home and explore tabs.
- **Design implication**: CDN-first delivery with signed URLs, async media pipeline (transcode, thumbnail, moderation), separate feed and explore ranking services, hot-creator pre-positioning to nearby edges.

## API Design

```text
POST /v1/media
GET /v1/feed
POST /v1/media/{id}/likes
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `media(media_id, owner_id, type, caption)`
- `media_assets(media_id, variant, object_uri)`
- `likes(media_id, user_id)`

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

Split the Instagram design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Media bytes in object storage; metadata and social graph in databases suited to access patterns. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

CDN immutable media variants and cache feed pages briefly. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Async media processing and hybrid feed fanout. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Media processing backlogs and hot influencer posts. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a Instagram-style media feed problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Media metadata, object pointers, author graph, captions, comments, likes, and visibility state. |
| Derived systems | Feed cache, story trays, thumbnail variants, search tags, and recommendation features. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | CDN bandwidth, image/video transformations, feed reads, and celebrity writes dominate. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Use versioned media objects and CDN caching. Keep social graph and visibility checks fresh enough to avoid exposing private media. State what stale data means to the user. |
| Security boundary | Moderation, copyright reports, private accounts, comment abuse controls, and secure media URLs are core. |

## Concrete Failure Scenarios

- Upload can succeed while processing is incomplete. Clients need status and fallback thumbnails rather than broken posts.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track upload-to-visible time, CDN hit rate, transform failures, feed p99, and moderation queue age.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Precomputing feeds and media variants improves reads but increases storage, invalidation, and write amplification.

## Staff-Level Interview Drills

- How are stories different from permanent posts?
- How do private-account changes affect cached feeds?
- Which video variants are generated eagerly?

## Interview Explanation Script

"I will frame this as a Instagram design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](10-facebook-news-feed.md) | [🏠 Home](../README.md) | [➡ Next](12-youtube.md)
