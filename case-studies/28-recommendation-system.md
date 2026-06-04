# Recommendation System

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can generate personalized item suggestions. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: generate personalized item suggestions.
- Provide APIs for clients and internal services.
- Persist durable state for recommendations, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for recommendations.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of a recommendation system:

- **DAU**: 100M; 50 reco requests per user per day.
- **Average QPS**: 100M x 50 / 86,400 = ~58K QPS; peak (5x) ~290K QPS.
- **Latency SLO**: < 100 ms p95 end-to-end including candidate generation and ranking.
- **Candidate set**: ~1,000 candidates per request, scored by an ML model at ~0.1 ms/candidate batch = ~100 ms.
- **Feature store**: 10K features x 100M users = 1T feature lookups/day if naively fetched; need batching and caching.
- **Model refresh**: retrained nightly; A/B-tested incremental rollout.
- **Dominant pressure**: feature lookup throughput and ranking-model inference latency.
- **Design implication**: feature store with hot-tier in-memory cache, candidate generators with staged retrieval (popular -> graph -> embeddings), batched scoring, model server with versioned A/B routing, fallback to popularity-based recommendations on SLO breach.

## API Design

```text
GET /v1/recommendations
POST /v1/events
POST /v1/models/{id}/deploy
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `user_events(user_id, item_id, event_type)`
- `features(entity_id, feature_name, value)`
- `recommendation_lists(user_id, items, model_id)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
flowchart LR
    Client[Client] --> API[API layer]
    API --> Service[Core service for Recommendation System]
    Service --> Cache[(Cache)]
    Service --> Store[(Primary data store)]
    Service --> Events[(Event pipeline)]
    Events --> Analytics[Analytics and monitoring]
```

## Detailed Component Design

Split the Recommendation System design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Event lake, feature store, model registry, and online serving store. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache recommendation lists briefly; refresh after important user actions. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Separate offline training, candidate generation, ranking, and serving. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Freshness, feedback loops, and evaluation quality. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Domain-Specific Gotchas

- **Feature-store hot cache size**: 100M users x 10K features per user x 8 bytes = 8 TB of feature state. Hot cache cannot hold all of it. Tier: 20M most active users in hot cache (~1.6 TB), rest fetched on-demand from warm tier with batch reads.
- **Model versioning canary**: production model `vN` serves 90% of traffic; canary `vN+1` serves 5%; shadow `vN+1` runs on remaining 5% with results discarded but compared offline. Promotion requires both online metrics (CTR, dwell) and offline metrics (NDCG) to clear thresholds.
- **Cold-start fallback**: brand-new user has zero features. Return popularity-based recommendations bucketed by inferred locale and category from sign-up signals. After 3-5 interactions, switch to personalized model. Document the switchover criterion.
- **Feature freshness vs cost**: streaming features (Flink) are fresh within seconds but expensive; batch features (daily Spark) are 24 hours stale but cheap. Mix per feature: clicks streaming, demographic batch.
- **Counterfactual evaluation**: A/B testing recommendations is biased because the system shapes the feedback loop. Run interleaving experiments and off-policy evaluation to break the loop.

<!-- gotchas:hand-tailored -->

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a recommendation system problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | User/item catalog, interaction logs, eligibility policy, and model/version metadata. |
| Derived systems | Candidate sets, embeddings, ranking features, experiment assignments, and cached recommendation pages. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Feature generation, model serving, and candidate retrieval dominate. Offline training is separate from online p99. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache candidate sets and popular recommendations, but reapply eligibility, inventory, and policy filters at serve time. State what stale data means to the user. |
| Security boundary | Respect privacy, consent, policy constraints, and experiment isolation. Avoid leaking sensitive inferences. |

## Concrete Failure Scenarios

- Model service failure should fall back to popular, recent, or rule-based recommendations with safe filtering.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track click-through, conversion, model latency, feature freshness, fallback rate, and segment-level quality.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Complex models can improve relevance but raise latency, cost, explainability, and operational risk.

## Staff-Level Interview Drills

- What is computed offline versus online?
- How do you prevent stale recommendations after inventory changes?
- What fallback is acceptable when ranking is down?

## Interview Explanation Script

"I will frame this as a Recommendation System design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](27-ad-click-system.md) | [🏠 Home](../README.md) | [➡ Next](29-rag-knowledge-assistant.md)
