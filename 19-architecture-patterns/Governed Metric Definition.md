---
id: DA-PAT-0036
type: pattern
title: Governed Metric Definition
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
updated: 2026-12-30
sources:
  - "Snowflake, Overview of semantic views, https://docs.snowflake.com/en/user-guide/views-semantic/overview"
evidence:
  - {type: source-check, ref: "Snowflake, Overview of semantic views", date: 2026-12-23, note: "Grade C for this pattern. Supports: without one definition, reports calculate the same metric in different ways and give wrong results. Does not describe ownership or versions. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/217", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Give every important metric one definition, one owner and a version, and announce changes before they take effect.
realizes:
- '[[Metric]]'
depends-on:
- '[[Data Ownership]]'
aliases:
- Metric Definition
- KPI Definition
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Governed Metric Definition

## Problem

Two reports show a different revenue for the same month. Both are "right", because each uses its own calculation.

## Context

Figures that people steer by, or that leave the organisation.

## Forces

- One number for all vs. departments with their own needs.

## Solution

Write down for each important metric:

| Part | Example |
|---|---|
| Name and meaning | Net revenue: what we earn from delivered orders |
| Calculation | Gross revenue minus discounts, without cancelled orders |
| Which data counts | Orders from the sales system, by delivery date, without test orders |
| Unit and level of detail | Euros, per order line |
| How it is added up | Sum |
| Owner | Head of finance |
| Version and date | 2.0, from 1 January 2027 |

Add a small worked example with a known result, so that every tool can be tested against it.

The [[Data Owner]] decides on changes. A change in meaning gets a new version and is announced. Old figures keep the old version, or are recalculated and marked. If a department needs a different calculation, it gets a different name.

## Architecture

```text
Business concept → metric definition (owner, version) → one calculation → reports
```

## Advantages

- Discussions are about the business, no longer about whose number is right.

## Disadvantages

- Agreeing takes time, and somebody has to decide.

## Risks

- Hundreds of metrics are governed, and nobody keeps up. Start with the ten that matter most.
- The definition is written down, but reports keep their own calculation.

## When to Use

- A metric is used by more than one team, or in reports to others.

## When Not to Use

- Figures for a single exploration.

## Alternatives

None that solves the same problem. Where the calculation lives is a separate choice.

## Examples

- "Active customer" changes from 12 to 6 months without an order. Version 2.0 starts in January, and the yearly report shows both.

## Related Decisions

- [[Select Where Metrics Are Defined]]
