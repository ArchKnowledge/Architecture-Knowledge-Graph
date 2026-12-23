---
id: DA-CON-0034
type: concept
title: Semantic Layer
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
version: 0.1.0
created: 2026-12-23
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-22
sources:
  - "dbt Labs, dbt Semantic Layer, https://docs.getdbt.com/docs/use-dbt-semantic-layer/dbt-sl"
  - "Snowflake, Overview of semantic views, https://docs.snowflake.com/en/user-guide/views-semantic/overview"
evidence:
  - {type: source-check, ref: "dbt Labs, dbt Semantic Layer", date: 2026-12-23, note: "Grade C, a supplier. Supports: metrics are defined once, outside the reporting tools, and used by several tools and AI assistants. Checked by an AI assistant."}
  - {type: source-check, ref: "Snowflake, Overview of semantic views", date: 2026-12-23, note: "Grade A for Snowflake, grade C in general. Supports: business terms and metrics are defined between users and the tables, and without them reports calculate differently. Checked by an AI assistant."}
aliases:
- Metrics Layer
- Headless BI
definition: A layer between stored data and the tools that use it, in which metrics and business names are defined once and calculated on request.
maturity: 1
depends-on:
- '[[Metric]]'
---

# Semantic Layer

## Definition

A Semantic Layer is a layer between stored data and the tools that use it, in which metrics and business names are defined once and calculated on request.

## Explanation

A report asks for "net revenue per region". The layer knows the calculation, the tables and how to combine them, and returns the answer. All tools that ask get the same number.

It applies definitions. It does not decide what they should be. That is agreed for each [[Business Concept]] and [[Metric]].

## Distinctions

- A semantic layer ≠ a [[Semantic Model]] in this knowledge base. The model says what things mean. The layer calculates with it.
- Microsoft calls the data models of Power BI "semantic models". In the terms used here, those are a semantic layer inside one reporting product.

## Examples

- A dashboard, a spreadsheet and an AI assistant all ask the layer for "net revenue". Each groups it in its own way, and the totals agree.
