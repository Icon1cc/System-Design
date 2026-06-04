#!/usr/bin/env python3
"""Generate folder-specific README files for the System Design repository."""
from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class FolderGuide:
    path: str
    title: str
    overview: str
    why: str
    audience: str
    prerequisites: str
    study_steps: tuple[str, ...]
    interview_focus: tuple[str, ...]
    quality_bar: tuple[str, ...]
    practice: str
    outcome: tuple[str, ...]
    map_nodes: tuple[str, ...]


ACRONYMS = {
    "ai": "AI",
    "api": "API",
    "apis": "APIs",
    "acid": "ACID",
    "cdn": "CDN",
    "cdns": "CDNs",
    "cqrs": "CQRS",
    "ddos": "DDoS",
    "dns": "DNS",
    "ecommerce": "E-commerce",
    "grpc": "gRPC",
    "graphql": "GraphQL",
    "hld": "HLD",
    "http": "HTTP",
    "http1": "HTTP/1",
    "http2": "HTTP/2",
    "http3": "HTTP/3",
    "https": "HTTPS",
    "iac": "IaC",
    "ip": "IP",
    "jwt": "JWT",
    "linkedin": "LinkedIn",
    "lld": "LLD",
    "llm": "LLM",
    "ml": "ML",
    "nosql": "NoSQL",
    "oauth": "OAuth",
    "rag": "RAG",
    "readme": "README",
    "readmes": "READMEs",
    "rest": "REST",
    "sla": "SLA",
    "slas": "SLAs",
    "sli": "SLI",
    "slis": "SLIs",
    "slo": "SLO",
    "slos": "SLOs",
    "ssl": "SSL",
    "sql": "SQL",
    "tcp": "TCP",
    "tls": "TLS",
    "udp": "UDP",
    "url": "URL",
    "whatsapp": "WhatsApp",
    "youtube": "YouTube",
}

GUIDES = [
    FolderGuide(
        path="fundamentals",
        title="Fundamentals",
        overview="Core vocabulary for users, workflows, state, latency, reliability, scalability, and the interview mindset.",
        why="System design gets easier when every later topic can be tied back to a user promise, a source of truth, and a failure mode. This folder builds that base before introducing specialized infrastructure.",
        audience="Start here if you are new to system design, returning after a break, or struggling to explain why components exist in a design.",
        prerequisites="Basic programming experience and familiarity with client and server applications are enough.",
        study_steps=(
            "Read the files in numeric order because each term depends on the previous mental model.",
            "After each file, explain the user workflow, state boundary, and failure path without notes.",
            "Draw one small request path before moving to the next file.",
        ),
        interview_focus=(
            "Clarify users, workflows, and success criteria before drawing infrastructure.",
            "Name the source of truth, derived data, and first scaling limit.",
            "Explain latency, availability, reliability, and statefulness in plain language.",
        ),
        quality_bar=(
            "You can define each term with a real product example.",
            "You can explain what changes at 10x traffic.",
            "You can state one metric that proves the design is healthy.",
        ),
        practice="Pick a familiar app and describe it using users, clients, servers, state, latency, availability, scaling, and one failure scenario.",
        outcome=(
            "Explain system design as a set of explicit tradeoffs.",
            "Use consistent vocabulary across later folders.",
            "Avoid jumping to tools before requirements.",
        ),
        map_nodes=("Users", "Workflows", "State", "Latency", "Scale", "Failure"),
    ),
    FolderGuide(
        path="networking",
        title="Networking",
        overview="Request flow, DNS, IP, TCP, UDP, HTTP, TLS, WebSockets, gRPC, proxies, and CDNs.",
        why="Most system design interviews start with a user request. Networking knowledge lets you explain where latency, connection reuse, encryption, routing, and edge caching affect that request.",
        audience="Use this section if browser-to-service flow, protocol choice, or edge behavior feels fuzzy.",
        prerequisites="Know what a client and server are. The fundamentals folder is enough preparation.",
        study_steps=(
            "Trace one request from client to DNS, connection setup, gateway, service, and response.",
            "Compare protocols by latency, payload shape, streaming support, and operational complexity.",
            "Redraw the HTTP and CDN flows from memory.",
        ),
        interview_focus=(
            "Explain DNS, TLS, HTTP, proxies, and CDNs without overloading the answer.",
            "Choose REST, GraphQL, gRPC, WebSockets, or streaming based on product needs.",
            "Call out edge caching, connection limits, retries, and timeout behavior.",
        ),
        quality_bar=(
            "You can explain the request lifecycle end to end.",
            "You can identify where latency is added or reduced.",
            "You can choose a protocol with a tradeoff, not a preference.",
        ),
        practice="Draw the request path for loading a video watch page, including DNS, TLS, CDN, API calls, and one failed dependency.",
        outcome=(
            "Understand how machines find and communicate with each other.",
            "Use protocol tradeoffs in API and case-study designs.",
            "Recognize edge and network bottlenecks during interviews.",
        ),
        map_nodes=("Client", "DNS", "Transport", "HTTP", "Proxy", "CDN"),
    ),
    FolderGuide(
        path="api-design",
        title="API Design",
        overview="Service contracts, REST, GraphQL, gRPC, versioning, pagination, sorting, filtering, idempotency, rate limiting, and authorization.",
        why="APIs define the visible contract between clients and services. Weak APIs create retry bugs, data leaks, migration pain, and unclear ownership.",
        audience="Use this section when you need to design endpoints, service contracts, or client-visible state transitions.",
        prerequisites="Understand basic HTTP and the difference between read and write operations.",
        study_steps=(
            "Start with resource ownership and user actions before naming endpoints.",
            "Write request and response examples for unsafe operations.",
            "Add pagination, idempotency, auth, and error semantics explicitly.",
        ),
        interview_focus=(
            "Design APIs from requirements, not from database tables.",
            "Use idempotency keys for retryable writes.",
            "Explain pagination, versioning, auth, and rate limits as part of the contract.",
        ),
        quality_bar=(
            "The API makes invalid state transitions hard to request.",
            "Error responses are specific enough for clients to recover.",
            "The contract can evolve without breaking old clients.",
        ),
        practice="Design APIs for creating, confirming, listing, and canceling a booking. Include idempotency and pagination.",
        outcome=(
            "Produce clear endpoint shapes for HLD case studies.",
            "Discuss API correctness under retries and version changes.",
            "Separate public contracts from internal implementation details.",
        ),
        map_nodes=("Resources", "Operations", "Validation", "Idempotency", "Auth", "Evolution"),
    ),
    FolderGuide(
        path="databases",
        title="Databases",
        overview="SQL, NoSQL, indexes, transactions, normalization, replication, sharding, consistency models, and database selection.",
        why="Databases hold the durable truth of most systems. The wrong access pattern, transaction boundary, or shard key often becomes the hardest design mistake to repair.",
        audience="Use this section when storage choice, query shape, consistency, or scaling tradeoffs are the core uncertainty.",
        prerequisites="Know basic CRUD operations and why durable state matters.",
        study_steps=(
            "For each topic, name the source of truth and the read and write access patterns.",
            "Connect indexes, transactions, replication, and sharding to concrete queries.",
            "Compare database families by guarantees and operations, not popularity.",
        ),
        interview_focus=(
            "Choose storage from access patterns and invariants.",
            "Explain consistency, transactions, indexes, and replication lag.",
            "Name what can be rebuilt and what must be durable.",
        ),
        quality_bar=(
            "Every database choice has a stated query pattern.",
            "Every consistency choice has a user-visible reason.",
            "Every derived store has a rebuild or backfill story.",
        ),
        practice="Model users, orders, payments, and audit events for an e-commerce checkout. State indexes and consistency needs.",
        outcome=(
            "Choose databases with defensible tradeoffs.",
            "Explain source-of-truth and derived-store boundaries.",
            "Recognize database bottlenecks before adding infrastructure.",
        ),
        map_nodes=("Data", "Access Patterns", "Indexes", "Transactions", "Replication", "Sharding"),
    ),
    FolderGuide(
        path="caching",
        title="Caching",
        overview="Client, CDN, application, database, distributed caches, cache-aside, write policies, invalidation, eviction, and interview patterns.",
        why="Caching improves latency and protects backends, but stale data can break correctness, privacy, and trust. This folder teaches when caching helps and when it is dangerous.",
        audience="Use this section when a read-heavy path is slow, expensive, or vulnerable to traffic spikes.",
        prerequisites="Understand databases, HTTP basics, and the difference between source-of-truth and derived data.",
        study_steps=(
            "Classify each cache by location, owner, key, value, TTL, and invalidation trigger.",
            "Trace a cache hit, miss, stale read, and write invalidation.",
            "Connect eviction and write policy to user impact.",
        ),
        interview_focus=(
            "Add caching only after naming the bottleneck.",
            "Define stale-data tolerance and invalidation behavior.",
            "Explain hot keys, stampedes, and cache poisoning risk.",
        ),
        quality_bar=(
            "The cache has a clear key, owner, TTL, and fallback path.",
            "Stale data behavior is acceptable for the workflow.",
            "The design handles misses, evictions, and backend overload.",
        ),
        practice="Add caching to a product detail page and then explain how price, inventory, and recommendations use different cache rules.",
        outcome=(
            "Use caching as a targeted optimization.",
            "Avoid treating caches as durable state.",
            "Explain invalidation and failure behavior clearly.",
        ),
        map_nodes=("Bottleneck", "Key", "TTL", "Invalidation", "Eviction", "Fallback"),
    ),
    FolderGuide(
        path="scalability",
        title="Scalability",
        overview="Load balancing, horizontal and vertical scaling, autoscaling, backpressure, capacity planning, hot partitions, and read or write-heavy systems.",
        why="Scaling is not adding more machines blindly. It is identifying the constrained resource, reducing contention, and protecting the system during growth or bursts.",
        audience="Use this section when traffic, storage, queue depth, fanout, or tenant skew shapes the design.",
        prerequisites="Know basic service, database, cache, and queue concepts.",
        study_steps=(
            "Estimate enough to find the first constrained resource.",
            "Separate read path, write path, background work, and operational limits.",
            "Practice explaining which scaling move comes first and why.",
        ),
        interview_focus=(
            "Use numbers to justify load balancers, replicas, partitions, queues, and caches.",
            "Explain horizontal scaling, hot partitions, and backpressure.",
            "Name the next bottleneck after the proposed fix.",
        ),
        quality_bar=(
            "Estimates change a concrete design decision.",
            "Scaling strategy is different for reads, writes, and async work.",
            "The design names overload behavior before failure.",
        ),
        practice="Estimate peak load for a flash sale and explain the first cache, queue, partition, and backpressure decision.",
        outcome=(
            "Identify bottlenecks with simple calculations.",
            "Scale systems while preserving correctness.",
            "Discuss growth limits in case studies and mocks.",
        ),
        map_nodes=("Estimate", "Bottleneck", "Partition", "Replica", "Backpressure", "Next Limit"),
    ),
    FolderGuide(
        path="distributed-systems",
        title="Distributed Systems",
        overview="Consensus, leader election, quorums, replication, partitions, eventual consistency, sagas, clocks, IDs, locks, service discovery, and configuration.",
        why="Distributed systems fail in ways single processes do not. Messages can be delayed, duplicated, reordered, or lost while each node appears healthy.",
        audience="Use this section when correctness depends on coordination between machines or services.",
        prerequisites="Understand databases, retries, and basic failure handling.",
        study_steps=(
            "For each mechanism, state the failure it solves and the failure it introduces.",
            "Trace behavior during a network partition, retry, leader change, or clock skew.",
            "Connect guarantees to user-visible invariants.",
        ),
        interview_focus=(
            "Discuss consistency, availability, ordering, idempotency, and compensation honestly.",
            "Use consensus and locks only when simpler ownership cannot work.",
            "Explain what users see during partial failure.",
        ),
        quality_bar=(
            "The invariant is explicit.",
            "The design handles duplicates, retries, and partitions.",
            "Coordination is justified by correctness, not habit.",
        ),
        practice="Design an order workflow across inventory, payment, and fulfillment. Explain retries, sagas, and compensation.",
        outcome=(
            "Reason about partial failure and coordination.",
            "Choose between strong consistency and eventual consistency.",
            "Avoid unsafe distributed shortcuts in interviews.",
        ),
        map_nodes=("Invariant", "Messages", "Quorum", "Partition", "Retry", "Recovery"),
    ),
    FolderGuide(
        path="messaging-streaming",
        title="Messaging and Streaming",
        overview="Queues, pub-sub, event streams, Kafka-style architecture, consumer groups, delivery semantics, dead-letter queues, and event-driven architecture.",
        why="Messaging decouples work and absorbs bursts, but it also introduces lag, duplicates, ordering questions, and replay responsibilities.",
        audience="Use this section when work is slow, bursty, fanout-heavy, or safe to process asynchronously.",
        prerequisites="Understand APIs, databases, retries, and basic distributed failure.",
        study_steps=(
            "Separate commands, events, tasks, and streams.",
            "Trace producer, broker, consumer, retry, dead-letter, and replay paths.",
            "State the delivery guarantee and the idempotency requirement.",
        ),
        interview_focus=(
            "Choose queues or streams based on workflow and replay needs.",
            "Explain at-least-once delivery, ordering, consumer groups, and dead letters.",
            "Name queue depth, lag, and duplicate-processing metrics.",
        ),
        quality_bar=(
            "The async boundary has a clear reason.",
            "Consumers are idempotent where duplicate delivery is possible.",
            "Replay and poison-message handling are defined.",
        ),
        practice="Design notification delivery for email, SMS, and push. Include retries, dead letters, and user preference changes.",
        outcome=(
            "Use async work deliberately.",
            "Explain delivery and ordering semantics.",
            "Design resilient event-driven systems.",
        ),
        map_nodes=("Producer", "Broker", "Consumer", "Retry", "Dead Letter", "Replay"),
    ),
    FolderGuide(
        path="storage-systems",
        title="Storage Systems",
        overview="Object, file, block, blob, content-addressed, distributed file, video, log storage, and storage selection.",
        why="Storage choices shape durability, access latency, cost, retention, compliance, and rebuild strategy. Large systems often fail because bytes and metadata are treated the same.",
        audience="Use this section when the design stores media, files, logs, backups, or large immutable objects.",
        prerequisites="Know basic database and caching concepts.",
        study_steps=(
            "Separate metadata from large binary content.",
            "Compare storage models by access pattern, durability, latency, and cost.",
            "Explain lifecycle, retention, compaction, and restore paths.",
        ),
        interview_focus=(
            "Choose object, file, block, or log storage from workload needs.",
            "Explain durability, availability, consistency, and cost tradeoffs.",
            "Connect storage to CDN, indexing, backup, and compliance.",
        ),
        quality_bar=(
            "The storage type matches the dominant access pattern.",
            "Retention and recovery behavior are explicit.",
            "Metadata and bytes have separate ownership.",
        ),
        practice="Design storage for user uploads, thumbnails, video segments, and audit logs. State which stores are source-of-truth.",
        outcome=(
            "Select storage systems with confidence.",
            "Separate blobs, metadata, indexes, and logs.",
            "Discuss durability and cost during case studies.",
        ),
        map_nodes=("Metadata", "Bytes", "Access", "Durability", "Lifecycle", "Recovery"),
    ),
    FolderGuide(
        path="architecture-patterns",
        title="Architecture Patterns",
        overview="Monoliths, modular monoliths, microservices, service-oriented architecture, event-driven systems, serverless, CQRS, event sourcing, strangler migration, and ADRs.",
        why="Architecture patterns are tradeoff bundles. They affect team ownership, deployability, coupling, data consistency, observability, and cost.",
        audience="Use this section when choosing or explaining the shape of a service architecture.",
        prerequisites="Understand APIs, databases, messaging, and reliability basics.",
        study_steps=(
            "For each pattern, identify the problem it solves and the new coordination cost it creates.",
            "Compare patterns with the same product workflow.",
            "Practice migration reasoning, especially when moving from monolith to services.",
        ),
        interview_focus=(
            "Avoid treating microservices as a default answer.",
            "Explain ownership, coupling, deployability, and data consistency.",
            "Use ADR-style reasoning for tradeoffs.",
        ),
        quality_bar=(
            "The chosen pattern matches team and product constraints.",
            "The data ownership model is clear.",
            "Operational complexity is acknowledged.",
        ),
        practice="Take a small marketplace app and explain when it should remain a modular monolith and when a service split becomes justified.",
        outcome=(
            "Compare architecture shapes pragmatically.",
            "Explain migration paths and tradeoffs.",
            "Use patterns as tools, not labels.",
        ),
        map_nodes=("Problem", "Ownership", "Coupling", "Data", "Operations", "Migration"),
    ),
    FolderGuide(
        path="reliability",
        title="Reliability",
        overview="Reliability basics, SLOs, fault tolerance, retries, timeouts, circuit breakers, redundancy, degradation, disaster recovery, chaos engineering, and incidents.",
        why="Reliable systems keep the user promise during expected failure. This folder turns failure handling into explicit design choices instead of afterthoughts.",
        audience="Use this section when failures, on-call risk, incident response, or uptime targets matter.",
        prerequisites="Understand APIs, databases, caching, and distributed systems basics.",
        study_steps=(
            "Define the user-visible reliability target before adding mechanisms.",
            "Trace timeout, retry, circuit breaker, fallback, and recovery behavior.",
            "Connect each reliability choice to an SLO or incident scenario.",
        ),
        interview_focus=(
            "Explain retries with bounds, backoff, jitter, and idempotency.",
            "Discuss graceful degradation and disaster recovery.",
            "Name alerts and runbook actions, not only architecture boxes.",
        ),
        quality_bar=(
            "The design fails predictably instead of cascading.",
            "Critical workflows have recovery and rollback plans.",
            "Reliability is measured with user-visible signals.",
        ),
        practice="Write a failure plan for checkout when inventory, payment, or email delivery is degraded.",
        outcome=(
            "Design for partial failure.",
            "Use reliability patterns without creating retry storms.",
            "Discuss incident behavior in interviews.",
        ),
        map_nodes=("SLO", "Failure", "Timeout", "Retry", "Fallback", "Recovery"),
    ),
    FolderGuide(
        path="observability",
        title="Observability",
        overview="Logging, metrics, tracing, alerting, dashboards, user experience monitoring, and debugging distributed systems.",
        why="You cannot operate what you cannot understand. Observability connects architecture decisions to production behavior and user impact.",
        audience="Use this section when you need to debug, monitor, or explain how operators know a system is healthy.",
        prerequisites="Understand request flow, service boundaries, and failure handling.",
        study_steps=(
            "Separate logs, metrics, traces, events, and dashboards by purpose.",
            "Define golden signals for one real workflow.",
            "Trace one user request across services and async work.",
        ),
        interview_focus=(
            "Add observability to every critical path, not as a final checkbox.",
            "Explain p95, p99, saturation, error budget, and queue lag.",
            "State what alert fires first and what an operator does next.",
        ),
        quality_bar=(
            "Every critical workflow has latency, error, saturation, and correctness signals.",
            "Traces connect synchronous and asynchronous work where practical.",
            "Alerts are actionable and tied to user impact.",
        ),
        practice="Define logs, metrics, traces, dashboards, and alerts for a chat message send path.",
        outcome=(
            "Instrument designs with practical signals.",
            "Debug failures across service boundaries.",
            "Explain operational readiness in interviews.",
        ),
        map_nodes=("Logs", "Metrics", "Traces", "Dashboards", "Alerts", "Runbooks"),
    ),
    FolderGuide(
        path="security",
        title="Security",
        overview="Authentication, authorization, OAuth, JWT, sessions, encryption, secrets, DDoS defense, API security, multitenancy, and interview patterns.",
        why="Security is part of architecture. Trust boundaries, permissions, secrets, abuse controls, and audit logs must be designed before sensitive workflows launch.",
        audience="Use this section when a design handles identity, private data, money, tenancy, or public abuse surfaces.",
        prerequisites="Understand APIs, databases, and basic networking.",
        study_steps=(
            "Identify trust boundaries and sensitive actions before choosing mechanisms.",
            "Separate authentication from authorization.",
            "Trace credential handling, encryption, audit, and abuse controls.",
        ),
        interview_focus=(
            "Discuss authn, authz, encryption, secrets, rate limits, and audit events.",
            "Explain fail-closed behavior for sensitive operations.",
            "Cover tenant isolation and abuse prevention when relevant.",
        ),
        quality_bar=(
            "Every sensitive operation has authorization and audit behavior.",
            "Secrets and tokens are scoped, rotated, and protected.",
            "The design limits blast radius under compromise.",
        ),
        practice="Threat model a file-sharing service. Include public links, private documents, admin access, and abuse reports.",
        outcome=(
            "Treat security as a design constraint.",
            "Explain trust boundaries clearly.",
            "Add practical protection to case studies.",
        ),
        map_nodes=("Identity", "Authorization", "Secrets", "Encryption", "Abuse", "Audit"),
    ),
    FolderGuide(
        path="performance",
        title="Performance",
        overview="Performance basics, latency budgeting, throughput optimization, profiling, database, cache, network performance, tail latency, and testing.",
        why="Performance work is useful only when it protects a user-visible target. This folder teaches how to budget, measure, and improve latency and throughput without guessing.",
        audience="Use this section when a system is slow, expensive, or near saturation.",
        prerequisites="Understand request flow, databases, caching, and basic metrics.",
        study_steps=(
            "Define the user-visible latency or throughput target.",
            "Break the request into a latency budget and identify the slowest dependency.",
            "Use profiling and load tests to validate improvements.",
        ),
        interview_focus=(
            "Discuss p50, p95, p99, throughput, saturation, and load testing.",
            "Explain database, cache, and network performance tradeoffs.",
            "Avoid optimizing before measuring.",
        ),
        quality_bar=(
            "Performance claims are tied to measurements.",
            "Tail latency and saturation are considered.",
            "Optimizations preserve correctness and reliability.",
        ),
        practice="Create a latency budget for search autocomplete, then identify which component must improve first.",
        outcome=(
            "Reason about performance with data.",
            "Explain tail latency and bottlenecks.",
            "Make optimization tradeoffs in interviews.",
        ),
        map_nodes=("Target", "Budget", "Measure", "Bottleneck", "Optimize", "Verify"),
    ),
    FolderGuide(
        path="cloud-infrastructure",
        title="Cloud Infrastructure",
        overview="Cloud basics, compute, containers, Kubernetes, load balancers, managed databases, object storage, message brokers, infrastructure as code, and cost optimization.",
        why="Infrastructure turns designs into deployable systems. Good choices balance reliability, cost, operational maturity, and team control.",
        audience="Use this section when you need to map architecture boxes to real deployment building blocks.",
        prerequisites="Understand service architecture, databases, messaging, reliability, and observability basics.",
        study_steps=(
            "Map each architecture component to compute, storage, network, or managed service needs.",
            "State what the team operates directly and what the platform manages.",
            "Connect cost, reliability, scaling, and deployment constraints.",
        ),
        interview_focus=(
            "Use infrastructure details only when they change the design.",
            "Explain load balancers, containers, managed databases, object storage, and message brokers.",
            "Discuss cost, deployment, and operational tradeoffs.",
        ),
        quality_bar=(
            "Every infrastructure choice has an ownership model.",
            "Cost and reliability are visible in the design.",
            "The deployment path supports monitoring and rollback.",
        ),
        practice="Map a URL shortener design to cloud primitives and state which parts are managed services.",
        outcome=(
            "Translate architecture into deployable infrastructure.",
            "Discuss managed service tradeoffs.",
            "Include cost and operations in HLD answers.",
        ),
        map_nodes=("Compute", "Network", "Storage", "Managed Services", "IaC", "Cost"),
    ),
    FolderGuide(
        path="high-level-design",
        title="High-Level Design",
        overview="Requirements, capacity estimation, API contracts, data modeling, component design, scaling, failure handling, observability, security, cost, and interview presentation.",
        why="HLD is where separate topics become a coherent architecture. Strong HLD answers show requirements, estimates, APIs, data, components, operations, and tradeoffs in one story.",
        audience="Use this section when practicing end-to-end interview answers or production architecture reviews.",
        prerequisites="Complete fundamentals, networking, API design, databases, caching, scalability, reliability, and observability first.",
        study_steps=(
            "Use the HLD flow for every case study: requirements, estimates, APIs, data, architecture, deep dive, tradeoffs.",
            "Practice drawing read, write, async, and failure paths.",
            "Close each design with the first bottleneck and one accepted tradeoff.",
        ),
        interview_focus=(
            "Drive the interview with structure and explicit assumptions.",
            "Use capacity estimates only when they affect the design.",
            "Explain scaling, failure, security, observability, and cost.",
        ),
        quality_bar=(
            "Every component maps to a requirement.",
            "The source of truth and derived stores are named.",
            "The answer includes a deep dive and tradeoff summary.",
        ),
        practice="Redo one case study using the HLD template and record a five-minute architecture explanation.",
        outcome=(
            "Present complete system designs under time pressure.",
            "Link architecture choices to product requirements.",
            "Handle follow-up questions with clear tradeoffs.",
        ),
        map_nodes=("Requirements", "Estimates", "APIs", "Data", "Architecture", "Tradeoffs"),
    ),
    FolderGuide(
        path="low-level-design",
        title="Low-Level Design",
        overview="Object-oriented design, SOLID, design patterns, class diagrams, sequence diagrams, domain modeling, concurrency basics, extensibility, and LLD interview presentation.",
        why="LLD tests whether you can turn requirements into maintainable objects, APIs, relationships, and extensible behavior without over-engineering.",
        audience="Use this section when preparing for object-oriented design interviews or designing internal application structure.",
        prerequisites="Know basic programming, classes, interfaces, and API design.",
        study_steps=(
            "Start from requirements and domain entities before naming patterns.",
            "Draw relationships and sequence diagrams for the main workflow.",
            "Check extensibility only after the simple design works.",
        ),
        interview_focus=(
            "Explain entities, relationships, APIs, and sequence flow.",
            "Use SOLID and patterns to solve a named problem.",
            "Discuss concurrency, errors, and extensibility without bloating the design.",
        ),
        quality_bar=(
            "The model has cohesive responsibilities.",
            "The design supports the required workflows.",
            "Patterns reduce complexity instead of decorating the answer.",
        ),
        practice="Design a parking lot or cache in 45 minutes. Include entities, APIs, class diagram, sequence diagram, and extension points.",
        outcome=(
            "Structure maintainable object designs.",
            "Communicate class and sequence diagrams clearly.",
            "Avoid pattern-driven over-design.",
        ),
        map_nodes=("Requirements", "Entities", "APIs", "Classes", "Sequence", "Extensions"),
    ),
    FolderGuide(
        path="low-level-design/examples",
        title="Low-Level Design Examples",
        overview="Worked LLD examples for parking lot, elevator system, rate limiter, notification system, Splitwise, library management, cache design, and logging framework.",
        why="Examples turn LLD concepts into repeatable interview practice. They show how requirements become entities, classes, APIs, relationships, sequence flows, and extension points.",
        audience="Use this section after studying the main LLD concepts and before timed mock interviews.",
        prerequisites="Understand OOD basics, SOLID, class diagrams, sequence diagrams, and API/domain modeling.",
        study_steps=(
            "Attempt the design before reading the example.",
            "Compare your entities, responsibilities, and extension points with the file.",
            "Redo the same design with one changed requirement.",
        ),
        interview_focus=(
            "Drive from requirements to entities before class details.",
            "Explain sequence flow and error handling.",
            "Use patterns only when the example benefits from them.",
        ),
        quality_bar=(
            "The design supports the main workflow cleanly.",
            "Classes have clear responsibilities.",
            "The extension story is realistic and limited.",
        ),
        practice="Pick one example, hide the solution, design it in 35 minutes, then rewrite the weakest section.",
        outcome=(
            "Recognize common LLD shapes.",
            "Explain design decisions with examples.",
            "Improve timed interview performance.",
        ),
        map_nodes=("Prompt", "Entities", "Classes", "APIs", "Sequence", "Review"),
    ),
    FolderGuide(
        path="ai-system-design",
        title="AI System Design",
        overview="AI system overview, ML inference, feature stores, training platforms, RAG, vector search, LLM chatbots, agents, evaluation platforms, and AI observability.",
        why="AI-backed systems add model quality, data freshness, safety, latency, cost, and evaluation concerns to normal distributed systems design.",
        audience="Use this section when designing ML inference, RAG, vector search, LLM chatbots, agents, or production AI platforms.",
        prerequisites="Know HLD basics, databases, caching, messaging, observability, and security. Basic ML vocabulary helps.",
        study_steps=(
            "Separate source data, derived features, model outputs, and audit logs.",
            "Trace online inference and offline data pipelines separately.",
            "Define evaluation, safety, cost, and latency targets before selecting models.",
        ),
        interview_focus=(
            "Explain retrieval, inference, evaluation, observability, and safety.",
            "Discuss latency, cost, quality, drift, and privacy tradeoffs.",
            "Treat model output and tool calls as untrusted until validated.",
        ),
        quality_bar=(
            "The quality metric is explicit.",
            "Permissions and safety checks are in the data path.",
            "The design tracks versions for models, prompts, embeddings, and data.",
        ),
        practice="Design a RAG assistant for private documents. Include ingestion, retrieval, ACL filtering, generation, evaluation, and monitoring.",
        outcome=(
            "Design AI systems with production constraints.",
            "Discuss RAG, vector search, agents, and evaluation.",
            "Balance quality, latency, cost, and safety.",
        ),
        map_nodes=("Data", "Features", "Retrieval", "Model", "Evaluation", "Monitoring"),
    ),
    FolderGuide(
        path="case-studies",
        title="Case Studies",
        overview="End-to-end designs for product and infrastructure systems such as URL shortener, rate limiter, YouTube, Netflix, search, payments, distributed cache, RAG, and LLM agent platforms.",
        why="Case studies force concepts to interact. They are where requirements, estimates, APIs, data models, architecture, reliability, observability, security, bottlenecks, and tradeoffs become one answer.",
        audience="Use this section after core topics, or during interview preparation when you need full-system practice.",
        prerequisites="Complete fundamentals through high-level design before relying on these as answer templates.",
        study_steps=(
            "Read the problem statement, then design for 35 to 45 minutes before checking the file.",
            "Compare your requirements, estimates, APIs, data model, architecture, and tradeoffs.",
            "Rewrite the weakest section and repeat the same case later.",
        ),
        interview_focus=(
            "Start simple, then justify every cache, queue, index, replica, and region.",
            "Name source-of-truth state and rebuildable derived systems.",
            "Close with bottlenecks, failure modes, security, observability, and tradeoffs.",
        ),
        quality_bar=(
            "The design protects a concrete user promise.",
            "Every component has ownership and failure behavior.",
            "The explanation can be delivered under interview time pressure.",
        ),
        practice="Pick YouTube, Google Search, Uber, Payment System, RAG Knowledge Assistant, or LLM Agent Platform and run it as a timed mock.",
        outcome=(
            "Build full architecture answers from scratch.",
            "Handle common big-tech follow-ups.",
            "Develop production-grade tradeoff judgment.",
        ),
        map_nodes=("Prompt", "Requirements", "Estimates", "Design", "Deep Dive", "Review"),
    ),
    FolderGuide(
        path="interview-prep",
        title="Interview Preparation",
        overview="Interview framework, requirements gathering, capacity estimation, APIs, database and caching choices, scaling choices, tradeoff discussion, architecture drawing, follow-ups, senior signals, and final revision.",
        why="Interview preparation converts knowledge into clear communication under time pressure. This folder focuses on pacing, structure, explanations, and common traps.",
        audience="Use this section when interviews are scheduled or when your designs are technically correct but hard to present.",
        prerequisites="Understand the core system design topics and have attempted at least a few case studies.",
        study_steps=(
            "Practice the interview framework until it feels natural.",
            "Memorize the order of questions, not a fixed architecture.",
            "Use rubrics and red flags to evaluate your own answers.",
        ),
        interview_focus=(
            "Clarify scope before designing.",
            "Estimate only numbers that influence architecture.",
            "Explain tradeoffs, follow-ups, and senior-level judgment clearly.",
        ),
        quality_bar=(
            "You can drive a 45-minute round without losing structure.",
            "You can recover when an interviewer changes constraints.",
            "You can summarize the accepted tradeoff in a concise close.",
        ),
        practice="Record a seven-minute answer for one case study and score it against the framework.",
        outcome=(
            "Communicate designs clearly.",
            "Avoid common interview traps.",
            "Show senior engineering signals during follow-ups.",
        ),
        map_nodes=("Clarify", "Estimate", "Design", "Deep Dive", "Tradeoff", "Close"),
    ),
    FolderGuide(
        path="mocks",
        title="Mock Interviews",
        overview="Timed mock prompts for URL shortener, chat, news feed, YouTube, Netflix, Google Search, Uber, payments, distributed cache, RAG, LLM agent platform, and a full big-tech loop.",
        why="Mocks test whether you can apply the repository under realistic pressure. They expose pacing problems, missing requirements, weak tradeoffs, and unclear explanations.",
        audience="Use this section when you are ready to practice full rounds or diagnose interview performance.",
        prerequisites="Complete the relevant case study or topic area before using a mock as a timed exercise.",
        study_steps=(
            "Run the prompt with a timer before reading the expected design.",
            "Score yourself with the rubric.",
            "Repeat the same prompt after fixing one weak area.",
        ),
        interview_focus=(
            "Drive the conversation and keep time.",
            "State assumptions, data ownership, and failure behavior.",
            "Close with a tradeoff and the first bottleneck.",
        ),
        quality_bar=(
            "The answer covers requirements, APIs, data, architecture, reliability, security, and observability.",
            "The diagram can be explained in under one minute.",
            "The final summary is concise and honest.",
        ),
        practice="Pick one mock and run it twice: once slowly for correctness and once with a strict 45-minute timer.",
        outcome=(
            "Improve pacing and answer structure.",
            "Handle follow-ups without panic.",
            "Convert notes into interview performance.",
        ),
        map_nodes=("Prompt", "Clarify", "Design", "Deep Dive", "Rubric", "Repeat"),
    ),
    FolderGuide(
        path="quizzes",
        title="Quizzes",
        overview="Topic quizzes for fundamentals, networking, APIs, databases, caching, scalability, distributed systems, messaging, storage, reliability, observability, security, performance, cloud, HLD, LLD, case studies, AI system design, interview strategy, and final review.",
        why="Quizzes reveal gaps before those gaps appear in case studies or interviews. They are best used for active recall and scenario reasoning.",
        audience="Use this section after finishing a folder or before revisiting weak topics.",
        prerequisites="Read the matching topic files first.",
        study_steps=(
            "Answer without looking at notes.",
            "Explain why each correct answer is correct and why tempting alternatives fail.",
            "Turn missed questions into mini case-study prompts.",
        ),
        interview_focus=(
            "Use quiz misses to find weak assumptions.",
            "Practice concise explanations.",
            "Connect definitions to tradeoffs and failure modes.",
        ),
        quality_bar=(
            "You can explain the answer, not only select it.",
            "Missed questions lead to a concrete reread or exercise.",
            "Repeated misses become mock interview drills.",
        ),
        practice="Take one quiz cold, then write a two-sentence explanation for every missed answer.",
        outcome=(
            "Improve recall and reasoning.",
            "Find weak topics quickly.",
            "Prepare for follow-up questions.",
        ),
        map_nodes=("Recall", "Explain", "Miss", "Reread", "Practice", "Retest"),
    ),
    FolderGuide(
        path="cheatsheets",
        title="Cheatsheets",
        overview="Compact revision sheets for system design basics, networking, APIs, databases, caching, scalability, distributed systems, messaging, storage, reliability, observability, security, HLD, LLD, and interview strategy.",
        why="Cheatsheets are for final review, not first learning. They compress decision rules, traps, and interview reminders into a quick format.",
        audience="Use this section before mocks, interviews, or rereads of a topic you already know.",
        prerequisites="Read the full topic folders first so the compressed notes have context.",
        study_steps=(
            "Review the cheatsheet after completing the matching folder.",
            "Turn each rule into a product example.",
            "Use the final checklist before timed practice.",
        ),
        interview_focus=(
            "Recall decision rules quickly.",
            "Avoid common traps under time pressure.",
            "Use concise language for tradeoffs.",
        ),
        quality_bar=(
            "Every rule can be explained with an example.",
            "The sheet helps recall without replacing deeper study.",
            "Review leads to a clearer mock answer.",
        ),
        practice="Pick one cheatsheet and convert five bullets into interview-ready sentences.",
        outcome=(
            "Review important ideas quickly.",
            "Strengthen last-mile interview preparation.",
            "Reduce vague explanations in mocks.",
        ),
        map_nodes=("Review", "Rule", "Example", "Trap", "Checklist", "Mock"),
    ),
    FolderGuide(
        path="templates",
        title="Templates",
        overview="Reusable templates for system design interviews, HLD, LLD, capacity estimation, API design, data modeling, tradeoff analysis, case studies, mock self-review, and ADRs.",
        why="Templates prevent blank-page drift. They give repeatable structure while still requiring real requirements, tradeoffs, and design decisions.",
        audience="Use this section when practicing designs, reviewing mocks, or writing your own architecture notes.",
        prerequisites="Understand the topic you are applying the template to.",
        study_steps=(
            "Fill templates by hand rather than only reading them.",
            "Remove sections that do not apply and explain why.",
            "Use the self-review template after every mock.",
        ),
        interview_focus=(
            "Use templates as structure, not as a script.",
            "Keep assumptions visible.",
            "Close with tradeoffs, risks, and follow-up handling.",
        ),
        quality_bar=(
            "The completed template contains real decisions.",
            "Every section has a reason to exist.",
            "The result is concise enough to explain aloud.",
        ),
        practice="Fill the HLD template for a notification system and then reduce it to a five-minute verbal answer.",
        outcome=(
            "Practice with repeatable structure.",
            "Improve self-review discipline.",
            "Write clear architecture notes.",
        ),
        map_nodes=("Prompt", "Template", "Fill", "Review", "Revise", "Explain"),
    ),
    FolderGuide(
        path="diagrams",
        title="Diagrams",
        overview="Diagram rules for communicating architecture, data ownership, async boundaries, failure paths, and operational signals clearly.",
        why="A diagram is useful only when it makes the design easier to explain. Good diagrams show ownership, data flow, dependencies, and the one or two boundaries that matter most.",
        audience="Use this section when your architecture diagrams are too vague, too crowded, or disconnected from the text.",
        prerequisites="Understand the system you are drawing and the user workflow it supports.",
        study_steps=(
            "Draw the user workflow before infrastructure details.",
            "Mark source-of-truth stores, derived systems, queues, caches, and external providers differently.",
            "Keep the diagram small enough to explain in one minute.",
        ),
        interview_focus=(
            "Use diagrams to guide the conversation, not to decorate the answer.",
            "Keep labels specific to ownership and responsibility.",
            "Ensure the diagram matches APIs, data model, and failure behavior.",
        ),
        quality_bar=(
            "The diagram has no generic service labels when a specific owner is known.",
            "Source-of-truth and derived state are distinguishable.",
            "Failure-relevant boundaries are visible.",
        ),
        practice="Redraw a case-study diagram with fewer boxes, clearer ownership labels, and one explicit failure or async path.",
        outcome=(
            "Create readable GitHub Mermaid diagrams.",
            "Use diagrams to explain tradeoffs.",
            "Avoid diagrams that contradict the written design.",
        ),
        map_nodes=("Workflow", "Ownership", "Data", "Async", "Failure", "Signal"),
    ),
    FolderGuide(
        path="tools",
        title="Tools",
        overview="Repository maintenance scripts for link validation, index generation, Markdown quality checks, formatting fixes, and folder README refreshes.",
        why="The tools keep this personal learning repository consistent as content grows. They catch broken links, weak structure, numbering mistakes, missing navigation, and formatting drift.",
        audience="Use this section when editing repository content or reviewing changes before committing.",
        prerequisites="Python 3 is required for the maintenance scripts.",
        study_steps=(
            "Run the formatter after large Markdown edits.",
            "Regenerate the repository index after adding, removing, or renaming Markdown files.",
            "Run link and quality checks before final review.",
        ),
        interview_focus=(
            "This folder is not interview content, but it protects the study material from becoming hard to navigate.",
            "Use validation results as a cleanup checklist.",
            "Fix content at the source instead of weakening checks.",
        ),
        quality_bar=(
            "Scripts are deterministic and dependency-free.",
            "Failures are specific enough to act on.",
            "Generated content is documented as generated.",
        ),
        practice="Run the validation commands after one documentation edit and inspect the exact failure output if a check fails.",
        outcome=(
            "Maintain the repository without manual link audits.",
            "Keep navigation and numbering consistent.",
            "Catch formatting and quality issues early.",
        ),
        map_nodes=("Format", "Index", "Links", "Quality", "Diff", "Review"),
    ),
]


def title_for_file(path: Path) -> str:
    if path.name == "README.md":
        return "README"
    stem = path.stem
    if len(stem) > 3 and stem[:2].isdigit() and stem[2] == "-":
        stem = stem[3:]
    words = stem.replace("_", "-").split("-")
    formatted: list[str] = []
    for index, word in enumerate(words):
        lower = word.lower()
        if lower in ACRONYMS:
            formatted.append(ACRONYMS[lower])
        elif lower in {"and", "or", "vs", "for", "to", "in", "of", "the", "at"} and index:
            formatted.append(lower)
        else:
            formatted.append(lower.capitalize())
    return " ".join(formatted)


def files_for(guide: FolderGuide) -> list[Path]:
    directory = ROOT / guide.path
    if guide.path == "tools":
        return sorted(path for path in directory.iterdir() if path.suffix == ".py")
    return sorted(
        path
        for path in directory.iterdir()
        if path.suffix == ".md" and path.name != "README.md"
    )


def expected_home_link(readme: Path) -> str:
    target = os.path.relpath(ROOT / "README.md", readme.parent)
    return target.replace(os.sep, "/")


def relative_link(readme: Path, target: Path) -> str:
    return os.path.relpath(target, readme.parent).replace(os.sep, "/")


def navigation_for(index: int, readme: Path) -> tuple[str, str, str]:
    previous_guide = GUIDES[index - 1] if index > 0 else None
    next_guide = GUIDES[index + 1] if index + 1 < len(GUIDES) else None
    previous_target = ROOT / "README.md" if previous_guide is None else ROOT / previous_guide.path / "README.md"
    current_guide = GUIDES[index]
    current_files = files_for(current_guide)
    current_markdown_files = [path for path in current_files if path.suffix == ".md"]
    next_target = current_markdown_files[0] if current_markdown_files else ROOT / next_guide.path / "README.md" if next_guide else ROOT / "README.md"
    return (
        relative_link(readme, previous_target),
        expected_home_link(readme),
        relative_link(readme, next_target),
    )


def first_file_link(readme: Path, guide: FolderGuide) -> str | None:
    files = files_for(guide)
    if not files:
        return None
    return relative_link(readme, files[0])


def mermaid_for(guide: FolderGuide) -> str:
    node_ids = [f"N{index}" for index, _ in enumerate(guide.map_nodes, start=1)]
    lines = ["flowchart LR"]
    for node_id, label in zip(node_ids, guide.map_nodes):
        safe_label = re.sub(r"[^A-Za-z0-9 /-]", "", label)
        lines.append(f"    {node_id}[{safe_label}]")
    for left, right in zip(node_ids, node_ids[1:]):
        lines.append(f"    {left} --> {right}")
    return "\n".join(lines)


def render_list(items: tuple[str, ...]) -> list[str]:
    return [f"- {item}" for item in items]


def purpose_for_file(guide: FolderGuide, path: Path) -> str:
    if path.suffix != ".md":
        return "Maintenance script"

    folder = guide.path
    stem = path.stem
    if folder == "case-studies":
        return "End-to-end architecture case study"
    if folder == "mocks":
        return "Timed mock interview prompt"
    if folder == "quizzes":
        return "Active recall quiz"
    if folder == "cheatsheets":
        return "Fast revision cheatsheet"
    if folder == "templates":
        return "Reusable practice template"
    if folder == "low-level-design/examples":
        return "Worked low-level design example"
    if "interview-patterns" in stem:
        return "Interview pattern review"
    if "selection-guide" in stem or "choice" in stem:
        return "Decision guide"
    if "overview" in stem or "basics" in stem:
        return "Foundational concept note"
    return "Concept note"


def custom_sections_for(guide: FolderGuide) -> list[str]:
    if guide.path == "case-studies":
        return [
            "## Case Study Audit Checklist",
            "",
            "Use this checklist after reading each case study. A case study is not strong enough until every row has a concrete answer.",
            "",
            "| Area | Question to answer |",
            "|---|---|",
            "| Requirements | What is the primary user workflow and what is explicitly out of scope? |",
            "| Capacity | Which estimate changes the architecture: QPS, storage, bandwidth, fanout, or external quota? |",
            "| API | Which operation needs idempotency, pagination, authorization, or asynchronous status? |",
            "| Data | What is the source of truth and which stores are derived? |",
            "| Cache | What stale data is acceptable and what invalidation path is required? |",
            "| Scaling | What is the first bottleneck at 10x load and what partition key reduces it? |",
            "| Reliability | What partial failure is most likely and how does the system degrade? |",
            "| Security | What abuse, privacy, or authorization failure would be unacceptable? |",
            "| Observability | Which user-facing metric and internal saturation metric should alert first? |",
            "| Tradeoff | What design choice did you make and what did it make worse? |",
            "",
        ]

    if guide.path == "diagrams":
        return [
            "## Diagram Review Checklist",
            "",
            "| Problem | Better fix |",
            "|---|---|",
            "| Too many generic boxes | Replace labels like service and database with ownership labels such as payment intent service, ledger, or idempotency store. |",
            "| Missing data ownership | Mark the source of truth and derived systems explicitly. |",
            "| No failure path | Add the queue, retry worker, fallback, or degradation path that matters most. |",
            "| Unclear scale story | Show partitioning, fanout, cache placement, or regional boundary only where it changes the design. |",
            "| Diagram contradicts text | Update the diagram or the explanation before practicing the answer. |",
            "",
        ]

    if guide.path == "tools":
        return [
            "## Validation Workflow",
            "",
            "Run these commands after content edits:",
            "",
            "```bash",
            "python tools/fix_markdown_formatting.py",
            "python tools/generate_repo_index.py",
            "python tools/check_links.py",
            "python tools/check_markdown_quality.py",
            "git diff --check",
            "```",
            "",
        ]

    return []


def render_readme(index: int, guide: FolderGuide) -> str:
    readme = ROOT / guide.path / "README.md"
    files = files_for(guide)
    start_link = first_file_link(readme, guide)
    previous, home, next_link = navigation_for(index, readme)

    lines: list[str] = [
        f"# {guide.title}",
        "",
        "## Overview",
        "",
        guide.overview,
        "",
        "## Why This Folder Matters",
        "",
        guide.why,
        "",
        "## Who Should Read This Section",
        "",
        guide.audience,
        "",
        "## What to Know Before Starting",
        "",
        guide.prerequisites,
        "",
        "## How to Study",
        "",
        *[f"{number}. {step}" for number, step in enumerate(guide.study_steps, start=1)],
        "",
        "## Interview Focus",
        "",
        *render_list(guide.interview_focus),
        "",
        "## Quality Bar",
        "",
        "A strong pass through this folder should satisfy these checks:",
        "",
        *render_list(guide.quality_bar),
        "",
        "## Practice Exercise",
        "",
        guide.practice,
        "",
        "## Mermaid Map",
        "",
        "```mermaid",
        mermaid_for(guide),
        "```",
        "",
        "## Recommended Reading Order",
        "",
    ]

    if files:
        for number, path in enumerate(files, start=1):
            lines.append(f"{number}. [{title_for_file(path)}]({relative_link(readme, path)})")
    else:
        lines.append("1. Use this README as the entry point for this support area.")

    lines.extend([
        "",
        "## Files",
        "",
        "| File | Purpose |",
        "|---|---|",
    ])

    if files:
        for path in files:
            title = title_for_file(path)
            purpose = purpose_for_file(guide, path)
            lines.append(f"| [{title}]({relative_link(readme, path)}) | {purpose} |")
    else:
        lines.append("| This folder README | Diagram guidance and review checklist |")

    lines.extend(["", *custom_sections_for(guide)])

    lines.extend([
        "## What You Should Know After Finishing",
        "",
        *render_list(guide.outcome),
        "",
        "## Back to Root",
        "",
        f"[Return to the root README]({home})",
        "",
    ])

    if start_link:
        lines.extend([
            "## Start Here",
            "",
            f"Begin with [{title_for_file(files[0])}]({start_link}).",
            "",
        ])

    lines.extend([
        "---",
        "## Navigation",
        "",
        f"[⬅ Previous]({previous}) | [🏠 Home]({home}) | [➡ Next]({next_link})",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    for index, guide in enumerate(GUIDES):
        readme = ROOT / guide.path / "README.md"
        readme.write_text(render_readme(index, guide), encoding="utf-8")
        print(f"Updated {readme.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
