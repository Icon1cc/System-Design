# System Design Bible

## Purpose

System Design Bible is a complete offline-first study repository for learning system design from first principles. It starts with basics such as clients, servers, latency, APIs, and databases, then builds toward distributed systems, reliability, observability, cloud infrastructure, high-level design, low-level design, AI system design, and big-tech interview practice.

The goal is to make you interview-ready for Google, Meta, Amazon, Netflix, YouTube, LinkedIn, Uber, Airbnb, Stripe, Databricks, OpenAI-style AI companies, Anthropic-style AI companies, Mistral-style AI companies, and other large-scale product and infrastructure teams.

## Who This Is For

This repository assumes you know almost nothing about system design. It is useful for students, backend engineers, frontend engineers moving into full-stack architecture, ML engineers preparing for AI system design, and experienced engineers who want a structured revision path.

## Start Here

Begin with [What Is System Design?](fundamentals/01-what-is-system-design.md). Read in numeric order unless you are following one of the focused tracks below.

## How to Use This Repository

1. Read the fundamentals before case studies.
2. After each folder, complete the matching quiz.
3. Use cheatsheets only after studying the full notes.
4. Practice case studies out loud, not only by reading.
5. Use mocks to simulate time pressure.
6. Run `python3 tools/check_links.py` after editing links.
7. Run `python3 tools/generate_repo_index.py` after adding Markdown files.

## 8-Week Fast Track

- Week 1: fundamentals, networking, APIs.
- Week 2: databases and caching.
- Week 3: scalability and distributed systems.
- Week 4: messaging, storage, reliability.
- Week 5: observability, security, performance, cloud.
- Week 6: high-level design and low-level design.
- Week 7: AI system design and 10 case studies.
- Week 8: 12 mocks, final revision checklist, and weak-area quizzes.

## 16-Week Deep Track

- Weeks 1-2: fundamentals, internet, networking, protocols.
- Weeks 3-4: API design, databases, indexes, transactions, consistency.
- Weeks 5-6: caching, scalability, load balancing, capacity planning.
- Weeks 7-8: distributed systems, messaging, streaming, storage systems.
- Weeks 9-10: reliability, observability, security, performance.
- Weeks 11-12: cloud infrastructure, HLD framework, LLD framework.
- Weeks 13-14: all 30 case studies.
- Week 15: AI system design and advanced follow-ups.
- Week 16: mocks, quizzes, cheatsheets, and final interview script practice.

## 4-Week Interview Revision Track

- Week 1: review [INTERVIEW_GUIDE.md](INTERVIEW_GUIDE.md), fundamentals, databases, caching, and scalability cheatsheets.
- Week 2: complete 10 classic case studies and 5 quizzes.
- Week 3: complete HLD, LLD, AI system design, and tradeoff practice.
- Week 4: complete all 12 mocks and the final revision checklist.

## Case-Study-First Track

If you already know the basics, read [CASE_STUDIES.md](CASE_STUDIES.md), choose one case study per day, then use the learning folders to fill gaps. After each design, ask: what is the source of truth, what is cached, what is asynchronous, what fails first, and what metric proves the design works?

## Mock-Interview Track

Start with [MOCK_INTERVIEWS.md](MOCK_INTERVIEWS.md). For each mock, spend 45 minutes designing, 10 minutes scoring yourself, and 15 minutes rewriting the weakest part. Repeat the same mock after one week to measure improvement.

## Mermaid Learning Roadmap

```mermaid
flowchart LR
    Basics --> Networking --> APIs --> Databases --> Caching --> Scalability --> DistributedSystems["Distributed Systems"] --> Messaging --> Storage --> Reliability --> Observability --> Security --> Performance --> Cloud --> HLD --> LLD --> AISystemDesign["AI System Design"] --> CaseStudies["Case Studies"] --> Interviews --> Mocks
```

## Table of Contents

- [fundamentals/](fundamentals/)
- [networking/](networking/)
- [api-design/](api-design/)
- [databases/](databases/)
- [caching/](caching/)
- [scalability/](scalability/)
- [distributed-systems/](distributed-systems/)
- [messaging-streaming/](messaging-streaming/)
- [storage-systems/](storage-systems/)
- [architecture-patterns/](architecture-patterns/)
- [reliability/](reliability/)
- [observability/](observability/)
- [security/](security/)
- [performance/](performance/)
- [cloud-infrastructure/](cloud-infrastructure/)
- [high-level-design/](high-level-design/)
- [low-level-design/](low-level-design/)
- [ai-system-design/](ai-system-design/)
- [case-studies/](case-studies/)
- [interview-prep/](interview-prep/)
- [mocks/](mocks/)
- [quizzes/](quizzes/)
- [cheatsheets/](cheatsheets/)
- [templates/](templates/)
- [diagrams/](diagrams/)
- [tools/](tools/)

## Recommended Reading Order

1. [fundamentals/](fundamentals/)
2. [networking/](networking/)
3. [api-design/](api-design/)
4. [databases/](databases/)
5. [caching/](caching/)
6. [scalability/](scalability/)
7. [distributed-systems/](distributed-systems/)
8. [messaging-streaming/](messaging-streaming/)
9. [storage-systems/](storage-systems/)
10. [architecture-patterns/](architecture-patterns/)
11. [reliability/](reliability/)
12. [observability/](observability/)
13. [security/](security/)
14. [performance/](performance/)
15. [cloud-infrastructure/](cloud-infrastructure/)
16. [high-level-design/](high-level-design/)
17. [low-level-design/](low-level-design/)
18. [ai-system-design/](ai-system-design/)
19. [case-studies/](case-studies/)
20. [interview-prep/](interview-prep/)
21. [mocks/](mocks/)
22. [quizzes/](quizzes/)
23. [cheatsheets/](cheatsheets/)
24. [templates/](templates/)

## Repository Checks

- Generate index: `python3 tools/generate_repo_index.py`
- Validate links: `python3 tools/check_links.py`
- Inspect structure: `find . -maxdepth 2 -type f | sort`

## Definition of Interview Readiness

You are ready when you can clarify requirements, estimate capacity, design APIs and data models, draw architecture, explain scaling and reliability, discuss tradeoffs, and handle follow-up questions without relying on memorized diagrams.

---
## Navigation

[⬅ Previous](README.md) | [🏠 Home](README.md) | [➡ Next](ROADMAP.md)
