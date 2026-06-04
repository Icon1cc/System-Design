# Netflix

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can serve personalized video playback at global scale. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: serve personalized video playback at global scale.
- Provide APIs for clients and internal services.
- Persist durable state for streaming service, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for streaming service.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of Netflix:

- **Subscribers**: 250M subs; 20% concurrent at evening peak = 50M concurrent streams.
- **Watch time**: 2 hours/sub/day average; 500M sub-hours/day total.
- **Average bitrate**: 5 Mbps mixed across HD/4K/SD.
- **Bandwidth at peak**: 50M streams x 5 Mbps = 250 Tbps egress; ~95% served from in-ISP Open Connect appliances, so origin egress = ~12 Tbps.
- **Catalog storage**: 50K titles x 50 bitrate-codec combos x avg 5 GB = 12.5 PB master catalog; replicated to thousands of edge appliances.
- **Recommendations**: 250M subs x ~5 reco refreshes/day = 14K reco QPS; ML inference < 50 ms p95.
- **Dominant pressure**: egress at the edge and licensing-driven catalog freshness.
- **Design implication**: aggressive edge pre-positioning by predicted regional demand, control plane for licensing windows, manifest invalidation on takedown, ABR ladder optimized per device class.

## API Design

```text
GET /v1/catalog
GET /v1/playback/{title_id}
POST /v1/events/watch
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `titles(title_id, metadata, availability)`
- `profiles(user_id, profile_id)`
- `playback_sessions(session_id, title_id, device_id)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
%% production-audit-diagram
flowchart LR
    Device[Client device] --> Control[Playback control plane]
    Control --> Entitlement[Entitlement and licensing]
    Control --> Manifest[Manifest service]
    Manifest --> CDN[Nearest CDN edge]
    CDN --> Device
    Origin[(Encoded title origin)] --> CDN
    Device --> Events[Viewing events]
    Events --> Reco[Recommendation pipeline]
    Reco --> Rows[Personalized rows]
    Rows --> Control
```

## Detailed Component Design

Split the Netflix design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Catalog metadata database plus object/CDN storage for encoded assets. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Aggressive CDN caching for segments; personalized metadata cached carefully. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Pre-position popular content and separate control plane from video delivery. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Regional licensing, device adaptation, and CDN capacity. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Domain-Specific Gotchas

- **Licensing window enforcement**: titles enter and leave catalogs by region per contract. Enforcement is at manifest serve time, not at metadata cache time, because catalog caches lag and a still-cached entry must not serve a removed title.
- **ABR ladder source**: server selects the bitrate ladder per device class (smart TV, mobile, browser) and per network tier; client may downshift on bandwidth pressure but cannot upshift past the server-allowed cap. Avoids burning expensive 4K on phones with poor decoders.
- **Cold cache hedge**: when a region's CDN cache misses on a popular title (e.g., new release evening peak), origin shield issues hedged fills to multiple parent caches; first to respond serves; others cancel. Bounds origin egress.
- **Concurrent stream limits**: account-level concurrency cap (e.g., 4 streams) is enforced at session start with a distributed counter; existing oldest stream is preempted on overage with a clear UX message.
- **Manifest invalidation on takedown**: legal takedowns must propagate within minutes. Versioned manifest URLs plus targeted CDN purge by tag, not full purge, keep the rest of the catalog hot.

<!-- gotchas:hand-tailored -->

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a Netflix-style streaming service problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Catalog metadata, licensing windows, entitlement state, playback sessions, and encoded title manifests. |
| Derived systems | Personalized rows, recommendation candidates, CDN placement plans, viewing analytics, and device profiles. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Peak evening streaming bandwidth dominates. Control-plane requests are small compared with segment delivery. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | CDN-cache encoded segments aggressively. Cache personalization carefully because entitlement, maturity rating, and regional licensing can change. State what stale data means to the user. |
| Security boundary | Enforce regional licensing, account entitlement, DRM, device limits, and signed playback manifests. |

## Domain Deep Dive

- Separate catalog discovery, entitlement checks, playback sessions, encoding pipeline, and CDN delivery.
- Keep personalized rows and recommendations derived from durable viewing and catalog state.
- Optimize for startup latency, rebuffering rate, regional cache fill, and device-specific bitrate ladders.

## Concrete Failure Scenarios

- If personalization is degraded, serve safe fallback rows. If an edge cache misses, origin fill should be protected from thundering herds.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track startup time, rebuffer ratio, CDN fill errors, entitlement denials, device-specific failures, and recommendation timeout rate.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Deep personalization improves engagement but creates tail latency and correctness risks. Separating control plane from video data plane keeps playback resilient.

## Staff-Level Interview Drills

- How do licensing changes propagate to cached manifests?
- What fails open and what fails closed during an outage?
- How do you protect origin storage during a regional cache miss storm?

## Interview Explanation Script

"I will frame this as a Netflix design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](12-youtube.md) | [🏠 Home](../README.md) | [➡ Next](14-google-search.md)
