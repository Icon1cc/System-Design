# WhatsApp Messenger

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can deliver encrypted mobile messages with presence and offline support. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: deliver encrypted mobile messages with presence and offline support.
- Provide APIs for clients and internal services.
- Persist durable state for mobile messages, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for mobile messages.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of WhatsApp:

- **User base**: 2B users; 30% online concurrently at peak = 600M concurrent connections.
- **Core action rate**: 100 messages per user per day average.
- **Average QPS**: 2B x 100 / 86,400 = 2.3M msg/s; peak (5x) = 11.5M msg/s.
- **Storage growth**: 200B messages/day x 100 bytes encrypted envelope = ~20 TB/day; with 3x replication = 60 TB/day; offline queues add transient storage.
- **Connection budget**: 600M concurrent x 4 KB socket state = 2.4 TB across gateways; at 1M connections per beefy node, that is 600 nodes minimum.
- **Multi-device fanout**: average 1.5 devices per user; sender x 1.5 = 50% additional encryption work for each message.
- **Dominant pressure**: persistent-connection scale, offline queue retention, and end-to-end key state per device.
- **Design implication**: stateless gateways with sticky routing, per-user device key catalog, ratchet state stored client-side, server holds only encrypted envelopes, time-limited offline queues to bound storage.

## API Design

```text
POST /v1/messages
GET /v1/sync
PUT /v1/presence
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `devices(user_id, device_id, public_key)`
- `messages(message_id, recipient_id, ciphertext, status)`
- `delivery_receipts(message_id, device_id, status)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
%% production-audit-diagram
flowchart LR
    Sender[Sender device] --> Gateway[Realtime gateway]
    Gateway --> Auth[Auth and device registry]
    Gateway --> Store[(Encrypted envelope store)]
    Store --> Fanout[Per-device fanout queues]
    Fanout --> Recipient[Recipient devices]
    Sender --> Media[Encrypted media upload]
    Media --> ObjectStore[(Object storage)]
    Recipient --> Sync[Reconnect sync]
    Sync --> Store
```

## Detailed Component Design

Split the WhatsApp Messenger design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Encrypted message envelopes in a partitioned store; device keys and receipts in separate tables. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache routing and presence; never cache decrypted message content. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Persistent realtime gateways plus offline queues by recipient/device. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is End-to-end encryption metadata, multi-device sync, and offline fanout. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a WhatsApp-style messenger problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Encrypted message envelopes, device membership, delivery state, and key metadata. The server should not be able to read message plaintext. |
| Derived systems | Push fanout queues, ephemeral presence, media thumbnails, spam signals, and unread counters. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Mobile reconnect bursts, multi-device fanout, and media upload bandwidth dominate. Offline queues grow when users are unreachable. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache device routing and public key bundles briefly. Never cache decrypted content because the service should not have it. State what stale data means to the user. |
| Security boundary | End-to-end encryption, abuse throttling, device verification, media scanning where policy allows, and metadata minimization are central design points. |

## Domain Deep Dive

- Separate realtime gateways, durable message store, offline queues, media storage, and device synchronization.
- Treat end-to-end encryption, key rotation, device identity, and group membership as first-class design constraints.
- Optimize reconnect sync and multi-device fanout without assuming online delivery equals durable delivery.

## Concrete Failure Scenarios

- A recipient offline for days needs bounded retention and replay from the message log. Device-key rotation must not silently drop messages.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track send-to-delivered latency, offline queue age, device fanout errors, key-fetch failures, and spam enforcement actions.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

End-to-end encryption protects privacy but limits server-side search, moderation, and recovery. Multi-device support improves usability but complicates key management.

## Staff-Level Interview Drills

- How are new devices added without exposing old messages improperly?
- How do you handle message delivery when the recipient is offline for weeks?
- Which metadata must the service retain for abuse prevention?

## Interview Explanation Script

"I will frame this as a WhatsApp Messenger design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](07-chat-system.md) | [🏠 Home](../README.md) | [➡ Next](09-twitter-x-feed.md)
