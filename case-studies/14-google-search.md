# Google Search

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can crawl, index, rank, and serve search results. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: crawl, index, rank, and serve search results.
- Provide APIs for clients and internal services.
- Persist durable state for web search, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for web search.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of a web-search system:

- **Active users**: 1B DAU; 5 queries/user/day average.
- **Average QPS**: 1B x 5 / 86,400 = 58K QPS; peak (5x) = 290K QPS.
- **Latency SLO**: < 200 ms p95 end-to-end for serving (parsing, retrieval, ranking, snippets).
- **Index size**: hundreds of billions of pages; inverted index in the hundreds of PB; sharded across thousands of nodes.
- **Per-query fanout**: ~100 shards probed, top-K from each merged; tail latency dominates because the slowest shard sets the response time.
- **Crawl budget**: tens of billions of fetches/day; politeness windows per host; freshness target minutes for news, hours/days for static pages.
- **Dominant pressure**: tail latency and index freshness.
- **Design implication**: aggressive query caching for head queries, hedged requests across replicas to bound tail latency, document-sharded index with replicated fan-out, layered ranking (cheap retrieval + expensive rerank).

## API Design

```text
GET /v1/search?q={query}
POST /v1/documents:ingest
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `documents(doc_id, url, crawl_time)`
- `inverted_index(term, doc_id, positions)`
- `ranking_features(doc_id, features)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
%% production-audit-diagram
flowchart LR
    Web[Web pages] --> Frontier[Crawl frontier]
    Frontier --> Fetchers[Crawlers]
    Fetchers --> Canonical[(Canonical document store)]
    Canonical --> Indexers[Index builders]
    Indexers --> Index[(Versioned inverted index)]
    User[User query] --> Query[Query service]
    Query --> Index
    Query --> Ranker[Ranker and snippet service]
    Ranker --> Results[Results page]
    Spam[Spam and policy systems] --> Indexers
    Spam --> Ranker
```

## Detailed Component Design

Split the Google Search design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Distributed inverted index and ranking feature stores; crawl metadata in durable storage. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache hot queries and result pages with freshness controls. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Shard index by term or document; parallel query fanout and ranking merge. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Index freshness, spam, and tail latency across shards. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Domain-Specific Gotchas

- **Hedged shard requests**: query fans out to ~100 shards. Tail latency dominates because the slowest shard sets the response time. Send a hedge to a replica after p95 deadline (~50ms); cancel the slower one once any responds. Trades 5% extra load for a much tighter tail.
- **Crawl budget allocation**: tens of billions of pages, finite politeness windows per host. Budget allocated by importance signal (PageRank, freshness need, traffic) and refresh cadence (news minutes, popular daily, long-tail weekly).
- **Spam filter placement**: spam scoring runs offline as a per-document feature, not at query time. Query-time scoring is fast features only (BM25, freshness, click feedback). Live spam pattern detection feeds back asynchronously.
- **Index versioning**: new ranking model rollouts use shadow traffic and canary slices; old and new indexes serve simultaneously for hours during rollout. A bad model rollback must be one-step and serve from the previous index immediately.
- **Personalization at the edge**: per-user signals applied as a thin reranker on top of globally ranked results, not deep in the retrieval path. Keeps the global index cacheable.

<!-- gotchas:hand-tailored -->

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a Google-style search problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Crawl metadata, canonical documents, index versions, ranking model metadata, and spam policy state. |
| Derived systems | Inverted indexes, cached result pages, query suggestions, snippets, and ranking features. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Query fanout across shards and crawl/index freshness dominate. Long-tail queries stress ranking and spelling systems. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache hot queries, snippets, and query plans. Invalidate by index version rather than trying to surgically purge every result. State what stale data means to the user. |
| Security boundary | Respect robots directives, remove illegal content, defend against SEO spam, and protect user query privacy. |

## Domain Deep Dive

- Separate crawling, canonicalization, indexing, ranking, serving, ads, and freshness pipelines.
- Treat the web index as derived from crawl data, with replay and partial rebuild paths.
- Serve queries from highly optimized indexes while freshness, spam, and ranking changes flow asynchronously.

## Concrete Failure Scenarios

- A slow shard should not hold the entire query hostage. Return partial results only if the product accepts freshness or completeness tradeoffs.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track query p99, shard timeout rate, index freshness, crawl error rate, spam classifier drift, and cache hit rate by query class.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

Term-sharded indexes simplify postings lookup but require fanout. Document-sharded indexes simplify updates but complicate query evaluation.

## Staff-Level Interview Drills

- How do you handle one slow index shard?
- How fresh must the index be for news queries?
- Where do spam and quality signals enter the ranking path?

## Interview Explanation Script

"I will frame this as a Google Search design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](13-netflix.md) | [🏠 Home](../README.md) | [➡ Next](15-linkedin-feed.md)
