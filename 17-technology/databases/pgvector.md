---
id: DA-TEC-0019
type: technology
title: pgvector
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
updated: 2026-12-31
sources:
  - "pgvector, README, https://github.com/pgvector/pgvector"
evidence:
  - {type: source-check, ref: "pgvector, README", date: 2026-12-24, note: "Grade A for the product itself. Supports: vectors in PostgreSQL beside the other data, exact search by default, and faster approximate search with an index that can miss results. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source extension that stores and searches vectors in PostgreSQL.
vendor: pgvector project (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Vectors in the Existing Database]]'
- '[[Compare All Vectors]]'
---

# pgvector

## Purpose

Search by meaning without a second database.

## Capabilities

- Keeps vectors beside the other data, so one query can use both.
- Compares all vectors by default, which misses nothing.
- Can use an index that is faster, and that can miss some results.

## Limitations

- After you add an approximate index, the same question can give other results.
- It uses the same machine as your other queries.

## Architecture Role

Extension of a [[PostgreSQL]] database that already exists.

## Applicable Patterns

[[Vectors in the Existing Database]], [[Compare All Vectors]]

## Alternatives

[[Qdrant]] as a database of its own; [[OpenSearch]] when you search on words as well.

## Integration

Works through every program that can talk to PostgreSQL.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
