---
id: DA-PAT-0037
type: pattern
title: Metrics in the Reporting Tool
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
version: 0.1.1
created: 2026-12-23
updated: 2026-12-24
sources:
  - "Microsoft, Semantic models in the Power BI service, https://learn.microsoft.com/en-us/power-bi/connect-data/service-datasets-understand"
evidence:
  - {type: source-check, ref: "Microsoft, Power BI semantic models", date: 2026-12-23, note: "Grade A for Power BI. Supports: a reporting product can hold a data model that is ready for reports. Does not compare this with other places. Checked by an AI assistant."}
summary: Define metrics in the data model of the one reporting tool that everybody uses.
realizes:
- '[[Metric]]'
aliases:
- Metrics in the BI Tool
no_example_product: It uses a function of software that you already have.
---

# Metrics in the Reporting Tool

## Problem

Metrics need one place, but a separate layer would be too much for one tool.

## Context

One reporting tool for the whole organisation.

## Forces

- Simple and quick vs. locked into one product.

## Solution

Define the metrics once in a shared data model of the reporting tool. All reports use that model, and do not add their own version of the same metric.

## Architecture

```text
Tables → shared model in the reporting tool (metrics) → reports
```

## Advantages

- No extra system.
- People who build reports already know how.

## Disadvantages

- Other tools, applications and AI assistants cannot use the metrics, or only with difficulty.
- Moving to another tool means defining everything again.

## Risks

- Each department makes its own copy of the shared model.

## When to Use

- One tool, now and in the coming years.

## When Not to Use

- The same metrics are needed in several tools → [[Metrics in a Shared Semantic Layer]].

## Alternatives

[[Metrics in a Shared Semantic Layer]], [[Metrics as Prepared Tables]].

## Examples

- A municipality uses one reporting product, with one shared model for finance.

## Related Decisions

- [[Select Where Metrics Are Defined]]
