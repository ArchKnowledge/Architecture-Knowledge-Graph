---
id: DA-PAT-0111
type: pattern
title: Separate Vector Database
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
  - "Qdrant, Overview, https://qdrant.tech/documentation/overview/"
  - "Microsoft, Choose an Azure service for vector search, https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/vector-search"
evidence:
  - {type: source-check, ref: "Qdrant, Overview", date: 2026-12-24, note: "Grade C, a supplier about its own product. Supports: what a database that is made for vectors offers, such as filters, search on words as well, and spreading over several servers. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Choose an Azure service for vector search", date: 2026-12-24, note: "Grade A for this platform. Supports: a new service or extra database adds cost and complexity, so first look at what you already have. Checked by an AI assistant."}
summary: Run a database that is made for vectors, beside the database that holds the records.
realizes:
- '[[Data Store]]'
aliases:
- Vector Database
- Dedicated Vector Store
---

# Separate Vector Database

## Problem

A test shows that the existing systems cannot search the number of vectors fast enough.

## Context

Very many vectors, many searches at the same time, or a very short answer time.

## Forces

- Fast at one task vs. one more system to run, secure and keep equal.

## Solution

Keep the records in the main database. Send the vector, the key and the fields for filtering to the vector database. Search there, and get the record itself from the main database, which checks the rights again. Make sure that you can fill it again completely, because a new model needs new vectors for everything.

## Architecture

```text
main database → changes → vectors + key + filter fields → vector database
question → vector database → keys → main database (checks rights) → records
```

## Advantages

- Made for large numbers and short answer times.
- Grows apart from the main database.

## Disadvantages

- One more system, supplier and security check.
- A copy that runs behind.

## Risks

- Deleted personal data stays in the vectors. Delete there as well.

## When to Use

- A test with your own numbers shows that the systems you have are not enough.

## When Not to Use

- As the first step → [[Compare All Vectors]] or [[Vectors in the Existing Database]].

## Alternatives

[[Vectors in the Existing Database]] on its own server; [[Vectors in the Search Index]].

## Examples

- A photo service finds similar pictures among hundreds of millions.

## Related Decisions

- [[Select Vector Search Placement]]
