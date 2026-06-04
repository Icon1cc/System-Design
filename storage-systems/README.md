# Storage Systems

## Overview

Object, file, block, blob, content-addressed, distributed file, video, log storage, and storage selection.

## Why This Folder Matters

Storage choices shape durability, access latency, cost, retention, compliance, and rebuild strategy. Large systems often fail because bytes and metadata are treated the same.

## Who Should Read This Section

Use this section when the design stores media, files, logs, backups, or large immutable objects.

## What to Know Before Starting

Know basic database and caching concepts.

## How to Study

1. Separate metadata from large binary content.
2. Compare storage models by access pattern, durability, latency, and cost.
3. Explain lifecycle, retention, compaction, and restore paths.

## Interview Focus

- Choose object, file, block, or log storage from workload needs.
- Explain durability, availability, consistency, and cost tradeoffs.
- Connect storage to CDN, indexing, backup, and compliance.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- The storage type matches the dominant access pattern.
- Retention and recovery behavior are explicit.
- Metadata and bytes have separate ownership.

## Practice Exercise

Design storage for user uploads, thumbnails, video segments, and audit logs. State which stores are source-of-truth.

## Mermaid Map

```mermaid
flowchart LR
    N1[Metadata]
    N2[Bytes]
    N3[Access]
    N4[Durability]
    N5[Lifecycle]
    N6[Recovery]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [Storage Basics](01-storage-basics.md)
2. [Object Storage](02-object-storage.md)
3. [File Storage](03-file-storage.md)
4. [Block Storage](04-block-storage.md)
5. [Blob Storage](05-blob-storage.md)
6. [Content Addressed Storage](06-content-addressed-storage.md)
7. [Distributed File Systems](07-distributed-file-systems.md)
8. [Storage for Video](08-storage-for-video.md)
9. [Storage for Logs](09-storage-for-logs.md)
10. [Storage Selection Guide](10-storage-selection-guide.md)

## Files

| File | Purpose |
|---|---|
| [Storage Basics](01-storage-basics.md) | Foundational concept note |
| [Object Storage](02-object-storage.md) | Concept note |
| [File Storage](03-file-storage.md) | Concept note |
| [Block Storage](04-block-storage.md) | Concept note |
| [Blob Storage](05-blob-storage.md) | Concept note |
| [Content Addressed Storage](06-content-addressed-storage.md) | Concept note |
| [Distributed File Systems](07-distributed-file-systems.md) | Concept note |
| [Storage for Video](08-storage-for-video.md) | Concept note |
| [Storage for Logs](09-storage-for-logs.md) | Concept note |
| [Storage Selection Guide](10-storage-selection-guide.md) | Decision guide |

## What You Should Know After Finishing

- Select storage systems with confidence.
- Separate blobs, metadata, indexes, and logs.
- Discuss durability and cost during case studies.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [Storage Basics](01-storage-basics.md).

---
## Navigation

[⬅ Previous](../messaging-streaming/README.md) | [🏠 Home](../README.md) | [➡ Next](01-storage-basics.md)
