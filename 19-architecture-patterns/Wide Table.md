---
id: DA-PAT-0129
type: pattern
title: Wide Table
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
created: 2026-12-30
updated: 2026-12-30
sources:
  - "Google, Use nested and repeated fields, BigQuery documentation, https://cloud.google.com/bigquery/docs/best-practices-performance-nested"
  - "Microsoft, Understand star schema and the importance for Power BI, https://learn.microsoft.com/en-us/power-bi/guidance/star-schema"
evidence:
  - {type: source-check, ref: "Google, denormalisation", date: 2026-12-30, note: "Grade A for BigQuery, grade C in general. Supports: repeating data saves joins, which cost more time than the extra storage costs money. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, star schema guidance", date: 2026-12-30, note: "Grade A for Power BI. Supports the other side: for models that several reports share, separate fact and dimension tables are advised. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/199", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Put everything that one report or analysis needs in one table, with a column for each property.
aliases:
- One Big Table
- Flat Table
realizes:
- '[[Logical Data Model]]'
no_example_product: It is a way to design your data, and works with any product.
---

# Wide Table

## Problem

One report or one analysis needs data from many tables, and every question starts with the same joins.

## Context

A single report, a data set for a model, or a file for one analyst.

## Forces

- Easy and quick to read vs. the same data in many rows.

## Solution

Join everything once in a saved query (a view): one row per sale, visit or customer, and a column for each property. Is that too slow, which is likely with very large tables? Then save the result as a table. Fill it again from the source tables with every run. Do not change it by hand.

## Architecture

```text
Tables → join → one wide table → one report or analysis
```

## Advantages

- Anyone can use it without knowing how the tables fit together.
- Quick in databases that store data by column.

## Disadvantages

- A name that changes has to change in many rows.
- One table has one level of detail. Totals go wrong when something at another level is added.

## Risks

- Every report gets its own wide table, each with its own calculation → different figures for the same thing.
- Personal data is copied along, to a place where the access rules of the source no longer apply. Leave out what the report does not need, and set the same rules on the wide table.

## When to Use

- One report or analysis, whose questions are known.

## When Not to Use

- Several reports share the data → [[Dimensional Model]].

## Alternatives

[[Dimensional Model]], which can also be the source of the wide table.

## Examples

- A data scientist gets one table with a row per customer and eighty properties, to predict who will leave.

## Related Decisions

- [[Select Data Modeling Paradigm]]
