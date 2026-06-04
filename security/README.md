# Security

## Overview

Authentication, authorization, sessions, tokens, encryption, secrets, DDoS defense, API security, and tenancy.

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

1. [Security Basics](01-security-basics.md)
2. [Authentication](02-authentication.md)
3. [Authorization](03-authorization.md)
4. [OAuth JWT Sessions](04-oauth-jwt-sessions.md)
5. [Encryption at REST and in Transit](05-encryption-at-rest-and-in-transit.md)
6. [Secrets Management](06-secrets-management.md)
7. [DDoS Protection](07-ddos-protection.md)
8. [API Security](08-api-security.md)
9. [Multi Tenant Security](09-multi-tenant-security.md)
10. [Security Interview Patterns](10-security-interview-patterns.md)

## Files

- [Security Basics](01-security-basics.md)
- [Authentication](02-authentication.md)
- [Authorization](03-authorization.md)
- [OAuth JWT Sessions](04-oauth-jwt-sessions.md)
- [Encryption at REST and in Transit](05-encryption-at-rest-and-in-transit.md)
- [Secrets Management](06-secrets-management.md)
- [DDoS Protection](07-ddos-protection.md)
- [API Security](08-api-security.md)
- [Multi Tenant Security](09-multi-tenant-security.md)
- [Security Interview Patterns](10-security-interview-patterns.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../observability/README.md) | [🏠 Home](../README.md) | [➡ Next](01-security-basics.md)
