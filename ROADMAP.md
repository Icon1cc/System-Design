# Learning Path

This learning path provides a structured sequence from introductory concepts to interview preparation and practical architecture discussion. Each phase has a goal, concepts, files to read, exercises, and expected outcome.

## Phase Quality Gate

Do not mark a phase complete only because the files were read. For each phase, write a short design note that includes:

- The primary workflow or invariant the topic protects.
- The source of truth and any derived state.
- The first bottleneck at 10x scale.
- One partial failure and one mitigation.
- One security or abuse concern.
- One metric or alert that proves user impact.

If any bullet is vague, revisit the linked files before moving forward.

## 0. How to think about system design

**Goal:** Build mental models for requirements, users, constraints, and tradeoffs.

**Concepts:** systems, users, workflows, source of truth, bottlenecks.

**Files to Read:** [fundamentals/01-what-is-system-design.md](fundamentals/01-what-is-system-design.md), [fundamentals/02-why-system-design-matters.md](fundamentals/02-why-system-design-matters.md).

**Exercises:** Explain a familiar app using clients, servers, data, and failure points.

**Expected Outcome:** You can describe architecture as a set of explicit choices.


## 1. Computer networking basics

**Goal:** Understand how machines find and talk to each other.

**Concepts:** IP, DNS, TCP, UDP, HTTP, TLS.

**Files to Read:** [networking/01-networking-basics.md](networking/01-networking-basics.md), [networking/02-ip-dns-tcp-udp.md](networking/02-ip-dns-tcp-udp.md).

**Exercises:** Draw DNS resolution and one HTTP request.

**Expected Outcome:** You can explain request latency from browser to service.


## 2. Client-server architecture

**Goal:** Understand service boundaries and request-response flows.

**Concepts:** clients, servers, statelessness, stateful sessions.

**Files to Read:** [fundamentals/04-client-server-model.md](fundamentals/04-client-server-model.md), [fundamentals/07-stateful-vs-stateless-systems.md](fundamentals/07-stateful-vs-stateless-systems.md).

**Exercises:** Design a tiny notes app with one client and one server.

**Expected Outcome:** You can identify where state belongs.


## 3. APIs and communication protocols

**Goal:** Design service contracts that evolve safely.

**Concepts:** REST, GraphQL, gRPC, pagination, idempotency.

**Files to Read:** [api-design/01-api-design-basics.md](api-design/01-api-design-basics.md), [api-design/07-idempotency.md](api-design/07-idempotency.md).

**Exercises:** Write APIs for a todo service with pagination.

**Expected Outcome:** You can defend API choices and error behavior.


## 4. Databases

**Goal:** Choose storage by access pattern and correctness needs.

**Concepts:** SQL, NoSQL, indexes, transactions, replication, sharding.

**Files to Read:** [databases/01-database-basics.md](databases/01-database-basics.md), [databases/18-database-selection-guide.md](databases/18-database-selection-guide.md).

**Exercises:** Model users, posts, and comments with indexes.

**Expected Outcome:** You can choose a database without guessing.


## 5. Caching

**Goal:** Reduce latency while managing stale data risk.

**Concepts:** cache-aside, TTL, invalidation, eviction.

**Files to Read:** [caching/01-what-is-caching.md](caching/01-what-is-caching.md), [caching/08-cache-invalidation.md](caching/08-cache-invalidation.md).

**Exercises:** Add caching to a read-heavy product page.

**Expected Outcome:** You can explain cache correctness tradeoffs.


## 6. Scalability

**Goal:** Grow capacity deliberately.

**Concepts:** load balancing, autoscaling, backpressure, capacity planning.

**Files to Read:** [scalability/01-what-is-scalability.md](scalability/01-what-is-scalability.md), [scalability/08-capacity-planning.md](scalability/08-capacity-planning.md).

**Exercises:** Estimate peak requests for a viral launch.

**Expected Outcome:** You can identify the first bottleneck.


## 7. Distributed systems fundamentals

**Goal:** Reason about multiple machines and partial failure.

**Concepts:** consensus, quorums, partitions, clocks, locks.

**Files to Read:** [distributed-systems/01-distributed-systems-basics.md](distributed-systems/01-distributed-systems-basics.md), [distributed-systems/15-distributed-systems-interview-patterns.md](distributed-systems/15-distributed-systems-interview-patterns.md).

**Exercises:** Explain why distributed locks are risky.

**Expected Outcome:** You can discuss consistency and availability honestly.


## 8. Messaging and streaming

**Goal:** Decouple workloads and process events.

**Concepts:** queues, pub-sub, streams, consumer groups, delivery semantics.

**Files to Read:** [messaging-streaming/01-queues-vs-streams.md](messaging-streaming/01-queues-vs-streams.md), [messaging-streaming/07-delivery-semantics.md](messaging-streaming/07-delivery-semantics.md).

**Exercises:** Design async email sending with retries.

**Expected Outcome:** You can handle duplicate and delayed messages.


## 9. Storage systems

**Goal:** Match object, file, block, and log storage to use cases.

**Concepts:** object storage, file storage, content addressing, video, logs.

**Files to Read:** [storage-systems/01-storage-basics.md](storage-systems/01-storage-basics.md), [storage-systems/10-storage-selection-guide.md](storage-systems/10-storage-selection-guide.md).

**Exercises:** Choose storage for profile photos and audit logs.

**Expected Outcome:** You can compare durability, latency, and cost.


## 10. Reliability and fault tolerance

**Goal:** Keep systems useful during failure.

**Concepts:** SLOs, retries, timeouts, redundancy, disaster recovery.

**Files to Read:** [reliability/01-reliability-basics.md](reliability/01-reliability-basics.md), [reliability/04-retries-timeouts-circuit-breakers.md](reliability/04-retries-timeouts-circuit-breakers.md).

**Exercises:** Write a failure plan for a payment API.

**Expected Outcome:** You can design graceful degradation.


## 11. Observability

**Goal:** Make production behavior understandable.

**Concepts:** logs, metrics, traces, alerts, dashboards.

**Files to Read:** [observability/01-observability-basics.md](observability/01-observability-basics.md), [observability/08-debugging-distributed-systems.md](observability/08-debugging-distributed-systems.md).

**Exercises:** Define five alerts for a chat service.

**Expected Outcome:** You can debug across services.


## 12. Security

**Goal:** Protect data, users, and trust.

**Concepts:** authn, authz, encryption, secrets, DDoS, multitenancy.

**Files to Read:** [security/01-security-basics.md](security/01-security-basics.md), [security/10-security-interview-patterns.md](security/10-security-interview-patterns.md).

**Exercises:** Threat model a file upload service.

**Expected Outcome:** You can discuss security as architecture.


## 13. Performance engineering

**Goal:** Meet latency and throughput targets.

**Concepts:** latency budgets, profiling, tail latency, load testing.

**Files to Read:** [performance/01-performance-basics.md](performance/01-performance-basics.md), [performance/08-tail-latency.md](performance/08-tail-latency.md).

**Exercises:** Budget latency for a search request.

**Expected Outcome:** You can reason about p95 and p99 latency.


## 14. Cloud infrastructure

**Goal:** Use infrastructure building blocks responsibly.

**Concepts:** compute, containers, Kubernetes, managed databases, IaC.

**Files to Read:** [cloud-infrastructure/01-cloud-basics.md](cloud-infrastructure/01-cloud-basics.md), [cloud-infrastructure/10-cloud-cost-optimization.md](cloud-infrastructure/10-cloud-cost-optimization.md).

**Exercises:** Deploy a simple service on paper.

**Expected Outcome:** You can map architecture to infrastructure.


## 15. High-level design

**Goal:** Present complete system architecture.

**Concepts:** requirements, capacity, APIs, components, tradeoffs.

**Files to Read:** [high-level-design/01-hld-overview.md](high-level-design/01-hld-overview.md), [high-level-design/12-how-to-present-hld-in-interviews.md](high-level-design/12-how-to-present-hld-in-interviews.md).

**Exercises:** Design a notification system in 45 minutes.

**Expected Outcome:** You can tell a coherent design story.


## 16. Low-level design

**Goal:** Model classes and interactions.

**Concepts:** SOLID, patterns, class diagrams, sequence diagrams.

**Files to Read:** [low-level-design/01-lld-overview.md](low-level-design/01-lld-overview.md), [low-level-design/examples/01-parking-lot.md](low-level-design/examples/01-parking-lot.md).

**Exercises:** Design a rate limiter class model.

**Expected Outcome:** You can separate domain logic from infrastructure.


## 17. Big tech case studies

**Goal:** Combine concepts into realistic systems.

**Concepts:** feeds, chat, search, video, payments, ride sharing.

**Files to Read:** [case-studies/01-url-shortener.md](case-studies/01-url-shortener.md), [case-studies/30-llm-agent-platform.md](case-studies/30-llm-agent-platform.md).

**Exercises:** Complete one case study per day.

**Expected Outcome:** You can adapt known patterns to new products.


## 18. AI system design

**Goal:** Design model-powered products and platforms.

**Concepts:** inference, training, RAG, vector search, agents, evaluation.

**Files to Read:** [ai-system-design/01-ai-system-design-overview.md](ai-system-design/01-ai-system-design-overview.md), [ai-system-design/10-ai-observability-system.md](ai-system-design/10-ai-observability-system.md).

**Exercises:** Design a RAG assistant with evaluation.

**Expected Outcome:** You can discuss model quality and system reliability together.


## 19. Interview strategy

**Goal:** Convert knowledge into performance.

**Concepts:** clarification, communication, tradeoffs, follow-ups.

**Files to Read:** [interview-prep/01-system-design-interview-framework.md](interview-prep/01-system-design-interview-framework.md), [interview-prep/15-final-revision-checklist.md](interview-prep/15-final-revision-checklist.md).

**Exercises:** Practice one seven-minute explanation daily.

**Expected Outcome:** You can lead the interview conversation.


## 20. Mock interviews

**Goal:** Simulate pressure and score performance.

**Concepts:** round format, rubrics, red flags, self-review.

**Files to Read:** [mocks/01-url-shortener-mock.md](mocks/01-url-shortener-mock.md), [mocks/12-full-big-tech-loop-mock.md](mocks/12-full-big-tech-loop-mock.md).

**Exercises:** Complete all mocks with written self-review.

**Expected Outcome:** You can perform under time constraints.


## Roadmap Diagram

```mermaid
flowchart TD
    Thinking[Think clearly] --> Networking[Networking]
    Networking --> APIs[APIs]
    APIs --> Databases[Databases]
    Databases --> Caching[Caching]
    Caching --> Scale[Scalability]
    Scale --> Distributed[Distributed systems]
    Distributed --> Reliability[Reliability]
    Reliability --> HLD[High-level design]
    HLD --> CaseStudies[Case studies]
    CaseStudies --> Mocks[Mock interviews]
```

---
## Navigation

[⬅ Previous](README.md) | [🏠 Home](README.md) | [➡ Next](STUDY_PLAN.md)
