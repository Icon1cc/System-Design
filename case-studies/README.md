# Case Studies

## Overview

End-to-end designs for product and infrastructure systems such as URL shortener, rate limiter, YouTube, Netflix, search, payments, distributed cache, RAG, and LLM agent platforms.

## Why This Folder Matters

Case studies force concepts to interact. They are where requirements, estimates, APIs, data models, architecture, reliability, observability, security, bottlenecks, and tradeoffs become one answer.

## Who Should Read This Section

Use this section after core topics, or during interview preparation when you need full-system practice.

## What to Know Before Starting

Complete fundamentals through high-level design before relying on these as answer templates.

## How to Study

1. Read the problem statement, then design for 35 to 45 minutes before checking the file.
2. Compare your requirements, estimates, APIs, data model, architecture, and tradeoffs.
3. Rewrite the weakest section and repeat the same case later.

## Interview Focus

- Start simple, then justify every cache, queue, index, replica, and region.
- Name source-of-truth state and rebuildable derived systems.
- Close with bottlenecks, failure modes, security, observability, and tradeoffs.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- The design protects a concrete user promise.
- Every component has ownership and failure behavior.
- The explanation can be delivered under interview time pressure.

## Practice Exercise

Pick YouTube, Google Search, Uber, Payment System, RAG Knowledge Assistant, or LLM Agent Platform and run it as a timed mock.

## Mermaid Map

```mermaid
flowchart LR
    N1[Prompt]
    N2[Requirements]
    N3[Estimates]
    N4[Design]
    N5[Deep Dive]
    N6[Review]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [URL Shortener](01-url-shortener.md)
2. [Rate Limiter](02-rate-limiter.md)
3. [Pastebin](03-pastebin.md)
4. [File Storage System](04-file-storage-system.md)
5. [Image Hosting System](05-image-hosting-system.md)
6. [Notification System](06-notification-system.md)
7. [Chat System](07-chat-system.md)
8. [WhatsApp Messenger](08-whatsapp-messenger.md)
9. [Twitter X Feed](09-twitter-x-feed.md)
10. [Facebook News Feed](10-facebook-news-feed.md)
11. [Instagram](11-instagram.md)
12. [YouTube](12-youtube.md)
13. [Netflix](13-netflix.md)
14. [Google Search](14-google-search.md)
15. [LinkedIn Feed](15-linkedin-feed.md)
16. [Uber Ride Sharing](16-uber-ride-sharing.md)
17. [Airbnb Booking](17-airbnb-booking.md)
18. [Payment System Stripe Style](18-payment-system-stripe-style.md)
19. [E-commerce Amazon Style](19-ecommerce-amazon-style.md)
20. [Ticket Booking System](20-ticket-booking-system.md)
21. [Online Code Judge](21-online-code-judge.md)
22. [Google Docs Collaboration](22-google-docs-collaboration.md)
23. [Dropbox Google Drive](23-dropbox-google-drive.md)
24. [Logging and Metrics Platform](24-logging-and-metrics-platform.md)
25. [Distributed Cache](25-distributed-cache.md)
26. [Search Autocomplete](26-search-autocomplete.md)
27. [Ad Click System](27-ad-click-system.md)
28. [Recommendation System](28-recommendation-system.md)
29. [RAG Knowledge Assistant](29-rag-knowledge-assistant.md)
30. [LLM Agent Platform](30-llm-agent-platform.md)

## Files

| File | Purpose |
|---|---|
| [URL Shortener](01-url-shortener.md) | End-to-end architecture case study |
| [Rate Limiter](02-rate-limiter.md) | End-to-end architecture case study |
| [Pastebin](03-pastebin.md) | End-to-end architecture case study |
| [File Storage System](04-file-storage-system.md) | End-to-end architecture case study |
| [Image Hosting System](05-image-hosting-system.md) | End-to-end architecture case study |
| [Notification System](06-notification-system.md) | End-to-end architecture case study |
| [Chat System](07-chat-system.md) | End-to-end architecture case study |
| [WhatsApp Messenger](08-whatsapp-messenger.md) | End-to-end architecture case study |
| [Twitter X Feed](09-twitter-x-feed.md) | End-to-end architecture case study |
| [Facebook News Feed](10-facebook-news-feed.md) | End-to-end architecture case study |
| [Instagram](11-instagram.md) | End-to-end architecture case study |
| [YouTube](12-youtube.md) | End-to-end architecture case study |
| [Netflix](13-netflix.md) | End-to-end architecture case study |
| [Google Search](14-google-search.md) | End-to-end architecture case study |
| [LinkedIn Feed](15-linkedin-feed.md) | End-to-end architecture case study |
| [Uber Ride Sharing](16-uber-ride-sharing.md) | End-to-end architecture case study |
| [Airbnb Booking](17-airbnb-booking.md) | End-to-end architecture case study |
| [Payment System Stripe Style](18-payment-system-stripe-style.md) | End-to-end architecture case study |
| [E-commerce Amazon Style](19-ecommerce-amazon-style.md) | End-to-end architecture case study |
| [Ticket Booking System](20-ticket-booking-system.md) | End-to-end architecture case study |
| [Online Code Judge](21-online-code-judge.md) | End-to-end architecture case study |
| [Google Docs Collaboration](22-google-docs-collaboration.md) | End-to-end architecture case study |
| [Dropbox Google Drive](23-dropbox-google-drive.md) | End-to-end architecture case study |
| [Logging and Metrics Platform](24-logging-and-metrics-platform.md) | End-to-end architecture case study |
| [Distributed Cache](25-distributed-cache.md) | End-to-end architecture case study |
| [Search Autocomplete](26-search-autocomplete.md) | End-to-end architecture case study |
| [Ad Click System](27-ad-click-system.md) | End-to-end architecture case study |
| [Recommendation System](28-recommendation-system.md) | End-to-end architecture case study |
| [RAG Knowledge Assistant](29-rag-knowledge-assistant.md) | End-to-end architecture case study |
| [LLM Agent Platform](30-llm-agent-platform.md) | End-to-end architecture case study |

## Case Study Audit Checklist

Use this checklist after reading each case study. A case study is not strong enough until every row has a concrete answer.

| Area | Question to answer |
|---|---|
| Requirements | What is the primary user workflow and what is explicitly out of scope? |
| Capacity | Which estimate changes the architecture: QPS, storage, bandwidth, fanout, or external quota? |
| API | Which operation needs idempotency, pagination, authorization, or asynchronous status? |
| Data | What is the source of truth and which stores are derived? |
| Cache | What stale data is acceptable and what invalidation path is required? |
| Scaling | What is the first bottleneck at 10x load and what partition key reduces it? |
| Reliability | What partial failure is most likely and how does the system degrade? |
| Security | What abuse, privacy, or authorization failure would be unacceptable? |
| Observability | Which user-facing metric and internal saturation metric should alert first? |
| Tradeoff | What design choice did you make and what did it make worse? |

## What You Should Know After Finishing

- Build full architecture answers from scratch.
- Handle common big-tech follow-ups.
- Develop production-grade tradeoff judgment.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [URL Shortener](01-url-shortener.md).

---
## Navigation

[⬅ Previous](../ai-system-design/README.md) | [🏠 Home](../README.md) | [➡ Next](01-url-shortener.md)
