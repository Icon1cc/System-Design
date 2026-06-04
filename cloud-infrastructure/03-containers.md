# Containers

## Intuition

Containers is useful when you need to make a concrete design decision about deployable infrastructure, managed services, cost, and operations. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a URL shortener mapped to compute, load balancers, databases, object storage, and queues. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Containers focuses on the mechanism, guarantee, and operational tradeoff. Cloud infrastructure provides managed building blocks, but teams still own architecture, configuration, cost, and failure behavior.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Container = process + filesystem snapshot + metadata. Shares the host kernel; lighter than a VM.
- Image layers: each Dockerfile instruction adds a layer; layers are cached and shared. Minimize layers and layer size for fast pulls.
- Container registries: ECR, GCR, Docker Hub, GitHub Container Registry. Tag by version and immutable digest, not just `latest`.
- Security: run as non-root, read-only filesystem where possible, scan images for CVEs (Trivy, Snyk), sign images (cosign).
- Resource limits: always set CPU and memory requests/limits. Without limits, a runaway container starves neighbors.
- Networking: bridge (default, same host), overlay (multi-host), host (raw performance). Service mesh adds mTLS and observability.
- OCI standard: Docker image format is an OCI spec; tooling (containerd, runc, Podman) is interoperable.

## Why It Matters

Cloud infrastructure matters because service limits, regions, IAM, networking, managed databases, and cost shape what the architecture can actually operate. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a URL shortener mapped to compute, load balancers, databases, object storage, and queues.
2. Identify where Containers changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Deploy a service on paper, then name compute, network boundary, storage, autoscaling signal, rollout plan, and failure domain. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Containers to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Containers to a URL shortener mapped to compute, load balancers, databases, object storage, and queues. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> Containers["Containers"]
    Containers --> Data[Data and state]
    Containers --> Scale[Scale behavior]
    Containers --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Name region, zone, network, IAM, and service limits.
- Define rollout, rollback, autoscaling, and cost guardrails.
- Watch capacity, saturation, error budgets, and spend.

## Applied Review Checklist

- Can you map every architecture box to an infrastructure primitive?
- Can you state what the team operates and what is managed?
- Can you connect cost, scaling, reliability, and deployment behavior?
- Can you include rollback, monitoring, and infrastructure ownership?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](02-compute.md) | [🏠 Home](../README.md) | [➡ Next](04-kubernetes-basics.md)
