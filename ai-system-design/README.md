# AI System Design

## Overview

AI system overview, ML inference, feature stores, training platforms, RAG, vector search, LLM chatbots, agents, evaluation platforms, and AI observability.

## Why This Folder Matters

AI-backed systems add model quality, data freshness, safety, latency, cost, and evaluation concerns to normal distributed systems design.

## Who Should Read This Section

Use this section when designing ML inference, RAG, vector search, LLM chatbots, agents, or production AI platforms.

## What to Know Before Starting

Know HLD basics, databases, caching, messaging, observability, and security. Basic ML vocabulary helps.

## How to Study

1. Separate source data, derived features, model outputs, and audit logs.
2. Trace online inference and offline data pipelines separately.
3. Define evaluation, safety, cost, and latency targets before selecting models.

## Interview Focus

- Explain retrieval, inference, evaluation, observability, and safety.
- Discuss latency, cost, quality, drift, and privacy tradeoffs.
- Treat model output and tool calls as untrusted until validated.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- The quality metric is explicit.
- Permissions and safety checks are in the data path.
- The design tracks versions for models, prompts, embeddings, and data.

## Practice Exercise

Design a RAG assistant for private documents. Include ingestion, retrieval, ACL filtering, generation, evaluation, and monitoring.

## Mermaid Map

```mermaid
flowchart LR
    N1[Data]
    N2[Features]
    N3[Retrieval]
    N4[Model]
    N5[Evaluation]
    N6[Monitoring]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [AI System Design Overview](01-ai-system-design-overview.md)
2. [ML Inference System](02-ml-inference-system.md)
3. [Feature Store System](03-feature-store-system.md)
4. [Model Training Platform](04-model-training-platform.md)
5. [RAG System Design](05-rag-system-design.md)
6. [Vector Search System](06-vector-search-system.md)
7. [LLM Chatbot System](07-llm-chatbot-system.md)
8. [Agentic Workflow System](08-agentic-workflow-system.md)
9. [LLM Evaluation Platform](09-llm-evaluation-platform.md)
10. [AI Observability System](10-ai-observability-system.md)

## Files

| File | Purpose |
|---|---|
| [AI System Design Overview](01-ai-system-design-overview.md) | Foundational concept note |
| [ML Inference System](02-ml-inference-system.md) | Concept note |
| [Feature Store System](03-feature-store-system.md) | Concept note |
| [Model Training Platform](04-model-training-platform.md) | Concept note |
| [RAG System Design](05-rag-system-design.md) | Concept note |
| [Vector Search System](06-vector-search-system.md) | Concept note |
| [LLM Chatbot System](07-llm-chatbot-system.md) | Concept note |
| [Agentic Workflow System](08-agentic-workflow-system.md) | Concept note |
| [LLM Evaluation Platform](09-llm-evaluation-platform.md) | Concept note |
| [AI Observability System](10-ai-observability-system.md) | Concept note |

## What You Should Know After Finishing

- Design AI systems with production constraints.
- Discuss RAG, vector search, agents, and evaluation.
- Balance quality, latency, cost, and safety.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [AI System Design Overview](01-ai-system-design-overview.md).

---
## Navigation

[⬅ Previous](../low-level-design/examples/README.md) | [🏠 Home](../README.md) | [➡ Next](01-ai-system-design-overview.md)
