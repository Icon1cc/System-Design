# Facebook News Feed

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can rank personalized stories from friends, pages, and groups. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: rank personalized stories from friends, pages, and groups.
- Provide APIs for clients and internal services.
- Persist durable state for news feed, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for news feed.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of a Facebook-style news feed:

- **User base**: 2B users; 25% DAU x 30% concurrent = 150M concurrent at peak.
- **Core action rate**: 1 post or interaction + 30 feed reads per user per day.
- **Average QPS**: posts 2B x 0.25 / 86,400 = 5.8K/s; reads 2B x 0.25 x 30 / 86,400 = 175K/s.
- **Peak QPS** (5x): posts ~29K/s, reads ~870K/s.
- **Ranking compute**: each feed render scores ~500 candidates with an ML model at ~5 ms/candidate batch = ~250 ms ranking latency per request; horizontal scaling required for sub-200ms p95.
- **Storage growth**: 500M new posts + edges/day x 1 KB = 500 GB/day text + edge data; 3x replication = 1.5 TB/day.
- **Dominant pressure**: ranking compute per feed render, privacy-filter joins on every candidate.
- **Design implication**: candidate generation precomputed and cached, ranking service stateless and horizontally scaled, privacy filter applied at read time as the source of truth, fallback to chronological feed if ranking SLO breaches.

## API Design

```text
GET /v1/feed
POST /v1/stories
POST /v1/reactions
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `stories(story_id, actor_id, type, created_at)`
- `edges(user_id, target_id, edge_type)`
- `feed_items(user_id, story_id, score)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
%% production-audit-diagram
flowchart LR
    Author[Author] --> PostAPI[Post service]
    PostAPI --> PostStore[(Post store)]
    PostAPI --> Fanout[Fanout workers]
    Fanout --> Timeline[(Candidate timeline cache)]
    Graph[(Social graph)] --> Fanout
    Viewer[Viewer] --> FeedAPI[Feed API]
    FeedAPI --> Timeline
    FeedAPI --> Privacy[Privacy filter]
    FeedAPI --> Ranker[Ranking service]
    Privacy --> Ranker
    Ranker --> Response[Personalized feed]
```

## Detailed Component Design

Split the Facebook News Feed design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Graph data for relationships; feed candidates and story metadata stored separately. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache candidate lists and ranked pages for short periods. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Separate candidate generation, ranking, and feed assembly services. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Ranking latency, privacy filtering, and stale stories. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Domain-Specific Gotchas

- **Privacy filter placement**: enforce privacy and block lists POST-ranking but BEFORE returning to the client. Pre-ranking filtering wastes ranking compute on rejected candidates; post-return is too late and leaks data. Pre-filter at candidate generation when a clear audience tag exists.
- **Candidate staleness window**: timeline candidates refresh every 5 minutes via fanout workers. Ranking model retrains nightly. The user-visible feed is therefore 0-5 minutes stale on candidates and up to 24 hours stale on ranking weights. Acceptable for product, important to monitor.
- **Ranking SLO and fallback**: 200ms p95 ranking budget. If exceeded, fall back to either (a) cached ranked candidates from last successful run, or (b) chronological. Always degrade rather than block the render.
- **Audience invalidation**: changing post visibility (public to friends-only) must invalidate cached timeline entries for all viewers. Use audience version stamps so a stale cache entry can be detected and rejected at read time.
- **Multi-actor edge writes**: comments, reactions, and reshares all generate edges that update candidate timelines. Coalesce edge writes per post within short windows to avoid timeline write amplification.

<!-- gotchas:hand-tailored -->

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a Facebook-style news feed problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Post store, social graph, privacy settings, block lists, and moderation state. |
| Derived systems | Precomputed timeline cache, ranking feature store, notification fanout, and engagement analytics. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Feed reads dominate, but privacy and ranking make the read path expensive. Popular publishers and viral posts create fanout skew. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache candidate timelines, not final unchecked feeds. Reapply privacy and deletion filters close to read time. State what stale data means to the user. |
| Security boundary | Privacy is a correctness requirement: enforce audience, block, group, and moderation state on every feed assembly path. |

## Domain Deep Dive

- Separate post storage, social graph, fanout workers, timeline cache, ranking, and privacy enforcement.
- Use hybrid fanout so normal users get precomputed timelines while celebrity accounts are pulled at read time.
- Privacy changes must invalidate or filter derived timelines before content is shown.

## Concrete Failure Scenarios

- A privacy change must take effect even if timeline invalidation is delayed. Ranking failure should fall back to chronological or cached candidates.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track feed p99, candidate count, privacy-filter drops, fanout lag, ranking timeouts, and stale-feed rate.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Precomputed feeds reduce latency but risk stale or privacy-invalid content. On-demand assembly is fresher but can be too slow at high fanout.

## Staff-Level Interview Drills

- How do you handle a user with millions of followers?
- Where is privacy enforced for cached timelines?
- What happens if the ranking service times out?

## Interview Explanation Script

"I will frame this as a Facebook News Feed design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](09-twitter-x-feed.md) | [🏠 Home](../README.md) | [➡ Next](11-instagram.md)
