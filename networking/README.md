# Networking

## Overview

Request flow, DNS, IP, TCP, UDP, HTTP, TLS, WebSockets, gRPC, proxies, and CDNs.

## Why This Folder Matters

Most system design interviews start with a user request. Networking knowledge lets you explain where latency, connection reuse, encryption, routing, and edge caching affect that request.

## Who Should Read This Section

Use this section if browser-to-service flow, protocol choice, or edge behavior feels fuzzy.

## What to Know Before Starting

Know what a client and server are. The fundamentals folder is enough preparation.

## How to Study

1. Trace one request from client to DNS, connection setup, gateway, service, and response.
2. Compare protocols by latency, payload shape, streaming support, and operational complexity.
3. Redraw the HTTP and CDN flows from memory.

## Interview Focus

- Explain DNS, TLS, HTTP, proxies, and CDNs without overloading the answer.
- Choose REST, GraphQL, gRPC, WebSockets, or streaming based on product needs.
- Call out edge caching, connection limits, retries, and timeout behavior.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- You can explain the request lifecycle end to end.
- You can identify where latency is added or reduced.
- You can choose a protocol with a tradeoff, not a preference.

## Practice Exercise

Draw the request path for loading a video watch page, including DNS, TLS, CDN, API calls, and one failed dependency.

## Mermaid Map

```mermaid
flowchart LR
    N1[Client]
    N2[DNS]
    N3[Transport]
    N4[HTTP]
    N5[Proxy]
    N6[CDN]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [Networking Basics](01-networking-basics.md)
2. [IP DNS TCP UDP](02-ip-dns-tcp-udp.md)
3. [HTTP HTTPS](03-http-https.md)
4. [HTTP/1 HTTP/2 HTTP/3](04-http1-http2-http3.md)
5. [TLS and SSL](05-tls-and-ssl.md)
6. [Websockets](06-websockets.md)
7. [gRPC](07-grpc.md)
8. [REST vs GraphQL vs gRPC](08-rest-vs-graphql-vs-grpc.md)
9. [Proxies Forward and Reverse](09-proxies-forward-and-reverse.md)
10. [CDNs](10-cdns.md)

## Files

| File | Purpose |
|---|---|
| [Networking Basics](01-networking-basics.md) | Foundational concept note |
| [IP DNS TCP UDP](02-ip-dns-tcp-udp.md) | Concept note |
| [HTTP HTTPS](03-http-https.md) | Concept note |
| [HTTP/1 HTTP/2 HTTP/3](04-http1-http2-http3.md) | Concept note |
| [TLS and SSL](05-tls-and-ssl.md) | Concept note |
| [Websockets](06-websockets.md) | Concept note |
| [gRPC](07-grpc.md) | Concept note |
| [REST vs GraphQL vs gRPC](08-rest-vs-graphql-vs-grpc.md) | Concept note |
| [Proxies Forward and Reverse](09-proxies-forward-and-reverse.md) | Concept note |
| [CDNs](10-cdns.md) | Concept note |

## What You Should Know After Finishing

- Understand how machines find and communicate with each other.
- Use protocol tradeoffs in API and case-study designs.
- Recognize edge and network bottlenecks during interviews.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [Networking Basics](01-networking-basics.md).

---
## Navigation

[⬅ Previous](../fundamentals/README.md) | [🏠 Home](../README.md) | [➡ Next](01-networking-basics.md)
