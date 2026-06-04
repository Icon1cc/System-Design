# Security

## Overview

Authentication, authorization, OAuth, JWT, sessions, encryption, secrets, DDoS defense, API security, multitenancy, and interview patterns.

## Why This Folder Matters

Security is part of architecture. Trust boundaries, permissions, secrets, abuse controls, and audit logs must be designed before sensitive workflows launch.

## Who Should Read This Section

Use this section when a design handles identity, private data, money, tenancy, or public abuse surfaces.

## What to Know Before Starting

Understand APIs, databases, and basic networking.

## How to Study

1. Identify trust boundaries and sensitive actions before choosing mechanisms.
2. Separate authentication from authorization.
3. Trace credential handling, encryption, audit, and abuse controls.

## Interview Focus

- Discuss authn, authz, encryption, secrets, rate limits, and audit events.
- Explain fail-closed behavior for sensitive operations.
- Cover tenant isolation and abuse prevention when relevant.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Every sensitive operation has authorization and audit behavior.
- Secrets and tokens are scoped, rotated, and protected.
- The design limits blast radius under compromise.

## Practice Exercise

Threat model a file-sharing service. Include public links, private documents, admin access, and abuse reports.

## Mermaid Map

```mermaid
flowchart LR
    N1[Identity]
    N2[Authorization]
    N3[Secrets]
    N4[Encryption]
    N5[Abuse]
    N6[Audit]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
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

| File | Purpose |
|---|---|
| [Security Basics](01-security-basics.md) | Foundational concept note |
| [Authentication](02-authentication.md) | Concept note |
| [Authorization](03-authorization.md) | Concept note |
| [OAuth JWT Sessions](04-oauth-jwt-sessions.md) | Concept note |
| [Encryption at REST and in Transit](05-encryption-at-rest-and-in-transit.md) | Concept note |
| [Secrets Management](06-secrets-management.md) | Concept note |
| [DDoS Protection](07-ddos-protection.md) | Concept note |
| [API Security](08-api-security.md) | Concept note |
| [Multi Tenant Security](09-multi-tenant-security.md) | Concept note |
| [Security Interview Patterns](10-security-interview-patterns.md) | Interview pattern review |

## What You Should Know After Finishing

- Treat security as a design constraint.
- Explain trust boundaries clearly.
- Add practical protection to case studies.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [Security Basics](01-security-basics.md).

---
## Navigation

[⬅ Previous](../observability/README.md) | [🏠 Home](../README.md) | [➡ Next](01-security-basics.md)
