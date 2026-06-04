# RAG Knowledge Assistant

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can answer questions using retrieved private knowledge. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: answer questions using retrieved private knowledge.
- Provide APIs for clients and internal services.
- Persist durable state for RAG assistant, ownership, status, and auditability.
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
- Estimate average and peak reads, writes, storage growth, and bandwidth for RAG assistant.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of a RAG knowledge assistant:

- **Active users**: 10M tenants' end users; 20 queries/user/day average.
- **Average QPS**: 10M x 20 / 86,400 = ~2.3K queries/s; peak (5x) ~12K queries/s.
- **Per-query work**: 1 embedding (50 ms) + vector retrieval (50 ms) + reranker (50 ms) + LLM generation (1-3 s) = ~3 s p95 end-to-end.
- **Vector index**: 100M chunks x 1 KB embedding (768-dim float32 quantized) = ~100 GB hot; multi-tenant filtered by tenant_id.
- **Document corpus**: 10 PB raw enterprise docs; chunked and embedded incrementally on change events.
- **LLM token cost**: ~2K input + 500 output tokens/query x 12K QPS = ~30M tokens/s peak; dominant cost driver.
- **Dominant pressure**: LLM generation latency and token cost; ACL filtering correctness on retrieval.
- **Design implication**: tenant-isolated vector indexes with metadata-filtered search, retrieval cache for repeated queries with ACL keys, streaming token output to reduce perceived latency, hallucination guard via citation grounding, async ingestion pipeline with versioned embeddings.

## API Design

```text
POST /v1/documents
POST /v1/query
GET /v1/answers/{id}
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `documents(doc_id, tenant_id, acl, source_uri)`
- `chunks(chunk_id, doc_id, embedding_id)`
- `answers(answer_id, citations, eval_status)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
%% production-audit-diagram
flowchart LR
    Source[Private sources] --> Ingest[Ingestion API]
    Ingest --> Metadata[(Document metadata and ACLs)]
    Ingest --> Chunk[Chunk and normalize]
    Chunk --> Embed[Embedding workers]
    Embed --> Vector[(Vector index)]
    User[User question] --> Query[Query service]
    Query --> Retriever[Hybrid retrieval]
    Retriever --> Vector
    Retriever --> ACL[Post-retrieval ACL filter]
    ACL --> Rerank[Reranker]
    Rerank --> LLM[LLM answer generator]
    LLM --> Eval[Grounding and citation checks]
    Eval --> User
```

## Detailed Component Design

Split the RAG Knowledge Assistant design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Document metadata store, object storage, vector database, and answer/evaluation logs. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache embeddings and frequent retrievals when ACLs allow it. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Partition by tenant and index namespace; async ingestion and reindexing. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Permission filtering, hallucination risk, and stale embeddings. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Domain-Specific Gotchas

- **ACL filter between retrieval and rerank**: critical security boundary. Vector retrieval returns top-K candidates ignoring ACL. Filter by tenant ID and document ACL BEFORE rerank, not after generation. Skipping this leaks documents the user has no access to. Log denials for audit.
- **Citation grounding validation**: the LLM is told to cite sources. After generation, programmatically verify each citation refers to a chunk actually in the retrieval set. If a citation is invented, regenerate or return "unable to answer." Hallucinated citations are the most damaging failure mode.
- **Embedding-version invalidation**: when the embedding model upgrades, old embeddings are incompatible. Re-embed all chunks in background; serve from old index until new index reaches parity coverage; switch atomically. Mixing versions silently degrades recall.
- **Chunk size tradeoff**: small chunks (256 tokens) give precise retrieval but fragment context; large chunks (1024 tokens) give richer context but lower retrieval precision and waste LLM context tokens. Default 512 with 64-token overlap; tune per corpus.
- **Multi-tenant index isolation**: shared vector index with tenant-id filter is cheap but a bug leaks data. Per-tenant index is safer but expensive. Hybrid: per-tenant for high-sensitivity, shared with strict filter for low-sensitivity. Decide per tenant tier.
- **Token cost ceiling per query**: cap input tokens (retrieved context) and output tokens (generated answer). A 100K-token retrieved context blows budget for a single query. Truncate or summarize retrieved chunks before generation.

<!-- gotchas:hand-tailored -->

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a RAG knowledge assistant problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Document metadata, ACLs, source version, chunk records, embedding version, and answer audit logs. |
| Derived systems | Vector index entries, keyword index, retrieval cache, prompt context, evaluations, and citation summaries. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Ingestion chunking and embedding are asynchronous. Query latency is dominated by retrieval, reranking, and model generation. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache embeddings and retrieval results only when tenant, ACL, source version, and query normalization match. State what stale data means to the user. |
| Security boundary | Tenant isolation, document permissions, prompt-injection defense, citation grounding, data retention, and model-provider boundaries are central. |

## Domain Deep Dive

- Separate ingestion, chunking, embedding, indexing, retrieval, reranking, answer generation, citation checks, and evaluation.
- Enforce tenant and document ACLs after retrieval and before generation; vector similarity is not authorization.
- Track source version, embedding version, prompt version, and citation coverage so stale or ungrounded answers can be debugged.

## Concrete Failure Scenarios

- A stale vector index can answer from deleted or unauthorized content. Enforce ACLs after retrieval and before generation.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track retrieval recall, citation coverage, hallucination reports, ACL-filter drops, embedding lag, and model timeout rate.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

More context can improve answer quality but increases latency, cost, and prompt-injection surface area.

## Staff-Level Interview Drills

- Where are permissions enforced in the retrieval path?
- How do you know an answer is grounded?
- What happens when a document is deleted but embeddings remain?

## Interview Explanation Script

"I will frame this as a RAG Knowledge Assistant design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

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

[⬅ Previous](28-recommendation-system.md) | [🏠 Home](../README.md) | [➡ Next](30-llm-agent-platform.md)
