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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "Qdrant documentation, Overview, https://qdrant.tech/documentation/overview/"
evidence:
  - {type: source-check, ref: "Qdrant, Overview", date: 2026-12-24, note: "Grade A for the product itself. Supports: a separate engine for searching vectors, vectors kept in memory by default, and use as a managed service or on your own servers. Checked by an AI assistant."}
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

- Keeps vectors in memory by default, so many vectors need much memory.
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
