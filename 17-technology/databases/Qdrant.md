---
id: DA-TEC-0020
type: technology
title: Qdrant
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Qdrant documentation, Overview, https://qdrant.tech/documentation/overview/"
  - "Qdrant documentation, Storage, https://qdrant.tech/documentation/concepts/storage/"
evidence:
  - {type: source-check, ref: "Qdrant, Overview", date: 2026-12-24, note: "Grade A for the product itself. Supports: a separate engine for searching vectors, vectors kept in memory by default, and use as a managed service or on your own servers. Checked by an AI assistant."}
  - {type: source-check, ref: "Qdrant documentation, Storage", date: 2026-12-31, note: "Grade A for the product itself. Supports: vectors are always in a file on disk; by default they are also loaded into memory, which needs enough of it; without that, the first request can be slower. This replaces the earlier check on memory. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Open-source database made for storing and searching vectors.
vendor: Qdrant (open source, and a cloud service)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Separate Vector Database]]'
---

# Qdrant

## Purpose

Search large numbers of vectors, apart from other databases.

## Capabilities

- Searches vectors that are similar to a question.
- Runs as a managed service, or on your own servers.

## Limitations

- Vectors are always stored on disk. By default they are loaded in memory too, so many vectors need much memory. You can turn that off, and then a search can be slower.
- It is one more system to run, and the data must be copied to it.

## Architecture Role

Search store beside the database that has the original data.

## Applicable Patterns

[[Separate Vector Database]]

## Alternatives

[[pgvector]] inside a database that you already have; [[OpenSearch]].

## Integration

A process has to send every change of the original data to it.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
