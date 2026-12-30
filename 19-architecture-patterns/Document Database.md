---
id: DA-PAT-0050
type: pattern
title: Document Database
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
  - "MongoDB documentation, Transactions, https://www.mongodb.com/docs/manual/core/transactions/"
  - "MongoDB, Schema validation, https://www.mongodb.com/docs/manual/core/schema-validation/"
evidence:
  - {type: source-check, ref: "Microsoft, Understand data models", date: 2026-12-24, note: "Grade A for Azure services, grade C in general. Supports: fits product catalogues, content and profiles; watch the size of documents and changes across several documents. Checked by an AI assistant."}
  - {type: source-check, ref: "MongoDB, Transactions", date: 2026-12-24, note: "Grade A for MongoDB. Supports: a change to one document succeeds or fails as a whole; changes across documents are possible but cost more. Checked by an AI assistant."}
  - {type: source-check, ref: "MongoDB, Schema validation", date: 2026-12-30, note: "Grade A for MongoDB. Supports: rules for the fields and their types prevent unintended changes to the structure. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/201", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Keep each item as one document that may have its own structure, and find it by any of its fields.
realizes:
- '[[Data Store]]'
implements:
- '[[Document Model]]'
aliases:
- Document Store
---

# Document Database

## Problem

Items are read and saved as a whole, and their structure differs. A table with a column for everything stays mostly empty.

## Context

Catalogues, content, profiles and forms, in amounts or with a pace of change that a JSON column in the existing database cannot handle.

## Forces

- Freedom per item vs. rules that hold for all items.

## Solution

Store each item as one document, usually JSON. Put parts that are read and changed together in the same document. Add indexes for the fields that people search on. Write down the structure and have it checked. Some databases can do that when a document is saved, such as [[MongoDB]], but only when you set the rules.

## Architecture

```text
Application → document { product, price, properties { ... } }
              index on product and price
```

## Advantages

- One read gives the whole item.
- A new field needs no change in the database.

## Disadvantages

- Combining documents is more work than combining tables.
- Changes across documents cost more.

## Risks

- Old and new structures exist side by side, and every program has to know both.
- Copied data starts to differ.

## When to Use

- Items are read and saved as a whole, and a JSON column was not enough.

## When Not to Use

- Many processes change parts of the same data → [[Relational Database]].

## Alternatives

A JSON column in a [[Relational Database]].

## Examples

- A marketplace with millions of products, where each kind of product has its own properties.

## Related Decisions

- [[Select Data Store]]
