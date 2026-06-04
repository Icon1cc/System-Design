# Cloud Infrastructure

## Overview

Cloud basics, compute, containers, Kubernetes, load balancers, managed databases, object storage, brokers, IaC, and cost.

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

- Tie the topic to a concrete workflow before memorizing terms.
- Explain ownership, tradeoff, failure behavior, and operational signal.
- Use the mini exercises and common mistakes to pressure-test understanding.

## Practice Exercise

Pick one file from this folder and summarize it in five minutes. Include intuition, mechanism, why it matters, one example, one interview tradeoff, one common mistake, and one follow-up question.

## Senior Review Lens

- Use cloud primitives to express reliability, scale, security, and cost boundaries.
- Discuss deployment, rollout, autoscaling, data residency, managed-service limits, and egress cost.
- A senior answer explains operational ownership, not only which managed service to pick.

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

1. [Cloud Basics](01-cloud-basics.md)
2. [Compute](02-compute.md)
3. [Containers](03-containers.md)
4. [Kubernetes Basics](04-kubernetes-basics.md)
5. [Load Balancers](05-load-balancers.md)
6. [Managed Databases](06-managed-databases.md)
7. [Object Storage](07-object-storage.md)
8. [Message Brokers](08-message-brokers.md)
9. [Infrastructure As Code](09-infrastructure-as-code.md)
10. [Cloud Cost Optimization](10-cloud-cost-optimization.md)

## Files

- [Cloud Basics](01-cloud-basics.md)
- [Compute](02-compute.md)
- [Containers](03-containers.md)
- [Kubernetes Basics](04-kubernetes-basics.md)
- [Load Balancers](05-load-balancers.md)
- [Managed Databases](06-managed-databases.md)
- [Object Storage](07-object-storage.md)
- [Message Brokers](08-message-brokers.md)
- [Infrastructure As Code](09-infrastructure-as-code.md)
- [Cloud Cost Optimization](10-cloud-cost-optimization.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../performance/README.md) | [🏠 Home](../README.md) | [➡ Next](01-cloud-basics.md)
