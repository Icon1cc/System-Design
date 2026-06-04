# Cloud Infrastructure

## Overview

Cloud basics, compute, containers, Kubernetes, load balancers, managed databases, object storage, message brokers, infrastructure as code, and cost optimization.

## Why This Folder Matters

Infrastructure turns designs into deployable systems. Good choices balance reliability, cost, operational maturity, and team control.

## Who Should Read This Section

Use this section when you need to map architecture boxes to real deployment building blocks.

## What to Know Before Starting

Understand service architecture, databases, messaging, reliability, and observability basics.

## How to Study

1. Map each architecture component to compute, storage, network, or managed service needs.
2. State what the team operates directly and what the platform manages.
3. Connect cost, reliability, scaling, and deployment constraints.

## Interview Focus

- Use infrastructure details only when they change the design.
- Explain load balancers, containers, managed databases, object storage, and message brokers.
- Discuss cost, deployment, and operational tradeoffs.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Every infrastructure choice has an ownership model.
- Cost and reliability are visible in the design.
- The deployment path supports monitoring and rollback.

## Practice Exercise

Map a URL shortener design to cloud primitives and state which parts are managed services.

## Mermaid Map

```mermaid
flowchart LR
    N1[Compute]
    N2[Network]
    N3[Storage]
    N4[Managed Services]
    N5[IaC]
    N6[Cost]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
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

| File | Purpose |
|---|---|
| [Cloud Basics](01-cloud-basics.md) | Foundational concept note |
| [Compute](02-compute.md) | Concept note |
| [Containers](03-containers.md) | Concept note |
| [Kubernetes Basics](04-kubernetes-basics.md) | Foundational concept note |
| [Load Balancers](05-load-balancers.md) | Concept note |
| [Managed Databases](06-managed-databases.md) | Concept note |
| [Object Storage](07-object-storage.md) | Concept note |
| [Message Brokers](08-message-brokers.md) | Concept note |
| [Infrastructure As Code](09-infrastructure-as-code.md) | Concept note |
| [Cloud Cost Optimization](10-cloud-cost-optimization.md) | Concept note |

## What You Should Know After Finishing

- Translate architecture into deployable infrastructure.
- Discuss managed service tradeoffs.
- Include cost and operations in HLD answers.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [Cloud Basics](01-cloud-basics.md).

---
## Navigation

[⬅ Previous](../performance/README.md) | [🏠 Home](../README.md) | [➡ Next](01-cloud-basics.md)
