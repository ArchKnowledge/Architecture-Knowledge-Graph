---
id: DA-TEC-0007
type: technology
title: OpenSearch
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
  - "OpenSearch, Introduction to OpenSearch, https://docs.opensearch.org/latest/getting-started/intro/"
  - "OpenSearch, Release Schedule and Maintenance Policy, https://opensearch.org/releases/"
  - "OpenSearch documentation, Vector search, https://docs.opensearch.org/latest/vector-search/"
evidence:
  - {type: source-check, ref: "OpenSearch, Introduction", date: 2026-12-24, note: "Grade A for the product itself. Supports: documents in an index that maps words to documents, ranking of results, and spreading over servers with copies. Checked by an AI assistant."}
  - {type: source-check, ref: "OpenSearch, Maintenance Policy", date: 2026-12-24, note: "Grade A. Supports: version 3 is current, and version 2 is maintained until version 4.0 comes out. Checked by an AI assistant."}
  - {type: source-check, ref: "OpenSearch, Vector search", date: 2026-12-24, note: "Grade A for the product itself. Supports: stores and searches vectors beside the existing data. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source engine for searching and analysing text and other documents.
vendor: OpenSearch project (open source)
technology_version: OpenSearch 3.10 (November 2026)
lifecycle_status: current
implements:
- '[[Vectors in the Search Index]]'
- '[[Search Index]]'
---

# OpenSearch

## Purpose

Find the best matching texts, also when the words differ a little.

## Capabilities

- Searches by meaning as well, with vectors beside the text.
- Looks up which documents contain a word, and ranks them by how well they fit.
- Spreads an index over servers, and keeps copies.

## Limitations

- Uses more parts of an index than needed when you split too much; the project advises 10 to 50 GB per part.
- Not meant as the only place where your data is.*

## Architecture Role

Searchable copy beside the main database.

## Applicable Patterns

[[Vectors in the Search Index]], [[Search Index]]

## Alternatives

Text search in a [[Relational Database]]; other search engines.

## Integration

Send changes from the main database, for example with [[Change Data Capture]].

## Verification Notes

An example of the pattern, not a recommendation. The limitations marked with * come from general knowledge and were not checked. The project gives no fixed end date for version 3.
