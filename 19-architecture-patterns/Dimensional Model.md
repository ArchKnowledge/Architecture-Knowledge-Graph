---
id: DA-PAT-0030
type: pattern
title: Dimensional Model
domain: Data Modeling
layer:
- logical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "Kimball Group, Dimensional Modeling Techniques, 2013, https://www.kimballgroup.com/wp-content/uploads/2013/08/2013.09-Kimball-Dimensional-Modeling-Techniques11.pdf"
  - "Microsoft, Understand star schema and the importance for Power BI, page dated 2024-12-30, https://learn.microsoft.com/en-us/power-bi/guidance/star-schema"
evidence:
  - {type: source-check, ref: "Kimball Group 2013, pages 1, 2 and 12", date: 2026-12-23, note: "Grade B. Supports: facts and dimensions, choosing the level of detail first, star schemas in relational databases, and type 2 history. Written by the group that introduced the approach. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, star schema guidance", date: 2026-12-23, note: "Grade A for Power BI. Supports: dimension tables describe things, fact tables store events or observations. Checked by an AI assistant."}
  - {type: source-check, ref: "Kimball Group 2013, on grain and on additive facts", date: 2026-12-30, note: "Grade B. Supports: start with data at the lowest level of detail, and store the parts of a ratio instead of the ratio. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/199", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Arrange data for reports as measurements surrounded by the things people want to group them by.
realizes:
- '[[Logical Data Model]]'
aliases:
- Star Schema
- Kimball Model
no_example_product: It is a way to design your data or software, and works with any product.
---

# Dimensional Model

## Problem

People want to compare figures by month, product or region, but the data is spread over dozens of tables.

## Context

Reports, dashboards and data marts.

## Forces

- Easy and fast reading vs. storing each fact once.

## Solution

Choose one business process, such as selling. Decide what one row stands for, for example one order line. Start with the finest detail that you have, because details can always be added up later, and totals cannot be split. Put the measurements in a fact table and the descriptions in dimension tables around it: customer, product, date. Use the same dimensions for several processes, so that figures can be compared.

## Architecture

```text
        Date
         |
Customer — Sales — Product
         |
       Store
```

## Advantages

- People understand it, and reporting tools are made for it.
- Few joins, so reports are fast.

## Disadvantages

- Descriptions are repeated, so it is not meant for daily changes by users.
- A new level of detail often means loading the facts again.

## Risks

- Rows of different detail in one fact table give wrong totals.
- Adding up percentages or ratios gives wrong figures. Store the parts, such as profit and sales, add those up, and calculate the ratio afterwards.
- Each team builds its own customer dimension, and the figures no longer match.

## When to Use

- The model is mainly for reports and analysis.

## When Not to Use

- Data is entered and changed in it all day → [[Normalised Model]].
- You must show later what each source delivered → [[Data Vault]] underneath.

## Alternatives

[[Normalised Model]], [[Data Vault]].

## Examples

- Sales per product group per month. History of the customer's region is kept with [[Slowly Changing Dimension Type 2]].

## Related Decisions

- [[Select Data Modeling Paradigm]]
