---
id: DA-PAT-0032
type: pattern
title: Document Model
domain: Data Modeling
layer:
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "MongoDB, Best practices for data modeling, https://www.mongodb.com/docs/manual/data-modeling/best-practices/"
  - "Microsoft, Understand data models, Azure Architecture Center, page dated 2025-08-21, https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/data-store-overview"
  - "MongoDB, Schema validation, https://www.mongodb.com/docs/manual/core/schema-validation/"
  - "PostgreSQL documentation, JSON types, https://www.postgresql.org/docs/current/datatype-json.html"
evidence:
  - {type: source-check, ref: "MongoDB, Best practices for data modeling", date: 2026-12-23, note: "Grade A for MongoDB. Supports: embed what is read or changed together, refer to data that would be copied too often or that keeps growing. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Understand data models", date: 2026-12-23, note: "Grade A for Azure services, grade C in general. Supports: fits application objects, and needs care with growing documents and with changes across documents. Checked by an AI assistant."}
  - {type: source-check, ref: "MongoDB, Schema validation", date: 2026-12-30, note: "Grade A for MongoDB. Supports: rules for the fields and their types prevent unintended changes to the structure. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL, JSON types", date: 2026-12-30, note: "Grade A for PostgreSQL. Supports: documents can be stored in a column, and the database has functions and indexes for them. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/199", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Store what belongs together as one document with its own structure, instead of spreading it over tables.
realizes:
- '[[Logical Data Model]]'
aliases:
- Document Database Model
---

# Document Model

## Problem

An application always reads and saves one whole, such as an order with its lines. Spreading it over tables adds work and gives nothing back.

## Context

Product catalogues, forms, profiles and content with a structure that differs per item.

## Forces

- Fast reading of one whole vs. questions across all of them.
- Free structure vs. clear agreements on content.

## Solution

Store the whole as one document. Embed parts that are read and changed together. Refer to parts that many documents share or that keep growing.

## Architecture

```text
Order document { customer reference, lines [ ... ], delivery address { ... } }
```

## Advantages

- One read or write for the whole.
- Items can differ in structure.

## Disadvantages

- Shared data is copied, or needs extra reads.
- Questions across documents are harder.

## Risks

- Without rules for the structure, every version of the application leaves its own variant behind. Some databases can check the structure when a document is saved, such as [[MongoDB]].
- Documents that keep growing become slow.

## When to Use

- Data is read and written as one whole, and its structure varies.

## When Not to Use

- Many processes change parts of the same data → [[Normalised Model]].

## Alternatives

[[Normalised Model]]. A separate database is not always needed: some relational databases, such as [[PostgreSQL]], can store documents too.

## Examples

- A web shop sells shoes and laptops, which have different properties.

## Related Decisions

- [[Select Data Modeling Paradigm]]
