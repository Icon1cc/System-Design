# System Design FAQ

This FAQ answers common beginner and interview-preparation questions.

## Do I need to memorize every case study?

No. You need to understand reusable patterns and tradeoffs. Memorization breaks when the interviewer changes one constraint.

## Should I start with databases or networking?

Start with fundamentals, then networking, APIs, and databases. That order makes later topics easier.

## How much math is required?

Enough to estimate traffic, storage, bandwidth, and rough cost. The numbers should guide architecture, not become the whole interview.

## When should I use a cache?

Use a cache when repeated reads are expensive and some staleness is acceptable or controllable.

## When should I use a queue?

Use a queue when work can happen asynchronously, traffic is bursty, or producers and consumers should be decoupled.

## What makes AI system design different?

AI systems add model latency, quality evaluation, retrieval, safety, feedback loops, cost, and observability for model behavior.

## How should I practice?

Read one topic, draw it from memory, answer a quiz, design a related case, then do a timed mock.

## What is the biggest beginner mistake?

Choosing tools before clarifying the workflow, scale, consistency needs, and failure behavior.

## FAQ Map

```mermaid
flowchart LR
    Basics[Basics] --> Practice[Practice]
    Practice --> Cases[Case studies]
    Cases --> Mocks[Mock interviews]
    Mocks --> Review[Review gaps]
```

---
## Navigation

[⬅ Previous](GLOSSARY.md) | [🏠 Home](README.md) | [➡ Next](CONTRIBUTING.md)
