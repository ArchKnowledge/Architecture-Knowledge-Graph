---
id: DA-PAT-0046
type: pattern
title: Sequence Number
domain: Data Modeling
layer:
- logical
- physical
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
  - "Kimball Group, Dimension Surrogate Keys, https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dimension-surrogate-key/"
  - "PostgreSQL documentation, Identity Columns, https://www.postgresql.org/docs/current/ddl-identity-columns.html"
  - "Google Cloud, Spanner, Schemas overview, https://docs.cloud.google.com/spanner/docs/schema-and-data-model"
evidence:
  - {type: source-check, ref: "Kimball Group, surrogate keys", date: 2026-12-23, note: "Grade B. Supports: simple numbers without meaning, given out in order, as the key of a table. Written about data warehouses. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL, Identity Columns", date: 2026-12-23, note: "Grade A for PostgreSQL. Supports: a database can give out the numbers itself. Checked by an AI assistant."}
  - {type: source-check, ref: "Google Cloud, Spanner, choosing a primary key", date: 2026-12-23, note: "Grade A for Spanner. Supports the limit: in a database that spreads data over servers, rising numbers all go to one server. Checked by an AI assistant."}
summary: Let the database give each new record the next number.
realizes:
- '[[Identifier]]'
aliases:
- Surrogate Key
- Auto-Increment
- Identity Column
---

# Sequence Number

## Problem

Records need a short identifier that never has to change.

## Context

One database creates the records.

## Forces

- Small and fast vs. one place that gives out the numbers.

## Solution

The database gives each new record the next number. The number has no meaning. Existing numbers from the business are kept in their own field, with a rule that they are unique.

## Architecture

```text
New record → database gives the next number → other tables refer to it
```

## Advantages

- Short, fast and easy to read out.

## Disadvantages

- The record has no identifier until the database has stored it.
- Two databases give out the same numbers, so combining them needs translation.

## Risks

- Outsiders see the number. They can guess the next one, and estimate how many orders you have.
- People expect no gaps. Gaps are normal, so do not use it as an invoice number that must be consecutive.

## When to Use

- One database, and the number stays inside.

## When Not to Use

- Records are created in several places → [[Time-Ordered UUID]].
- Outsiders see the identifier → add a [[Separate Public Identifier]].
- A database that spreads data over many servers by key.

## Alternatives

[[Time-Ordered UUID]], [[Natural Identifier]].

## Examples

- Order lines in the database of a webshop.

## Related Decisions

- [[Select Identifier Strategy]]
