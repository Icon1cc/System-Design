# System Design

## Purpose

This repository is a structured learning path for system design, distributed systems, and practical architecture discussions. It is intended for personal study and interview preparation.

The material starts with fundamentals and builds toward networking, APIs, databases, caching, scalability, distributed systems, reliability, observability, security, performance, cloud infrastructure, high-level design, low-level design, AI system design, case studies, and mock interviews.

## Who This Is For

Use this repository if you want a professional engineering knowledge base for architecture learning, interview practice, and long-term reference. It assumes beginner-level familiarity with system design and introduces concepts from first principles.

## Start Here

Begin with [What Is System Design?](fundamentals/01-what-is-system-design.md), then follow the folders in the recommended order below.

## How to Use This Repository

1. Read the learning files in numeric order.
2. Use each folder `README.md` as a local table of contents.
3. Complete the matching quizzes after each topic area.
4. Practice case studies out loud with a timer.
5. Use mock interviews for interview preparation.
6. Use cheatsheets and templates for review.

## Study Tracks

| Track | Use When | Suggested Flow |
| --- | --- | --- |
| Learning Path | You are starting from basics | Fundamentals through AI system design in order |
| Study Plan | You want a weekly schedule | Use [STUDY_PLAN.md](STUDY_PLAN.md) |
| Interview Preparation | You are close to interviews | Use [INTERVIEW_GUIDE.md](INTERVIEW_GUIDE.md), `interview-prep/`, `case-studies/`, and `mocks/` |
| Case Studies | You learn best from examples | Read [CASE_STUDIES.md](CASE_STUDIES.md), then compare with topic notes |
| Reference Material | You are reviewing known topics | Use `cheatsheets/`, `templates/`, and [GLOSSARY.md](GLOSSARY.md) |

## Learning Roadmap

```mermaid
flowchart LR
    Basics[Basics] --> Networking --> APIs --> Databases --> Caching --> Scalability --> Distributed[Distributed Systems] --> Messaging --> Storage --> Reliability --> Observability --> Security --> Performance --> Cloud --> HLD --> LLD --> AI[AI System Design] --> Cases[Case Studies] --> Interviews --> Mocks
```

## Major Sections

- [Fundamentals](fundamentals/README.md)
- [Networking](networking/README.md)
- [API Design](api-design/README.md)
- [Databases](databases/README.md)
- [Caching](caching/README.md)
- [Scalability](scalability/README.md)
- [Distributed Systems](distributed-systems/README.md)
- [Messaging and Streaming](messaging-streaming/README.md)
- [Storage Systems](storage-systems/README.md)
- [Architecture Patterns](architecture-patterns/README.md)
- [Reliability](reliability/README.md)
- [Observability](observability/README.md)
- [Security](security/README.md)
- [Performance](performance/README.md)
- [Cloud Infrastructure](cloud-infrastructure/README.md)
- [High-Level Design](high-level-design/README.md)
- [Low-Level Design](low-level-design/README.md)
- [AI System Design](ai-system-design/README.md)
- [Case Studies](case-studies/README.md)
- [Interview Preparation](interview-prep/README.md)
- [Mock Interviews](mocks/README.md)
- [Quizzes](quizzes/README.md)
- [Cheatsheets](cheatsheets/README.md)
- [Templates](templates/README.md)
- [Diagrams](diagrams/README.md)
- [Tools](tools/README.md)

## Root Reference Files

- [Learning Path](ROADMAP.md)
- [Study Plan](STUDY_PLAN.md)
- [Interview Guide](INTERVIEW_GUIDE.md)
- [Case Studies](CASE_STUDIES.md)
- [Mock Interviews](MOCK_INTERVIEWS.md)
- [Glossary](GLOSSARY.md)
- [Repository Index](REPO_INDEX.md)

## Repository Checks

```bash
python3 tools/generate_repo_index.py
python3 tools/check_links.py
```

---
## Navigation

[⬅ Previous](README.md) | [🏠 Home](README.md) | [➡ Next](ROADMAP.md)
