---
id: DA-PAT-0108
type: pattern
title: Compare All Vectors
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
version: 0.3.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Microsoft, Relevance in vector search, https://learn.microsoft.com/en-us/azure/search/vector-search-ranking"
  - "Qdrant, Indexing, https://qdrant.tech/documentation/manage-data/indexing/"
  - "Microsoft, Generate embeddings, https://learn.microsoft.com/en-us/azure/search/vector-search-how-to-generate-embeddings"
evidence:
  - {type: source-check, ref: "Microsoft, About exhaustive KNN", date: 2026-12-24, note: "Grade A for this product. Supports: comparing with all vectors gives the exact nearest ones, and suits small to medium collections, or cases where being right matters more than speed. Checked by an AI assistant."}
  - {type: source-check, ref: "Qdrant, Indexing, full_scan_threshold", date: 2026-12-24, note: "Grade A for this product. Supports: with a small collection, going through everything is faster than an index. The standard border is 10,000 kilobytes, which is about 10,000 vectors of 256 numbers. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Generate embeddings", date: 2026-12-30, note: "Grade A for this product. Supports: use the same model for the content and for the question. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/215", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Keep the vectors in a file or in memory, and compare the question with every one of them.
realizes:
- '[[Data Store]]'
aliases:
- Exact Vector Search
- Brute-Force Vector Search
---

# Compare All Vectors

## Problem

You want to search by meaning in a small collection, and every example starts with a new database.

## Context

Up to roughly a hundred thousand passages that do not change every minute.

## Forces

- Almost nothing to build vs. slower with every passage that you add.

## Solution

Calculate a vector for each passage, and save them in one file or table. Load them in memory. For each question, calculate its vector, compare it with all others, and take the best. Do the same again when the content changes. Save which model made the vectors. With another model, calculate all of them again, because vectors of different models cannot be compared.

## Architecture

```text
passages → vectors → file
question → vector → compare with all → the best ten
```

## Advantages

- Always finds the real nearest ones.
- No server, no index to tune.

## Disadvantages

- The time grows with the number of passages.
- Each program has its own copy in memory.

## Risks

- The collection grows unnoticed until the answers become slow. Measure the time.

## When to Use

- Up to roughly a hundred thousand passages with few searches at the same time, and as the reference to test a faster method against.

## When Not to Use

- Many passages, or many people at the same time → [[Vectors in the Existing Database]].

## Alternatives

[[Vectors in the Existing Database]].

## Examples

- A knowledge base with a few hundred topics compares each question with all of them on the computer of the user.

## Related Decisions

- [[Select Vector Search Placement]]
