---
id: DA-PAT-0039
type: pattern
title: Metrics as Prepared Tables
domain: Analytics & BI
layer:
- information
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "Kimball Group, Additive, Semi-Additive, and Non-Additive Facts, https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/additive-semi-additive-non-additive-fact/"
  - "Kimball Group, Kimball Dimensional Modeling Techniques, 2013, https://www.kimballgroup.com/wp-content/uploads/2013/08/2013.09-Kimball-Dimensional-Modeling-Techniques11.pdf"
  - "Google, BigQuery documentation, Sketches, https://docs.cloud.google.com/bigquery/docs/sketches"
evidence:
  - {type: source-check, ref: "Kimball Group, non-additive facts", date: 2026-12-23, note: "Grade B. Supports: ratios cannot be added up, so store their parts and calculate the ratio at the end. Does not mention counts of unique customers. Checked by an AI assistant."}
  - {type: source-check, ref: "Kimball Group, aggregate fact tables", date: 2026-12-23, note: "Grade B. Supports: tables with totals make queries faster. It offers them next to the detailed tables, not instead of them. Checked by an AI assistant."}
  - {type: source-check, ref: "Google, BigQuery documentation, Sketches", date: 2026-12-30, note: "Grade A for this product. Supports: summaries for counts of unique values can be stored and combined later, with a result that is almost exact. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/217", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Calculate metrics beforehand and store them in tables that every tool can read.
aliases:
- Precomputed Metrics
- Aggregate Tables
realizes:
- '[[Metric]]'
---

# Metrics as Prepared Tables

## Problem

Several tools need the same metrics, but some can only read tables.

## Context

Fixed reports, exports, spreadsheets and older tools.

## Forces

- Works everywhere vs. fixed groupings.

## Solution

Calculate each metric as part of loading the data, at agreed levels such as per month and region. Store the results in tables with clear names. Put the version of the definition and the date of the calculation in the table too. Keep the parts of a ratio as well, so that it can be added up correctly.

## Architecture

```text
Tables → calculation during loading → metric tables (per month, per region) → any tool
```

## Advantages

- Every tool can read tables.
- Fast, and the published figures stay as they were.

## Disadvantages

- A new grouping needs a new table or a change.
- Ratios and counts of unique customers cannot simply be added up again. For unique customers, some databases can store a compact summary, called a sketch, that can be added up. The result is close, but not exact.

## Risks

- Many almost equal tables, of which nobody knows the difference.

## When to Use

- The groupings are known, or tools cannot connect to a shared layer.

## When Not to Use

- People want to group in ways that nobody can predict → [[Metrics in a Shared Semantic Layer]].

## Alternatives

[[Metrics in a Shared Semantic Layer]]. [[Metrics in the Reporting Tool]] if there is only one tool.

## Examples

- A table with revenue per month and region feeds the annual report and a spreadsheet.

## Related Decisions

- [[Select Where Metrics Are Defined]]
