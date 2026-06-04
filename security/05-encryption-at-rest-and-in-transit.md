# Encryption at REST and in Transit

## Intuition

Encryption at REST and in Transit is useful when you need to make a concrete design decision about trust boundaries, permissions, secrets, and abuse resistance. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a file-sharing workflow with private documents, public links, admins, and abuse reports. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Encryption at REST and in Transit focuses on the mechanism, guarantee, and operational tradeoff. REST-style APIs expose resources and standard HTTP methods. They are easy to consume when resources and status codes are modeled clearly. Security design protects identity, data, and operations. It should be part of requirements, not an end-of-interview add-on. Encryption protects data in transit or at rest. Key management and access control are as important as algorithms.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- In-transit: TLS 1.3 everywhere, no exceptions. mTLS for service-to-service in zero-trust environments.
- At-rest: AES-256-GCM is the standard. Key management is the hard part, not the cipher.
- Key hierarchy: Data Encryption Keys (DEK) encrypt data; Key Encryption Keys (KEK) encrypt DEKs; root keys in HSM or cloud KMS.
- Envelope encryption: generate a unique DEK per object/row, encrypt the DEK with the KEK. Rotating the KEK does not require re-encrypting all data.
- Hardware Security Modules (HSM): tamper-resistant key storage. Cloud equivalents: AWS CloudHSM, Google Cloud HSM, Azure Dedicated HSM.
- End-to-end encryption: only sender and recipient hold keys; server sees only ciphertext. Cost: server cannot moderate, search, or dedup.
- Common mistakes: hardcoding keys, storing keys next to encrypted data, rotating ciphers but not keys.

## Why It Matters

Security matters because authorization bugs, leaked secrets, weak boundaries, and abuse paths become architecture failures, not only implementation defects. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a file-sharing workflow with private documents, public links, admins, and abuse reports.
2. Identify where Encryption at REST and in Transit changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Threat model one API call, then define authentication, authorization, data exposure, audit logging, rate limits, and fail-closed behavior. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Encryption at REST and in Transit to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Encryption at REST and in Transit to a file-sharing workflow with private documents, public links, admins, and abuse reports. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> EncryptionatRESTandinTransit["Encryption at REST and in Transit"]
    EncryptionatRESTandinTransit --> Data[Data and state]
    EncryptionatRESTandinTransit --> Scale[Scale behavior]
    EncryptionatRESTandinTransit --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Name the trust boundary and protected data.
- Verify authorization at resource boundaries.
- Minimize secrets, privileges, retention, and blast radius.

## Applied Review Checklist

- Can you separate authentication from authorization?
- Can you identify trust boundaries and sensitive operations?
- Can you scope secrets, tokens, and audit logs?
- Can you explain fail-closed behavior and blast-radius limits?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](04-oauth-jwt-sessions.md) | [🏠 Home](../README.md) | [➡ Next](06-secrets-management.md)
