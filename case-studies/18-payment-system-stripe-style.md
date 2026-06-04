# Payment System Stripe Style

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can authorize, capture, refund, and reconcile payments. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: authorize, capture, refund, and reconcile payments.
- Provide APIs for clients and internal services.
- Persist durable state for payments, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for payments.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of a Stripe-style payment platform:

- **End users**: 100M; 5 transactions per user per day average.
- **Average QPS**: 500M txns/day / 86,400 = 5.8K txns/s; peak (5x) ~29K txns/s; Black Friday spikes ~100x baseline for short windows.
- **Latency SLO**: < 500 ms p95 for the authorize call (includes external processor hop).
- **Storage growth**: 500M txns/day x 2 KB ledger record = 1 TB/day; 7-year retention for compliance = 2.5+ PB; 3x replication on the hot tier.
- **Idempotency table**: every API call carries a key; expected ~600M unique keys/day with 24h dedupe window = ~600M rows kept hot.
- **External provider latency**: card networks add 100-300 ms round-trip; reconciliation runs nightly comparing processor reports to ledger.
- **Dominant pressure**: end-to-end latency including external hops and exactly-once effects on charge/capture/refund.
- **Design implication**: idempotency-key index on the write path, durable state machine per payment intent, async webhook handler with retry budget, separate ledger as the immutable record of truth, nightly reconciliation jobs to detect missing or duplicate processor events.

## API Design

```text
POST /v1/payment_intents
POST /v1/payment_intents/{id}/confirm
POST /v1/refunds
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `payment_intents(id, merchant_id, amount, status)`
- `ledger_entries(entry_id, account_id, amount)`
- `idempotency_keys(key, request_hash, response)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
%% production-audit-diagram
flowchart LR
    Merchant[Merchant client] --> API[Payment API]
    API --> Idempotency[(Idempotency store)]
    API --> Intent[(Payment intent state)]
    API --> Ledger[(Append-only ledger)]
    API --> Processor[External processor]
    Processor --> Webhook[Webhook receiver]
    Webhook --> Reconcile[Reconciliation worker]
    Reconcile --> Ledger
    Ledger --> Reports[Merchant reports]
```

## Detailed Component Design

Split the Payment System Stripe Style design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Strongly consistent relational ledger with append-only entries and idempotency store. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache merchant configuration, not ledger balances or payment state that must be current. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Partition by merchant/account and isolate external processor workflows. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Idempotency, reconciliation, and exactly-once user-visible effects. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Domain-Specific Gotchas

- **Idempotency-key TTL window**: client-supplied idempotency keys are valid for 24 hours. After expiry, the key is forgotten and a retry would re-charge. Key + request-hash + cached response stored in a fast KV store with TTL; mismatch on the same key returns 409.
- **Webhook retry budget**: outbound webhooks to merchants follow exponential backoff up to 24 hours, then move to a manual-review queue. Inbound webhooks from processors must be deduped by processor event ID; use the event ID itself as the idempotency key.
- **Processor reconciliation cadence**: nightly reconciliation compares processor settlement reports to internal ledger. Discrepancies above 0.1% page on-call; below trigger a daily review queue. Long-tail latency in reconciliation correlates with refund and dispute throughput.
- **Authorization-capture window**: authorize and capture are separate; authorizations expire after 7 days on most networks. Schedule captures within window; expired auth requires re-auth and adds friction.
- **Refund and dispute partial state**: refunds can be partial; disputes can withdraw. The ledger must support immutable append-only entries for every state transition; never overwrite a charge record.

<!-- gotchas:hand-tailored -->

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a Stripe-style payment system problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Append-only ledger, payment intent state, idempotency records, processor interactions, and reconciliation records. |
| Derived systems | Merchant dashboards, risk features, settlement reports, and webhook delivery state. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Payment writes are moderate compared with reads, but correctness, idempotency, and external processor latency dominate architecture. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache merchant configuration and public keys. Never cache ledger balance as authoritative payment state. State what stale data means to the user. |
| Security boundary | PCI scope reduction, tokenization, least-privilege merchant access, fraud checks, and immutable audit logs are non-negotiable. |

## Domain Deep Dive

- Use payment intents, idempotency records, immutable ledger entries, external processor workflows, and reconciliation jobs.
- Keep authorization, capture, refund, settlement, and dispute states explicit rather than treating payment as one boolean.
- Reduce PCI scope with tokenization, strict audit logs, least privilege, and fail-closed access to sensitive operations.

## Concrete Failure Scenarios

- External processors and webhooks are unreliable. The system needs durable retries, reconciliation, and idempotent state transitions.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track authorization latency, duplicate idempotency keys, ledger imbalance, webhook retry age, processor error rate, and reconciliation gaps.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Synchronous confirmation improves merchant UX but couples latency to processors. Asynchronous confirmation is safer under failures but needs explicit state in APIs.

## Staff-Level Interview Drills

- How do you guarantee a card is not charged twice after client retries?
- How does reconciliation find missing processor events?
- Which operations require strong consistency?

## Interview Explanation Script

"I will frame this as a Payment System Stripe Style design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](17-airbnb-booking.md) | [🏠 Home](../README.md) | [➡ Next](19-ecommerce-amazon-style.md)
