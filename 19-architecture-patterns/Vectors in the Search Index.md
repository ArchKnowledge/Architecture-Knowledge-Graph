---
id: DA-PAT-0110
type: pattern
title: Vectors in the Search Index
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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Microsoft, Hybrid search, https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview"
  - "Microsoft, Choose an Azure service for vector search, https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/vector-search"
  - "Microsoft, Semantic ranking, https://learn.microsoft.com/en-us/azure/search/semantic-search-overview"
evidence:
  - {type: source-check, ref: "Microsoft, Why use hybrid search", date: 2026-12-24, note: "Grade A for this product. Supports: a search on words and on vectors at the same time, with one combined list. Words do better for product codes, special terms, dates and names of people. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Choose an Azure service for vector search", date: 2026-12-24, note: "Grade A for this platform. Supports: a managed search service fits when content comes from several sources and changes do not have to be found at once. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Semantic ranking", date: 2026-12-30, note: "Grade A for this product. Supports: a second model orders the first 50 results again; it needs much computing and is billed by use. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/215", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Store the vectors in the search engine, and combine search by words with search by meaning in one result.
realizes:
- '[[Data Store]]'
specializes:
- '[[Search Index]]'
aliases:
- Hybrid Search
- Hybrid Retrieval
---

# Vectors in the Search Index

## Problem

Search by words misses other words for the same thing. Search by meaning misses article numbers and names.

## Context

An organisation that has a search engine, or needs one for content from several sources.

## Forces

- The best results of both methods vs. a copy of the data that runs behind.

## Solution

Send each document to the search engine with its words and its vector. Search in both ways for each question. Combine the two lists by the place of each result, and not by their scores, because these cannot be compared. Send the rights along, and filter on them. A more precise model can put the best results in order again as a second step, which takes extra time and money.

## Architecture

```text
sources → words + vector → search index
question ─┬→ by words   ─┐
          └→ by meaning ─┴→ combine the places → one list
```

## Advantages

- Finds exact codes as well as other words for the same thing.
- Filters, counts per group and highlighted words are there already.

## Disadvantages

- A copy of the data that has to be kept up to date.
- Two methods to tune.

## Risks

- A document that somebody may no longer see is still in the index. Check the rights again at the source just before showing a result.

## When to Use

- People search with codes and names as well as with whole questions.

## When Not to Use

- One small collection → [[Compare All Vectors]].
- One collection in a database that is fast enough, and no search engine yet → [[Vectors in the Existing Database]].

## Alternatives

[[Vectors in the Existing Database]] with its own text search.

## Examples

- A technician searches for "E-417 pump leaks", and finds the page about this code as well as pages about leaking pumps.

## Related Decisions

- [[Select Vector Search Placement]]
