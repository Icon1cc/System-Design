# Case Studies

## Overview

End-to-end system designs that combine requirements, estimates, APIs, data models, architecture, scale, reliability, and tradeoffs.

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

- Every case should include concrete requirements, estimates, APIs, data model, architecture, scaling, reliability, observability, security, bottlenecks, tradeoffs, and follow-ups.
- Reject generic boxes unless the text names ownership and rebuild behavior.
- For highlighted systems, rehearse the domain-specific deep dive after the baseline design.

## Practice Exercise

Pick one file from this folder and summarize it in five minutes. Include intuition, mechanism, why it matters, one example, one interview tradeoff, one common mistake, and one follow-up question.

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
19. [Ecommerce Amazon Style](19-ecommerce-amazon-style.md)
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

- [URL Shortener](01-url-shortener.md)
- [Rate Limiter](02-rate-limiter.md)
- [Pastebin](03-pastebin.md)
- [File Storage System](04-file-storage-system.md)
- [Image Hosting System](05-image-hosting-system.md)
- [Notification System](06-notification-system.md)
- [Chat System](07-chat-system.md)
- [WhatsApp Messenger](08-whatsapp-messenger.md)
- [Twitter X Feed](09-twitter-x-feed.md)
- [Facebook News Feed](10-facebook-news-feed.md)
- [Instagram](11-instagram.md)
- [YouTube](12-youtube.md)
- [Netflix](13-netflix.md)
- [Google Search](14-google-search.md)
- [LinkedIn Feed](15-linkedin-feed.md)
- [Uber Ride Sharing](16-uber-ride-sharing.md)
- [Airbnb Booking](17-airbnb-booking.md)
- [Payment System Stripe Style](18-payment-system-stripe-style.md)
- [Ecommerce Amazon Style](19-ecommerce-amazon-style.md)
- [Ticket Booking System](20-ticket-booking-system.md)
- [Online Code Judge](21-online-code-judge.md)
- [Google Docs Collaboration](22-google-docs-collaboration.md)
- [Dropbox Google Drive](23-dropbox-google-drive.md)
- [Logging and Metrics Platform](24-logging-and-metrics-platform.md)
- [Distributed Cache](25-distributed-cache.md)
- [Search Autocomplete](26-search-autocomplete.md)
- [Ad Click System](27-ad-click-system.md)
- [Recommendation System](28-recommendation-system.md)
- [RAG Knowledge Assistant](29-rag-knowledge-assistant.md)
- [LLM Agent Platform](30-llm-agent-platform.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../ai-system-design/README.md) | [🏠 Home](../README.md) | [➡ Next](01-url-shortener.md)
