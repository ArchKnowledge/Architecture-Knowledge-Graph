---
id: DA-PAT-0109
type: pattern
title: Vectors in the Existing Database
domain: Data Platforms
layer:
- logical
- technical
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
  - "Microsoft, Choose an Azure service for vector search, https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/vector-search"
  - "Supabase, Vector indexes, https://supabase.com/docs/guides/ai/vector-indexes"
evidence:
  - {type: source-check, ref: "Microsoft, Choose an Azure service for vector search", date: 2026-12-24, note: "Grade A for this platform. Supports: when you already run a database with vector search, using it can cost less than a separate service. A record and its vector are written together, so there is no second index to keep equal. Checked by an AI assistant."}
  - {type: source-check, ref: "Supabase, Vector indexes in PostgreSQL", date: 2026-12-24, note: "Grade A for this product. Supports: PostgreSQL with an extension searches vectors. Without an index it reads everything; with an index the result is approximate. Checked by an AI assistant."}
summary: Store the vector in the same database as the record, and search it there.
realizes:
- '[[Data Store]]'
aliases:
- Vector Column
- Vector Extension of a Database
---

# Vectors in the Existing Database

## Problem

A second database for vectors has to stay equal to the first one, and does not know who may see what.

## Context

The text is already in a database that can store and compare vectors.

## Forces

- One system for everything vs. a database that also has other work.

## Solution

Add a column for the vector. Write the text and its vector in the same step, or fill the vector shortly after with a job. Filter on rights and other fields in the same query. Add an index when comparing everything becomes too slow, and check then how many right results you lose.

## Architecture

```text
record + vector in one table → one query: filter on rights and fields, then the nearest vectors
```

## Advantages

- No copy that runs behind.
- The rights and backups of the database also cover the vectors.

## Disadvantages

- Fewer functions for ranking than a search engine.
- Vectors take much room, and searching them takes much computing power.

## Risks

- Heavy searches slow down the normal work. Use a copy for reading when that happens.
- With a strict filter, an index can return too few results. Test with real filters.

## When to Use

- Your database supports it, and a test with your own numbers is fast enough.

## When Not to Use

- You need good ranking on words as well, over several sources → [[Vectors in the Search Index]].

## Alternatives

[[Vectors in the Search Index]]; [[Separate Vector Database]].

## Examples

- A help desk stores each solved question with its vector, and finds similar ones within the customer's own account.

## Related Decisions

- [[Select Vector Search Placement]]
