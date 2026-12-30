---
id: DA-PAT-0054
type: pattern
title: Search Index
domain: Data Platforms
layer:
- physical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Microsoft, Understand data models, Azure Architecture Center, page dated 2025-08-21, https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models"
  - "PostgreSQL documentation, Full Text Search, introduction, https://www.postgresql.org/docs/current/textsearch-intro.html"
evidence:
  - {type: source-check, ref: "Microsoft, Understand data models", date: 2026-12-24, note: "Grade A for Azure services, grade C in general. Supports: search in text with ranking and tolerance for spelling; the index is filled separately and runs behind; using it as the main store is misuse. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL, Full Text Search", date: 2026-12-24, note: "Grade A for PostgreSQL. Supports: ordinary comparison of text knows no word forms and no ranking, and a relational database can offer real text search itself. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/201", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Keep a searchable copy of text beside the main database, with ranking, word forms and tolerance for typing errors.
realizes:
- '[[Data Store]]'
aliases:
- Search Engine
- Full-Text Index
---

# Search Index

## Problem

People type a few words, with mistakes, and expect the best result first.

## Context

Search in products, documents or messages. The data itself is in another store.

## Forces

- Good results vs. a second copy that must be kept up to date.

## Solution

Keep the data in the main database. Send each change to an index that is made for search. Show the results from the index, and get the details from the main database. Make sure that the index can be rebuilt completely at any time.

First try the text search of the database you already have. That may be enough.

## Architecture

```text
Main database → changes → search index → best results first
      ↑                                        │
      └────────────── details by key ──────────┘
```

## Advantages

- The best results come first, also with typing errors.
- Searching does not slow down the main database.

## Disadvantages

- The index runs behind.
- One more system to run and secure.

## Risks

- The index becomes the only place where data is.
- People find things in it that they may not see. Filter on their rights.
- Personal data that was deleted in the main database can still be found, until it is deleted here too.

## When to Use

- Text search is important, and the search in the existing database is not good enough.

## When Not to Use

- People search by number, date or an exact name → [[Relational Database]].

## Alternatives

Text search in the [[Relational Database]]. Searching by meaning is another technique; see [[Vectors in the Search Index]] and [[Retrieval from Documents]].

## Examples

- A web shop finds "running shoes" when a customer types "runing shoe".

## Related Decisions

- [[Select Data Store]]
- [[Select Vector Search Placement]]
