---
id: DA-PAT-0053
type: pattern
title: Column-Oriented Database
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
  - "AWS, Amazon Redshift Developer Guide, Columnar storage, https://docs.aws.amazon.com/redshift/latest/dg/c_columnar_storage_disk_mem_mgmnt.html"
  - "Microsoft, Online analytical processing, Azure Architecture Center, https://learn.microsoft.com/en-us/azure/architecture/data-guide/relational-data/online-analytical-processing"
  - "Microsoft, Get started with columnstore indexes for real-time operational analytics, https://learn.microsoft.com/en-us/sql/relational-databases/indexes/get-started-with-columnstore-for-real-time-operational-analytics"
evidence:
  - {type: source-check, ref: "AWS, Columnar storage", date: 2026-12-24, note: "Grade A for Amazon Redshift. Supports: values of one column are stored together, so a question over a few columns reads much less and the data can be compressed better. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Online analytical processing", date: 2026-12-24, note: "Grade A for Azure services, grade C in general. Supports: databases for daily work are made for single records, and heavy analysis belongs in a separate store. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, columnstore for real-time operational analytics", date: 2026-12-30, note: "Grade A for SQL Server. Supports: analysis and daily work can run on the same tables at the same time. That you have to test the effect is our own advice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/201", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Store the values of each column together, so that adding up millions of rows reads only the columns it needs.
realizes:
- '[[Data Store]]'
supports:
- '[[Data Warehouse]]'
aliases:
- Columnar Database
- Analytical Database
- OLAP Database
---

# Column-Oriented Database

## Problem

Reports add up millions of rows but use only a few columns. A database that stores row by row reads everything.

## Context

Reports and analysis on large amounts of data, separate from daily work.

## Forces

- Fast totals vs. slow changes to single records.

## Solution

Store the data per column. Similar values are then next to each other, so they also take less space. Load data in groups instead of one record at a time. Keep daily work in its own database.

## Architecture

```text
Daily work (rows) → load in groups → columns: date | amount | region
                                      a total per region reads two of them
```

## Advantages

- Totals over many rows are fast.
- The data takes less space.

## Disadvantages

- Slow at changing or reading single records.
- The data is usually a copy, so it is somewhat behind. Some databases can do daily work and analysis on the same tables. Test then whether daily work becomes slower.

## Risks

- An application starts to use it for daily work.
- It is added for amounts that the existing database can handle easily.

## When to Use

- Reports over large amounts, or reports that slow down daily work.

## When Not to Use

- The application changes single records all day → [[Relational Database]].

## Alternatives

A copy of the [[Relational Database]] only for reading, when the amounts are small.

## Examples

- A retailer compares the sales of all shops over five years.

## Related Decisions

- [[Select Data Store]]
