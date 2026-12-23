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
version: 0.1.0
created: 2026-12-23
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-22
sources:
  - "MongoDB, Best practices for data modeling, https://www.mongodb.com/docs/manual/data-modeling/best-practices/"
  - "Microsoft, Understand data models, Azure Architecture Center, page dated 2025-08-21, https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/data-store-overview"
evidence:
  - {type: source-check, ref: "MongoDB, Best practices for data modeling", date: 2026-12-23, note: "Grade A for MongoDB. Supports: embed what is read or changed together, refer to data that would be copied too often or that keeps growing. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Understand data models", date: 2026-12-23, note: "Grade A for Azure services, grade C in general. Supports: fits application objects, and needs care with growing documents and with changes across documents. Checked by an AI assistant."}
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

- Without rules for the structure, every version of the application leaves its own variant behind.
- Documents that keep growing become slow.

## When to Use

- Data is read and written as one whole, and its structure varies.

## When Not to Use

- Many processes change parts of the same data → [[Normalised Model]].

## Alternatives

[[Normalised Model]].

## Examples

- A web shop sells shoes and laptops, which have different properties.

## Related Decisions

- [[Select Data Modeling Paradigm]]
