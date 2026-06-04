# System Design Glossary

This glossary defines core system design terms in plain language. Definitions are grouped by topic so you can review weak areas quickly.

## Fundamentals

- **System:** A set of components that work together to deliver a user-visible outcome. Define its boundary before discussing internals.
- **Architecture:** The structure of components, data ownership, communication, failure handling, and operational responsibilities in a system.
- **Component:** A bounded part of a system with a clear responsibility, interface, owner, and failure behavior.
- **Interface:** A contract between components or users. Good interfaces define inputs, outputs, errors, versioning, and ownership.
- **Requirement:** A product or system behavior the design must satisfy. Requirements should be testable and scoped.
- **Constraint:** A limit the design must respect, such as latency, cost, compliance, team ownership, or an existing dependency.
- **Tradeoff:** A decision that improves one property while making another worse. Strong designs name the accepted downside.
- **Latency:** The time a user or caller waits for one operation to complete. Tail latency is often more important than average latency.
- **Throughput:** The amount of work a system completes per unit of time, such as requests, messages, jobs, or bytes.
- **Bandwidth:** The rate of data transfer across a network or storage path. It often dominates media, backup, and replication systems.
- **Availability:** The fraction of time a system can serve requests successfully. It depends on redundancy, dependencies, and failure handling.
- **Reliability:** The ability to keep the user promise over time, including during partial failure and recovery.
- **Scalability:** The ability to handle growth in users, requests, data, fanout, or geography without redesigning every boundary.
- **State:** Information the system must remember. State needs an owner, consistency rule, retention policy, and recovery path.
- **Statelessness:** A service property where request handling does not depend on local durable state, making horizontal scaling and replacement easier.

## Networking

- **IP address:** A network address used to route packets to a host or interface.
- **DNS:** The naming system that maps hostnames to addresses and other records. DNS affects availability, latency, caching, and failover.
- **TCP:** A reliable ordered transport protocol with connection setup, congestion control, retransmission, and flow control.
- **UDP:** A connectionless transport protocol with low overhead and no built-in delivery or ordering guarantee.
- **Packet:** A unit of data sent across a network. Packet loss, reordering, and fragmentation influence latency and reliability.
- **Port:** A number that identifies a process or service endpoint on a host.
- **HTTP:** An application protocol for request-response APIs and web delivery. Methods, status codes, headers, caching, and connection behavior matter.
- **HTTPS:** HTTP over TLS. It provides encryption and server authenticity while adding certificate and handshake considerations.
- **TLS:** A protocol that provides encrypted transport and peer authentication. Designs must consider certificates, termination, and key rotation.
- **Proxy:** An intermediary that forwards traffic on behalf of clients or services, often adding routing, caching, filtering, or policy enforcement.
- **Reverse proxy:** A proxy in front of services that handles routing, TLS termination, load balancing, caching, or request policy.
- **CDN:** A distributed edge network that serves cacheable content close to users to reduce latency and origin load.
- **WebSocket:** A long-lived bidirectional connection used for realtime updates. It requires connection management, heartbeats, and reconnect behavior.
- **gRPC:** A high-performance RPC framework using typed contracts and HTTP/2. It is common for internal service communication.
- **Load balancer:** A component that distributes requests across backends while considering health, routing policy, and capacity.

## Databases

- **Relation:** A table-like structure in a relational database with rows, columns, constraints, and queryable relationships.
- **Row:** One record in a table. Row shape, size, and update frequency influence indexing and storage behavior.
- **Column:** A named field in a row. Column type and cardinality affect validation, indexing, and query cost.
- **Index:** A data structure that speeds reads for specific access patterns while adding write cost and storage overhead.
- **Primary key:** The main identifier for a record. It should support the dominant lookup path and avoid hot partitions when distributed.
- **Foreign key:** A relationship constraint that keeps references between tables valid, usually at the cost of coordination on writes.
- **Transaction:** A group of operations that commit or roll back together to protect an invariant.
- **ACID:** Database guarantees for atomicity, consistency, isolation, and durability. They protect correctness but may add coordination cost.
- **Isolation:** The rule for how concurrent transactions observe each other. Weak isolation can expose anomalies.
- **Replication:** Maintaining copies of data across nodes or regions for availability, latency, or durability.
- **Shard:** A horizontal slice of data assigned to a subset of nodes. The shard key controls distribution and query locality.
- **Partition:** A division of data or workload. In databases it often means physical or logical slices by key or range.
- **Consistency:** The guarantee about what reads observe after writes. Stronger consistency usually costs latency or availability.
- **NoSQL:** A broad family of non-relational stores optimized for specific access patterns such as key-value, document, graph, or wide-column workloads.
- **Search index:** A derived structure optimized for text or ranking queries. It needs freshness policy, rebuild path, and source-of-truth linkage.

## Caching

- **Cache:** A faster derived copy of data used to reduce latency or load. It needs explicit freshness and invalidation behavior.
- **TTL:** Time to live, the duration cached or temporary data remains valid before refresh or expiration.
- **Cache hit:** A request served from cache. High hit rate helps only if cached data is correct enough for the workflow.
- **Cache miss:** A request not found in cache, requiring fallback to the origin or recomputation.
- **Invalidation:** The process of removing or updating cached data when the source of truth changes.
- **Eviction:** Removing entries from a cache because of capacity, TTL, policy, or pressure.
- **LRU:** Least recently used eviction, which removes entries that have not been accessed recently.
- **Write-through:** A cache pattern where writes update cache and backing store synchronously.
- **Write-back:** A cache pattern where writes hit cache first and the backing store updates later, improving latency but increasing data-loss risk.
- **Cache-aside:** A pattern where the application reads from cache, falls back to the source of truth on miss, then populates the cache.
- **Distributed cache:** A cache spread across nodes. It needs partitioning, replication, hot-key handling, and failure policy.
- **Hot key:** A key that receives disproportionate traffic and can overload a shard, cache node, or partition.
- **Stale data:** Data that lags behind the source of truth. Designs must state whether the stale value is acceptable to users.

## Scalability

- **Horizontal scaling:** Adding more machines or instances to increase capacity, usually requiring stateless services or partitioned state.
- **Vertical scaling:** Increasing resources on one machine. It is simple but has hardware, cost, and failure-domain limits.
- **Autoscaling:** Automatically adjusting capacity based on signals such as CPU, queue depth, request rate, or latency.
- **Bottleneck:** The resource or dependency that limits throughput, latency, or correctness first.
- **Backpressure:** A control mechanism that slows or rejects producers when consumers or dependencies cannot keep up.
- **Capacity planning:** Estimating traffic, storage, bandwidth, fanout, and growth to choose architecture limits deliberately.
- **Peak traffic:** Traffic during bursts or high-demand windows. Peak usually drives capacity more than daily averages.
- **Fanout:** One action producing many downstream reads, writes, messages, or notifications.
- **Hot partition:** A partition receiving uneven load because of key distribution, celebrity users, regional spikes, or skewed workloads.
- **Read replica:** A copy used to serve reads. It reduces primary load but can be stale.
- **Write amplification:** Extra writes caused by indexes, replication, denormalization, fanout, or derived stores.
- **Queue depth:** The amount of queued work waiting to be processed. It is a key signal for lag and saturation.
- **Saturation:** A resource nearing or reaching its useful limit, such as CPU, memory, disk I/O, connections, or worker capacity.

## Distributed Systems

- **Consensus:** A protocol that lets nodes agree on a value despite failures. Use it only when agreement is required.
- **Leader election:** A process for choosing one node to coordinate writes or decisions. Designs must handle leader loss and split-brain risk.
- **Quorum:** The minimum number of nodes required to accept or read a value, balancing consistency and availability.
- **Partition tolerance:** The ability to continue behaving predictably when network partitions split nodes or regions.
- **Eventual consistency:** A model where replicas may diverge temporarily but converge if updates stop and repair succeeds.
- **Clock skew:** Difference between machine clocks. It can break ordering, expiry, leases, and time-based conflict resolution.
- **Vector clock:** A versioning structure that tracks causality across nodes and helps detect concurrent updates.
- **Distributed lock:** A coordination mechanism that grants exclusive access across nodes. It requires leases, fencing, and failure handling.
- **Saga:** A sequence of local transactions with compensating actions for distributed workflows.
- **Two-phase commit:** A distributed transaction protocol that coordinates commit across participants but can block under failures.
- **Idempotency:** A property where repeating an operation has the same effect as doing it once, usually enforced with keys and persisted outcomes.
- **Service discovery:** A mechanism for finding healthy service instances and routing to them.
- **Configuration:** Runtime settings that influence system behavior. Config needs ownership, validation, rollout, and rollback.

## Messaging

- **Queue:** A messaging structure where producers add work and consumers process it, usually with delivery and retry semantics.
- **Topic:** A named stream or channel for publishing events to one or more consumer groups.
- **Publisher:** A producer that emits messages or events to a broker, queue, topic, or stream.
- **Subscriber:** A consumer or consumer group that receives messages from a topic or stream.
- **Consumer group:** A set of consumers sharing work from a topic or stream partition set.
- **Offset:** A position in a stream used to track what a consumer has processed.
- **At-least-once:** A delivery guarantee where messages are not lost but may be delivered more than once.
- **At-most-once:** A delivery guarantee where duplicates are avoided by risking message loss.
- **Exactly-once:** A processing outcome that avoids duplicates and loss within specific system boundaries, usually through transactions or idempotency.
- **Dead-letter queue:** A destination for messages that cannot be processed after retries, used for inspection and recovery.
- **Stream:** An ordered append-only sequence of events with retention and replay behavior.
- **Broker:** A system that stores and delivers messages between producers and consumers.
- **Replay:** Reprocessing past events from a retained log to rebuild state or recover from bugs.

## Storage

- **Object storage:** Storage for immutable or large blobs addressed by keys, often used for media, backups, and data lakes.
- **File storage:** Hierarchical storage exposed as files and directories, useful when applications need filesystem semantics.
- **Block storage:** Low-level volumes exposed as blocks, commonly used by databases or virtual machines.
- **Blob:** A binary large object such as an image, document, video segment, or archive.
- **Content address:** An identifier derived from content, often a hash, enabling deduplication and integrity checks.
- **Checksum:** A computed value used to detect corruption or verify content integrity.
- **Durability:** The likelihood that acknowledged data is not lost over time.
- **Replication factor:** The number of copies kept for data durability or availability.
- **Cold storage:** Low-cost storage tier optimized for infrequently accessed data, usually with higher retrieval latency.
- **Log storage:** Append-oriented storage for events, audit records, metrics, or operational logs.
- **Metadata:** Data describing other data, such as ownership, size, timestamps, permissions, and object location.
- **Compaction:** A process that rewrites or summarizes stored data to reduce size or improve read efficiency.
- **Tiering:** Moving data across storage classes based on age, access frequency, cost, or retention needs.

## Reliability

- **SLO:** A service-level objective that defines the reliability target users should experience.
- **SLI:** A service-level indicator that measures a reliability property such as success rate, latency, or freshness.
- **SLA:** A contractual service-level agreement with business or legal consequences when missed.
- **Error budget:** The allowed amount of unreliability within an SLO period. It guides release and reliability tradeoffs.
- **Fault tolerance:** The ability to keep serving despite component failures.
- **Retry:** A repeated attempt after failure. Retries must be bounded and paired with idempotency and backoff.
- **Timeout:** A limit on how long to wait for a dependency before failing, retrying, or degrading.
- **Circuit breaker:** A mechanism that stops calls to an unhealthy dependency to prevent cascading failure.
- **Failover:** Switching traffic or responsibility to a backup component, node, region, or provider.
- **Redundancy:** Extra capacity or copies used to survive failures.
- **Graceful degradation:** Reducing optional functionality while preserving the core user promise.
- **Disaster recovery:** The plan for restoring service after major failure, usually defined by recovery time and recovery point objectives.
- **Incident:** A production event that harms or risks user experience, reliability, security, or data integrity.

## Observability

- **Log:** A timestamped event record used for debugging, audit, or operational context.
- **Metric:** A numeric time series used to track behavior, saturation, user impact, or reliability.
- **Trace:** A record of one request or workflow across services and dependencies.
- **Span:** One timed operation within a distributed trace.
- **Alert:** A notification that requires action, usually tied to user impact or exhausted error budget.
- **Dashboard:** A visual collection of metrics or logs used to understand system state and debug incidents.
- **Cardinality:** The number of distinct values for a label or dimension. High cardinality can overload observability systems.
- **p95:** The latency value below which 95 percent of requests complete. It exposes slower user experiences than averages.
- **p99:** The latency value below which 99 percent of requests complete. It is important for fanout-heavy and high-scale systems.
- **Correlation ID:** An identifier propagated across services to connect logs, traces, and events for one workflow.
- **Sampling:** Recording a subset of events or traces to control cost while preserving useful visibility.
- **Runbook:** A concise operational guide for diagnosing and mitigating a known failure mode.
- **Synthetic check:** An automated probe that simulates user behavior to detect regressions or outages.

## Security

- **Authentication:** Verifying who the caller is.
- **Authorization:** Deciding what an authenticated caller may access or change.
- **Encryption:** Transforming data so unauthorized parties cannot read it, whether in transit or at rest.
- **Secret:** A credential such as an API key, password, token, or certificate that must be protected and rotated.
- **OAuth:** A delegated authorization framework for granting scoped access without sharing user credentials.
- **JWT:** A signed token format often used to carry claims. Designs must handle expiry, revocation, audience, and key rotation.
- **Session:** Server-side or token-backed state that represents a user login or interaction period.
- **DDoS:** A distributed denial-of-service attack that exhausts capacity or dependencies with traffic.
- **Rate limit:** A policy that restricts request volume by user, token, IP, tenant, endpoint, or risk score.
- **Least privilege:** Granting only the permissions needed for a component or user to perform its job.
- **Audit log:** An append-only record of sensitive actions used for investigation, compliance, and accountability.
- **Multi-tenancy:** Serving multiple customers or groups from shared infrastructure while preserving isolation and fairness.
- **Threat model:** A structured review of assets, attackers, trust boundaries, abuse paths, and mitigations.

## HLD

- **Functional requirement:** A behavior the system must provide, such as upload, search, checkout, or message send.
- **Non-functional requirement:** A quality target such as latency, availability, durability, privacy, cost, or compliance.
- **Capacity estimate:** A rough calculation that turns product usage into QPS, storage, bandwidth, fanout, or worker demand.
- **API contract:** The external or internal interface for a workflow, including request shape, response shape, errors, auth, and versioning.
- **Data model:** The entities, relationships, identifiers, indexes, and invariants the system uses to store and retrieve state.
- **Component:** A bounded part of a system with a clear responsibility, interface, owner, and failure behavior.
- **Data flow:** The movement of data through APIs, services, stores, caches, queues, and derived systems.
- **Bottleneck:** The resource or dependency that limits throughput, latency, or correctness first.
- **Tradeoff:** A decision that improves one property while making another worse. Strong designs name the accepted downside.
- **Failure mode:** A specific way the system can break, degrade, duplicate work, lose freshness, or expose unsafe behavior.
- **Source of truth:** The durable owner of correct state. Derived caches, indexes, and analytics should be rebuildable from it.
- **Read path:** The sequence of components used to serve a read request.
- **Write path:** The sequence of components used to validate, persist, replicate, and publish a write.

## LLD

- **Class:** A type that combines state and behavior in an object-oriented design.
- **Object:** A runtime instance of a class with identity, state, and behavior.
- **Interface:** A contract between components or users. Good interfaces define inputs, outputs, errors, versioning, and ownership.
- **Inheritance:** A reuse mechanism where a subtype receives behavior from a parent type. Prefer it only when the relationship is truly substitutable.
- **Composition:** Building behavior by combining objects. It usually keeps boundaries more flexible than inheritance.
- **SOLID:** A set of object-oriented design principles for focused responsibilities, substitution, interface boundaries, and dependency inversion.
- **Strategy pattern:** A design pattern that swaps algorithms behind a shared interface.
- **Factory pattern:** A design pattern that centralizes object creation when construction choices vary.
- **Repository:** An abstraction for loading and saving domain objects without exposing persistence details to business logic.
- **Aggregate:** A consistency boundary in domain modeling where one root controls changes to related entities.
- **Sequence diagram:** A time-ordered diagram of interactions between actors, services, or objects.
- **Class diagram:** A diagram that shows classes, relationships, dependencies, and sometimes key fields or methods.
- **Concurrency:** Multiple operations executing at overlapping times. Designs must handle races, locks, ordering, and idempotency.

## Cloud

- **Compute:** CPU and memory capacity used to run application code, workers, containers, virtual machines, or functions.
- **Container:** A packaged process environment with its dependencies, commonly used for repeatable deployment.
- **Kubernetes:** An orchestration platform for deploying, scaling, and operating containers.
- **Region:** A geographic cloud location made of multiple availability zones.
- **Availability zone:** An isolated data-center zone within a region, used to reduce correlated failure.
- **Managed database:** A provider-operated database service that handles much of provisioning, replication, backups, and patching.
- **Object store:** A managed object storage service for blobs, media, backups, logs, and data lake files.
- **Message broker:** A managed or self-hosted messaging system for queues, topics, streams, and event delivery.
- **Infrastructure as code:** Managing infrastructure with versioned declarative files and reviewable changes.
- **Autoscaler:** A system that adjusts infrastructure capacity from signals such as load, queue depth, or schedule.
- **IAM:** Identity and access management for users, services, roles, policies, and resource permissions.
- **VPC:** A virtual private cloud network boundary for routing, subnets, firewalls, and service isolation.
- **Cost optimization:** Controlling spend by matching capacity, storage tier, service choice, retention, and utilization to real demand.

## AI System Design

- **Inference:** Running a trained model to produce predictions, rankings, classifications, or generated output.
- **Training:** Building or updating a model from data, labels, objectives, and evaluation feedback.
- **Embedding:** A vector representation of text, images, or other data used for similarity search and retrieval.
- **Vector database:** A store optimized for nearest-neighbor search over embeddings, usually paired with metadata filtering.
- **Retriever:** A component that selects candidate context or items for a model or ranking step.
- **Reranker:** A component that reorders retrieved candidates with a more precise model or scoring function.
- **Prompt:** The instruction and context sent to a generative model.
- **Context window:** The amount of input and output tokens a model can consider in one request.
- **Evaluation:** Measuring model or AI-system behavior against quality, safety, latency, and cost targets.
- **Hallucination:** A model output that is unsupported, false, or inconsistent with the available evidence.
- **Agent:** A model-driven workflow that plans, uses tools, tracks state, and may take multi-step actions.
- **Tool calling:** A model or orchestrator invoking external functions, APIs, or systems under policy and permission controls.
- **Feature store:** A system for producing, storing, and serving ML features consistently for training and inference.

## Interview Terms

- **Clarification:** The act of narrowing prompt ambiguity by asking about users, workflows, scope, constraints, and success criteria.
- **Scope:** The boundary of what the interview answer includes and excludes.
- **Assumption:** A stated condition used to move forward when the prompt lacks detail.
- **Deep dive:** A focused exploration of one risky part of the design, such as storage, fanout, consistency, or failure handling.
- **Follow-up:** An interviewer prompt that changes scale, requirements, constraints, or failure conditions.
- **Rubric:** A scoring framework for evaluating completeness, correctness, communication, and seniority signals.
- **Red flag:** A behavior or design gap that signals weak system design judgment.
- **Senior signal:** A sign of mature judgment, such as naming tradeoffs, failure behavior, ownership, operations, and rollout risk.
- **Back-of-the-envelope:** A rough estimate used to decide architecture direction, not a precision exercise.
- **Tradeoff discussion:** A conversation that states the chosen option, rejected option, accepted cost, and revisit trigger.
- **Architecture diagram:** A visual model of components, data stores, communication paths, ownership, and failure boundaries.
- **Revision:** A focused review pass to strengthen weak topics, missed follow-ups, and repeated mistakes.
- **Mock interview:** A timed practice session that simulates interview constraints and uses a rubric for feedback.

## Glossary Study Diagram

```mermaid
flowchart LR
    Term[Term] --> Meaning[Meaning]
    Meaning --> Tradeoff[Tradeoff]
    Tradeoff --> Example[Example]
    Example --> Interview[Interview usage]
```

---
## Navigation

[⬅ Previous](mocks/README.md) | [🏠 Home](README.md) | [➡ Next](REPO_INDEX.md)
