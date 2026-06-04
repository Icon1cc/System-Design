# Diagram Index

## Purpose

This repository uses Mermaid diagrams to make architecture visible. Diagrams are not decoration; they are a way to explain data flow, ownership, latency, scaling, and failure boundaries.

## Diagram Topics Covered

- client-server architecture: see the matching learning file or case study in the reading path.
- DNS resolution: see the matching learning file or case study in the reading path.
- HTTP lifecycle: see the matching learning file or case study in the reading path.
- CDN flow: see the matching learning file or case study in the reading path.
- load balancer flow: see the matching learning file or case study in the reading path.
- database replication: see the matching learning file or case study in the reading path.
- sharding: see the matching learning file or case study in the reading path.
- cache-aside: see the matching learning file or case study in the reading path.
- distributed cache: see the matching learning file or case study in the reading path.
- message queue: see the matching learning file or case study in the reading path.
- pub-sub: see the matching learning file or case study in the reading path.
- Kafka-style stream: see the matching learning file or case study in the reading path.
- microservices: see the matching learning file or case study in the reading path.
- service discovery: see the matching learning file or case study in the reading path.
- rate limiter: see the matching learning file or case study in the reading path.
- URL shortener: see the matching learning file or case study in the reading path.
- news feed: see the matching learning file or case study in the reading path.
- video streaming: see the matching learning file or case study in the reading path.
- search system: see the matching learning file or case study in the reading path.
- chat system: see the matching learning file or case study in the reading path.
- ride-sharing: see the matching learning file or case study in the reading path.
- payment system: see the matching learning file or case study in the reading path.
- RAG system: see the matching learning file or case study in the reading path.
- LLM agent platform: see the matching learning file or case study in the reading path.

## How to Read a Diagram

1. Start with the user or producer.
2. Follow the request or event through each component.
3. Name the source of truth.
4. Identify synchronous and asynchronous boundaries.
5. Ask what happens when each arrow or node fails.

## Example Architecture Diagram

```mermaid
flowchart LR
    User[User] --> Edge[Edge or gateway]
    Edge --> Service[Service]
    Service --> Cache[(Cache)]
    Service --> Database[(Database)]
    Service --> Events[(Events)]
    Events --> Workers[Workers]
```

## Mini Exercise

Choose any case study and redraw the architecture from memory. Then compare it to the original and explain one tradeoff you forgot.

---
## Navigation

[⬅ Previous](../templates/10-architecture-decision-record-template.md) | [🏠 Home](../README.md) | [➡ Next](../README.md)
