# YouTube

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can upload, transcode, search, and stream videos. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: upload, transcode, search, and stream videos.
- Provide APIs for clients and internal services.
- Persist durable state for video platform, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for video platform.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of YouTube:

- **DAU**: 1B DAU; 5% concurrent at peak = 50M concurrent streams.
- **Core action rate**: 1 upload per 1,000 users + 5 watches per user per day.
- **Average QPS**: uploads 1B / 1000 / 86,400 = 12/s; watch starts = 1B x 5 / 86,400 = 58K/s.
- **Peak QPS** (5x): uploads ~60/s, watch starts ~290K/s.
- **Storage growth**: 1M uploads/day x 5 GB raw = 5 PB/day raw + 5 transcoded variants x 1 GB each = 10 PB/day stored; long retention pushes catalog into the hundreds of PB.
- **Bandwidth at peak**: 50M concurrent x 3 Mbps avg = 150 Tbps egress; CDN handles > 99% so origin egress = ~1 Tbps.
- **Dominant pressure**: egress at the edge and transcode queue depth at ingest.
- **Design implication**: CDN-first with regional pre-positioning, separate upload and transcode pipelines with backpressure, manifest versioning for safe encode rollouts, watch-event stream sized for ranking rather than billing accuracy.

## API Design

```text
POST /v1/videos:initiate
GET /v1/videos/{id}
GET /v1/videos/{id}/playback
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `videos(video_id, channel_id, status, metadata)`
- `transcodes(video_id, bitrate, codec, object_uri)`
- `watch_events(video_id, user_id, position)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
%% production-audit-diagram
flowchart LR
    Creator[Creator] --> UploadAPI[Upload API]
    UploadAPI --> Metadata[(Video metadata)]
    UploadAPI --> Raw[(Raw object storage)]
    Raw --> TranscodeQ[[Transcode queue]]
    TranscodeQ --> Workers[Transcode workers]
    Workers --> Encoded[(Segment storage)]
    Encoded --> CDN[CDN edges]
    Viewer[Viewer] --> Playback[Playback service]
    Playback --> Metadata
    Playback --> CDN
    Viewer --> Events[Watch event stream]
    Events --> Analytics[(Analytics and ranking features)]
    Metadata --> SearchIndex[Search indexing]
```

## Detailed Component Design

Split the YouTube design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Metadata in database, video segments in object storage, search index for discovery. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

CDN-cache video segments and thumbnails; metadata cache for hot videos. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Separate upload, transcoding, playback, recommendation, and analytics pipelines. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Transcoding delay, CDN misses, and watch-event volume. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Domain-Specific Gotchas

- **Transcode queue backpressure**: transcoders fall behind during viral upload spikes. Accept upload immediately and persist raw bytes to object storage; queue transcode work with priority lanes (paid creators first). If queue lag exceeds N hours, return 202 with a longer ETA rather than failing the upload.
- **Manifest atomic activation**: a video is playable only when all required renditions plus thumbnails plus captions are ready. Manifest update is atomic so clients never see a half-baked video; partial readiness is hidden behind a `processing` status.
- **Billing vs ranking event accuracy**: watched-time used for creator payouts must be exact (sample == 100%, idempotent ingest, audited). Ranking-only signals (impressions, hovers) can be sampled at 10% and lossy.
- **Regional content blocking**: a video may be blocked in a country due to copyright or law. Manifest serve must check region at request time; do not cache the manifest globally with personalized region rules.
- **Live vs VOD divergence**: live streams have a separate code path with low-latency segments (LL-HLS), shorter segment duration, and origin-shielded packaging. Treat live as its own subsystem.

<!-- gotchas:hand-tailored -->

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a YouTube-style video platform problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Video metadata, ownership, upload state, moderation state, and encoded asset manifest. |
| Derived systems | Transcoded renditions, thumbnails, search index, recommendation features, and watch analytics. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Video delivery bandwidth and transcode queue capacity dominate. Watch-event volume can dwarf write volume. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Use CDN for segments and thumbnails, metadata caches for hot videos, and versioned manifests for safe rollout of new encodes. State what stale data means to the user. |
| Security boundary | Content ownership, copyright takedown, abuse moderation, signed playback URLs, and upload scanning matter. |

## Domain Deep Dive

- Separate upload control plane from video byte delivery; app servers should not proxy playback bytes.
- Use versioned manifests so new encodes, thumbnails, captions, and moderation decisions roll out safely.
- Treat recommendations as optional for playback availability, but watch watch-event backlog because it feeds ranking quality.

## Concrete Failure Scenarios

- Transcoding can lag or fail without losing the raw upload. Playback should degrade by bitrate, region, or recommendations before failing the core video.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track upload-to-playable time, transcode queue age, CDN miss rate, rebuffering, startup latency, and watch-event backlog.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Pre-positioning popular videos improves playback but costs storage and bandwidth. On-demand fill is cheaper but creates regional cold-start pain.

## Staff-Level Interview Drills

- How do you keep playback working if recommendations are down?
- What is the source of truth for a video after transcoding?
- How do you handle a viral video with cold regional caches?

## Interview Explanation Script

"I will frame this as a YouTube design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](11-instagram.md) | [🏠 Home](../README.md) | [➡ Next](13-netflix.md)
