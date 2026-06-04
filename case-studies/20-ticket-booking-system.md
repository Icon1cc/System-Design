# Ticket Booking System

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can reserve seats for high-demand events without overselling. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: reserve seats for high-demand events without overselling.
- Provide APIs for clients and internal services.
- Persist durable state for ticket booking, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for ticket booking.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of an event ticket booking system:

- **Event scale**: a popular show sells 100K tickets in ~60 seconds = ~1,700 tickets/s sustained, with bursts of 10K in the first second.
- **Demand**: 1M concurrent users hitting the queue at sale open = ~1M req/s peak landing on the queue gate.
- **Inventory state**: 100K seats x 200 bytes per state cell = 20 MB hot per event; cluster of replicas for HA.
- **Latency budget**: seat reservation < 500 ms p95 to keep UX usable; payment confirmation < 5 s.
- **Hold semantics**: reservation TTL ~ 5-10 minutes; expired holds release back to inventory automatically.
- **Dominant pressure**: thundering herd at sale open and avoiding double-sells on the same seat.
- **Design implication**: virtual waiting room to admit users at a controlled rate, in-memory seat-state with optimistic concurrency on reservation, explicit hold + payment two-step with TTL release, durable queue for downstream confirmation and ticket issuance.

## API Design

```text
GET /v1/events/{id}/seats
POST /v1/holds
POST /v1/holds/{id}/purchase
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `events(event_id, venue_id)`
- `seats(event_id, seat_id, status)`
- `holds(hold_id, seat_id, expires_at)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
flowchart LR
    Client[Client] --> API[API layer]
    API --> Service[Core service for Ticket Booking System]
    Service --> Cache[(Cache)]
    Service --> Store[(Primary data store)]
    Service --> Events[(Event pipeline)]
    Events --> Analytics[Analytics and monitoring]
```

## Detailed Component Design

Split the Ticket Booking System design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Transactional store for seat holds and purchases with expiry handling. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache seat maps but confirm holds against source of truth. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Shard by event and use queues or waiting rooms for extreme demand. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Hot events, hold expiry, and fairness. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Domain-Specific Gotchas

- **Hold lock semantics**: a seat hold is a hard lock with TTL (5-10 min) on a specific seat record. Only one active hold per seat at a time. Hold creation uses CAS on seat state; second hold on the same seat returns 409 immediately. Hold expiry releases the seat back to inventory atomically.
- **Queue admission rate**: virtual waiting room admits users in batches at a controlled rate (e.g., 100/100ms) to prevent thundering herd at sale open. Queue position is stable per user and surfaced in UI; jumping the queue is forbidden.
- **Bot mitigation**: combine rate limit per IP and per device fingerprint, CAPTCHA on bulk hold attempts, behavioral analysis (typing speed, click cadence), and post-purchase verification (3DS for cards). Bots evolve, so log every attempt for offline pattern analysis.
- **Payment-after-hold race**: hold expires while user enters card details. Resolution: extend hold on payment-form view, but cap total hold time to 15 min absolute. If hold expired before payment commit, refund payment immediately and inform user.
- **Group booking atomicity**: 4 seats together require atomic reservation across 4 records. Use multi-key transaction or saga with compensating release. Partial booking is a worse UX than retry.

<!-- gotchas:hand-tailored -->

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a ticket booking problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Event inventory, seat map, holds, orders, payment state, and admission entitlement. |
| Derived systems | Search cache, availability summaries, virtual queue position, fraud signals, and notifications. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Sale launches create burst traffic, seat contention, and bot pressure far beyond steady state. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache event metadata and seat-map snapshots, but validate individual seat holds against the source of truth. State what stale data means to the user. |
| Security boundary | Bot mitigation, account limits, fraud scoring, payment security, and ticket transfer controls are central. |

## Concrete Failure Scenarios

- Seat double-sell is the critical failure. Holds need expiry, payment timeout handling, and deterministic release.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track queue wait, hold success rate, payment timeout, double-book prevention errors, and bot rejection rate.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

A virtual queue sacrifices immediacy to protect fairness and system stability. Real-time seat selection improves UX but raises contention.

## Staff-Level Interview Drills

- How do you keep a Taylor-scale launch stable?
- How long should seat holds last?
- What changes for assigned seats versus general admission?

## Interview Explanation Script

"I will frame this as a Ticket Booking System design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](19-ecommerce-amazon-style.md) | [🏠 Home](../README.md) | [➡ Next](21-online-code-judge.md)
