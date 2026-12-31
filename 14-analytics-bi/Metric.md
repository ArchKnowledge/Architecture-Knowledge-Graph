---
id: DA-CON-0033
type: concept
title: Metric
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
version: 0.2.0
created: 2026-12-23
updated: 2026-12-31
sources:
  - "Snowflake, Overview of semantic views, https://docs.snowflake.com/en/user-guide/views-semantic/overview"
  - "Microsoft, Unity Catalog metric views, https://learn.microsoft.com/en-us/azure/databricks/metric-views/"
evidence:
  - {type: source-check, ref: "Snowflake, Overview of semantic views", date: 2026-12-23, note: "Grade A for Snowflake, grade C in general. Supports: a metric is a calculation with a fixed way of adding up, such as net revenue as gross revenue after discounts. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Unity Catalog metric views", date: 2026-12-23, note: "Grade A for Databricks, grade C in general. Supports: the calculation is defined separately from the properties that people group it by. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
aliases:
- Measure
definition: A number that is calculated in an agreed way from data to show how something is going, such as net revenue or average delivery time.
maturity: 1
depends-on:
- '[[Business Concept]]'
---

# Metric

## Definition

A Metric is a number that is calculated in an agreed way from data to show how something is going, such as net revenue or average delivery time.

## Explanation

A metric has a meaning, a calculation, a unit, and rules for what counts and what does not. It rests on a [[Business Concept]]: "active customers" cannot be calculated before it is agreed what an active customer is.

The calculation is separate from the grouping. "Net revenue" is one metric, whether it is shown per month or per region.

## Distinctions

- A metric ≠ a KPI (key performance indicator). A KPI is a metric that you steer by. Every KPI is a metric, but most metrics are not a KPI.
- A metric ≠ a target. "95% on time" is a target for the metric "deliveries on time".
- A metric ≠ a column. The same column can feed several metrics.
- An average of averages is usually wrong. The metric has to say how it is added up.

## Examples

- Net revenue: gross revenue after discounts, in euros, without cancelled orders.
