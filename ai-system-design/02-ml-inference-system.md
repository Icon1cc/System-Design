# ML Inference System

## Intuition

ML Inference System is useful when you need to make a concrete design decision about model-backed products, retrieval, evaluation, safety, and cost. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a private-document RAG assistant with ingestion, ACL filtering, retrieval, generation, and evaluation. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

ML Inference System focuses on the mechanism, guarantee, and operational tradeoff. System design maps product goals to technical choices. The output is not only a diagram; it is a set of decisions about data ownership, communication, scale, reliability, and operations. Inference systems serve model predictions under latency, cost, and availability constraints. Batching and caching can help but affect freshness.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Latency vs throughput tradeoff: online inference (sub-100ms, one request) vs batch inference (high throughput, async, many requests).
- Model serving: TorchServe, TensorFlow Serving, Triton Inference Server, vLLM (LLMs), custom FastAPI. Choose for model type and batching needs.
- Dynamic batching: collect multiple in-flight requests, batch them, run one forward pass. Improves GPU utilization.
- Hardware: GPU for neural nets, CPU for tree models, TPU for large-scale transformer training. Rightsize to model type.
- Model versioning: A/B routing by model version, shadow mode (new model runs in parallel, results not served), canary.
- Caching inference results: for deterministic or slow-changing models (embeddings, recommendations). TTL matched to model update frequency.
- Operational signals: p99 inference latency, GPU utilization, error rate, model version distribution across traffic.
- **Quantization**: 8-bit and 4-bit weight quantization (GPTQ, AWQ, bitsandbytes) cut GPU memory by 2-4x with small quality loss; enables 70B-class models on a single A100. Quantize-aware training preserves more quality than post-training quantization.
- **KV cache reuse**: for LLMs, the KV cache (attention key/value tensors) is the single largest memory consumer at long contexts. Prefix cache (vLLM, TensorRT-LLM PagedAttention) shares KV across requests with the same system prompt - massive throughput win.

## Why It Matters

AI system design matters because model quality, data freshness, permissions, evaluation, and cost failures can all break the user promise. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a private-document RAG assistant with ingestion, ACL filtering, retrieval, generation, and evaluation.
2. Identify where ML Inference System changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Trace an AI answer from input through retrieval, model call, tool use, safety checks, evaluation, logging, and feedback. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use ML Inference System to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply ML Inference System to a private-document RAG assistant with ingestion, ACL filtering, retrieval, generation, and evaluation. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> MLInferenceSystem["ML Inference System"]
    MLInferenceSystem --> Data[Data and state]
    MLInferenceSystem --> Scale[Scale behavior]
    MLInferenceSystem --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Name the quality metric and safety boundary.
- Separate source data, derived features, model outputs, and audit logs.
- Watch latency, cost, drift, hallucination, permissions, and evaluation regressions.

## AI Production Review Lens

- Define quality metrics before selecting models: task success, retrieval recall, groundedness, safety, latency, and cost.
- Version prompts, embeddings, models, features, and evaluation datasets so regressions can be isolated.
- Treat model outputs and tool calls as untrusted until policy, permission, and domain checks pass.
- Track drift, stale data, hallucination reports, fallback rate, and spend per successful task.

## Applied Review Checklist

- Can you separate source data, derived features, prompts, outputs, and audit logs?
- Can you define quality, latency, cost, safety, and freshness metrics?
- Can you enforce permissions before model output reaches the user?
- Can you version models, prompts, embeddings, and evaluation datasets?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](01-ai-system-design-overview.md) | [🏠 Home](../README.md) | [➡ Next](03-feature-store-system.md)
