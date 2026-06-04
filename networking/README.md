# Networking

## Overview

Request flow, DNS, TCP, UDP, HTTP, TLS, WebSockets, gRPC, proxies, and CDNs.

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

## Beginner Progression

- Study networking as the path one request takes: DNS, connection, TLS, protocol, proxy, load balancer, and response.
- For each layer, ask what can timeout, retry, cache, or fail independently.
- Connect network choices to latency, reliability, security, and observability.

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

1. [Networking Basics](01-networking-basics.md)
2. [IP DNS TCP UDP](02-ip-dns-tcp-udp.md)
3. [HTTP HTTPS](03-http-https.md)
4. [HTTP/1 HTTP/2 HTTP/3](04-http1-http2-http3.md)
5. [TLS and SSL](05-tls-and-ssl.md)
6. [WebSockets](06-websockets.md)
7. [gRPC](07-grpc.md)
8. [REST vs GraphQL vs gRPC](08-rest-vs-graphql-vs-grpc.md)
9. [Proxies Forward and Reverse](09-proxies-forward-and-reverse.md)
10. [CDNs](10-cdns.md)

## Files

- [Networking Basics](01-networking-basics.md)
- [IP DNS TCP UDP](02-ip-dns-tcp-udp.md)
- [HTTP HTTPS](03-http-https.md)
- [HTTP/1 HTTP/2 HTTP/3](04-http1-http2-http3.md)
- [TLS and SSL](05-tls-and-ssl.md)
- [WebSockets](06-websockets.md)
- [gRPC](07-grpc.md)
- [REST vs GraphQL vs gRPC](08-rest-vs-graphql-vs-grpc.md)
- [Proxies Forward and Reverse](09-proxies-forward-and-reverse.md)
- [CDNs](10-cdns.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../fundamentals/README.md) | [🏠 Home](../README.md) | [➡ Next](01-networking-basics.md)
