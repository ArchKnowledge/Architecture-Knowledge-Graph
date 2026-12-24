---
id: DA-PAT-0100
type: pattern
title: Descriptions Beside the Data
domain: Metadata Management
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
version: 0.1.1
created: 2026-12-24
updated: 2026-12-24
sources:
  - "PostgreSQL 19 documentation, COMMENT, https://www.postgresql.org/docs/current/sql-comment.html"
  - "UK Government Data Quality Hub, The Government Data Quality Framework: guidance, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
evidence:
  - {type: source-check, ref: "PostgreSQL documentation, COMMENT", date: 2026-12-24, note: "Grade A for this product. Supports: a database can keep a description with each table and column, which disappears together with that table. Checked by an AI assistant."}
  - {type: source-check, ref: "GOV.UK, Data Quality Framework guidance, metadata section", date: 2026-12-24, note: "Grade B. Supports: metadata has several forms, among them written text and information that systems make themselves, and has to be kept up to date. Checked by an AI assistant."}
summary: Keep the description of a data set in the same place as the data or its code.
realizes:
- '[[Metadata]]'
aliases:
- Inline Documentation
- Schema Comments
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Descriptions Beside the Data

## Problem

Nobody remembers what a column means, and the document about it is three years old.

## Context

One team makes the data, and mostly uses it as well.

## Forces

- Always at hand for the makers vs. hard to find for others.

## Solution

Write the meaning of each table and column in the database, or beside the code that makes them. Change the description in the same step as the data. Let a check fail when a new column has no description. Make a readable page from it automatically.

## Architecture

```text
change = new column + its description → check → database → page made from it
```

## Advantages

- The description changes together with the data.
- No extra system.

## Disadvantages

- Others have to know where to look.
- Shows one system, and not how data travels between systems.

## Risks

- Descriptions that only repeat the name: "customer_id: the id of the customer".

## When to Use

- One team, or as the source for every larger catalogue.

## When Not to Use

- People outside the team search for data → [[Shared List of Data Sets]] or [[Data Catalogue]].

## Alternatives

[[Shared List of Data Sets]].

## Examples

- A team keeps the meaning of each column with the script that creates the table.

## Related Decisions

- [[Select Metadata Catalogue Approach]]
