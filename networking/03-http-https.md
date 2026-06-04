# HTTP HTTPS

## Intuition

HTTP HTTPS is useful when you need to make a concrete design decision about request flow, protocol behavior, and edge delivery. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace a web page load through DNS, TLS, proxies, APIs, and a CDN edge. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

HTTP HTTPS focuses on the mechanism, guarantee, and operational tradeoff. Networking is the substrate for every distributed design. A clean architecture still fails if timeouts, packet loss, DNS, or connection reuse are misunderstood. HTTP is an application protocol for request-response communication. Methods, headers, status codes, caching, and connection behavior all matter. HTTPS adds encryption and server authenticity through TLS. It protects traffic but adds handshake work that must be optimized with reuse.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- HTTP is request-response, stateless on the wire. Cookies, headers, and tokens add the appearance of state.
- HTTPS = HTTP over TLS. TLS adds 1-2 RTT to the handshake (0-RTT with TLS 1.3 resumption). Certificate validity, chain trust, and SNI all introduce failure modes.
- HTTP semantics matter: idempotent methods (GET, PUT, DELETE) are retry-safe; non-idempotent (POST, PATCH) require idempotency keys.
- Status codes carry intent: 4xx = client error (do not retry blindly), 5xx = server error (retry with backoff), 429 = rate limited (honor Retry-After).
- Caching headers (`Cache-Control`, `ETag`, `Last-Modified`) decide CDN and browser behavior. Misconfigured headers cause stale content or thundering herds.
- Mutual TLS (mTLS) adds client cert authentication; common in service meshes for zero-trust between services.

## Why It Matters

Networking choices shape every distributed system because DNS, TLS, connection reuse, packet loss, proxies, and CDNs directly affect availability and tail latency. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with a web page load through DNS, TLS, proxies, APIs, and a CDN edge.
2. Identify where HTTP HTTPS changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Trace a login, upload, or search request through DNS, TLS, edge routing, service hops, retries, and timeout behavior. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use HTTP HTTPS to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply HTTP HTTPS to a web page load through DNS, TLS, proxies, APIs, and a CDN edge. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: TCP connection
    Client->>Server: TLS handshake for HTTPS
    Client->>Server: HTTP request
    Server-->>Client: HTTP response
    Client->>Server: Optional next request on reused connection
```

## Staff-Level Review Lens

- Explain the request path hop by hop.
- Name the timeout, retry, and connection reuse behavior.
- Call out the security boundary and the user-visible latency metric.

## Applied Review Checklist

- Can you trace the request from client to service and back?
- Can you state where latency is added or reduced?
- Can you choose a protocol based on payload, streaming, and reliability needs?
- Can you explain timeout, retry, and connection behavior?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](02-ip-dns-tcp-udp.md) | [🏠 Home](../README.md) | [➡ Next](04-http1-http2-http3.md)
