# File Storage System

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can upload, store, share, and download user files. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: upload, store, share, and download user files.
- Provide APIs for clients and internal services.
- Persist durable state for files, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for files.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of a file storage service:

- **DAU and concurrency**: 50M DAU; 1% concurrent at peak = 500K concurrent.
- **Core action rate**: 5 file ops (upload, list, fetch, share, delete) per user per day.
- **Average QPS**: 50M x 5 / 86,400 = 2.9K op/s; peak (5x) = 14.5K op/s.
- **Storage growth**: 10M uploads/day x 5 MB average = 50 TB/day raw; with 3x replication = 150 TB/day = ~55 PB/year.
- **Bandwidth at peak**: 14.5K op/s x 5 MB avg = 580 Gbps origin; CDN-cacheable shared content offloads ~70% so origin = ~175 Gbps for cold reads + uploads.
- **Dominant pressure**: storage capacity and ingest bandwidth.
- **Design implication**: object storage with erasure coding (saves ~50% over 3x replication), chunked multipart upload for resumability, metadata in a separate transactional store, and lifecycle policies to tier cold data.

## API Design

```text
POST /v1/files:initiate
PUT /v1/files/{upload_id}/parts/{part}
GET /v1/files/{file_id}
POST /v1/shares
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `files(file_id, owner_id, name, size, checksum)`
- `file_versions(file_id, version_id, object_uri)`
- `shares(file_id, principal_id, permission)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
flowchart LR
    Client[Client] --> API[Upload/download API]
    API --> Metadata[(Metadata store - source of truth)]
    API --> DedupIdx[(Chunk dedup index)]
    API --> ObjStore[(Object storage - chunks)]
    Client --> CDN[CDN edge - signed URLs]
    CDN --> ObjStore
    API --> EventBus[[Lifecycle event stream]]
    EventBus --> Lifecycle[Lifecycle worker]
    Lifecycle --> ColdTier[(Cold storage tier)]
    ObjStore --> ColdTier
    EventBus --> Audit[(Audit log)]
```

## Detailed Component Design

Split the File Storage System design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Metadata database plus object storage for bytes; multipart upload state in a durable table. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache metadata and signed download URLs carefully; bytes are served through CDN when public or shareable. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Scale uploads with pre-signed object storage URLs and background virus scanning. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Large uploads, resumability, and permission checks. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a file storage problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Metadata store for users, folders, versions, permissions, and content-addressed block references. |
| Derived systems | Sync cursors, thumbnail previews, search index, deduplicated block index, and activity feed. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Upload bandwidth, block storage growth, sync fanout, and metadata writes dominate. Small file metadata can be more expensive than raw bytes. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache metadata lists and previews. Do not cache permission decisions without short TTLs and invalidation on ACL changes. State what stale data means to the user. |
| Security boundary | Encrypt blocks, validate sharing permissions, scan malware, and audit external shares. |

## Concrete Failure Scenarios

- Partial uploads need resumable sessions. Conflicting edits need deterministic versioning rather than last-writer hidden data loss.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track upload completion rate, sync lag, metadata p99, block dedupe ratio, and conflict rate.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Content-addressed blocks reduce storage and support resumable sync, but they require metadata correctness and careful access control.

## Staff-Level Interview Drills

- How do clients recover after losing connectivity mid-upload?
- How are shared-folder permission changes propagated?
- What is the conflict resolution policy for simultaneous edits?

## Interview Explanation Script

"I will frame this as a File Storage System design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](03-pastebin.md) | [🏠 Home](../README.md) | [➡ Next](05-image-hosting-system.md)
