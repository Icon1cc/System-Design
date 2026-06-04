# AI System Design

## Overview

Inference, feature stores, training platforms, RAG, vector search, chatbot systems, agents, evaluation, and AI observability.

## Why This Folder Matters

This folder turns broad system design knowledge into concrete decisions. Study it by connecting each topic to a user workflow, a source of truth, a scaling limit, a failure mode, and an operational signal.

## How to Study

1. Read the files in numeric order.
2. Explain each topic out loud without looking at the notes.
3. Draw the main data flow or decision flow.
4. Complete the mini exercise in each file.
5. Revisit the common mistakes before practicing case studies or mocks.

## Interview Focus

- Start from requirements before naming components.
- Name the source of truth and any derived state.
- Explain latency, consistency, durability, cost, and operational tradeoffs.
- Cover failure handling, security, and observability.
- Close with the first bottleneck and the metric that would reveal it.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Every AI design should separate data ingestion, model or retrieval serving, safety checks, evaluation, and observability.
- State quality metrics, latency and cost budget, data freshness, permissions, and rollback behavior.
- Treat model output as untrusted until validated by grounding, policy, or domain checks.

## Practice Exercise

Pick one file from this folder and summarize it in five minutes. Include intuition, mechanism, why it matters, one example, one interview tradeoff, one common mistake, and one follow-up question.

## Mermaid Map

```mermaid
flowchart LR
    Read[Read in order] --> Explain[Explain out loud]
    Explain --> Draw[Draw the flow]
    Draw --> Exercise[Do the mini exercise]
    Exercise --> Review[Review mistakes]
    Review --> Practice[Use in cases or mocks]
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

- [AI System Design Overview](01-ai-system-design-overview.md)
- [ML Inference System](02-ml-inference-system.md)
- [Feature Store System](03-feature-store-system.md)
- [Model Training Platform](04-model-training-platform.md)
- [RAG System Design](05-rag-system-design.md)
- [Vector Search System](06-vector-search-system.md)
- [LLM Chatbot System](07-llm-chatbot-system.md)
- [Agentic Workflow System](08-agentic-workflow-system.md)
- [LLM Evaluation Platform](09-llm-evaluation-platform.md)
- [AI Observability System](10-ai-observability-system.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../low-level-design/README.md) | [🏠 Home](../README.md) | [➡ Next](01-ai-system-design-overview.md)
