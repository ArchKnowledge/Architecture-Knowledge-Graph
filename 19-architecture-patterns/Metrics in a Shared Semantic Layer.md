---
id: DA-PAT-0038
type: pattern
title: Metrics in a Shared Semantic Layer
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
  - "dbt Labs, dbt Semantic Layer, https://docs.getdbt.com/docs/use-dbt-semantic-layer/dbt-sl"
  - "Microsoft, Unity Catalog metric views, https://learn.microsoft.com/en-us/azure/databricks/metric-views/"
  - "Microsoft, Materialization for metric views, https://learn.microsoft.com/en-us/azure/databricks/metric-views/materialization"
  - "Apache Ossie (incubating), formerly Open Semantic Interchange, README, https://github.com/open-semantic-interchange/OSI"
evidence:
  - {type: source-check, ref: "dbt Labs, dbt Semantic Layer", date: 2026-12-23, note: "Grade C, a supplier. Supports: one definition for all tools, and a change that is visible everywhere. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Unity Catalog metric views", date: 2026-12-23, note: "Grade A for Databricks. Supports: a metric is defined once, grouped by any property on request, and used from several reporting tools. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Materialization for metric views", date: 2026-12-30, note: "Grade A for Databricks. Supports: common results are calculated beforehand and chosen by the system; not possible when the tables have access rules per row or column. Checked by an AI assistant."}
  - {type: source-check, ref: "Apache Ossie, README", date: 2026-12-30, note: "Grade C, by the makers. Supports: a format for definitions of metrics that several tools can read and write is being developed; parts of it are still a draft. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/217", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Define metrics once in a layer that all tools query, so that each tool gets the same number for any grouping.
realizes:
- '[[Semantic Layer]]'
aliases:
- Universal Semantic Layer
---

# Metrics in a Shared Semantic Layer

## Problem

The same metric is needed in several reporting tools, in applications and by AI assistants. Each of them calculates it again.

## Context

Organisations with more than one tool, or with an AI assistant that answers questions about figures.

## Forces

- One definition for all vs. one more system to run.

## Solution

Put the calculations in a [[Semantic Layer]]. Tools ask for a metric by name and say how to group it. The layer calculates the result from the tables.

## Architecture

```text
Tables → semantic layer (metrics, names, access) ← reporting tools, applications, AI assistants
```

## Advantages

- One change is visible everywhere.
- People can group freely, and the calculation stays right.

## Disadvantages

- One more system, or a dependency on the data platform. An open format for the definitions is being developed. It could make switching easier, but it is still young.
- Not every tool can connect to every layer.

## Risks

- Reports go around the layer when it is slow or lacks a metric. If it is slow, let the layer prepare common results. Check whether that works together with access rules per user.

## When to Use

- Several tools use the same metrics, and people group them in different ways.

## When Not to Use

- One reporting tool → [[Metrics in the Reporting Tool]].
- Tools that cannot connect → [[Metrics as Prepared Tables]].

## Alternatives

[[Metrics as Prepared Tables]], [[Metrics in the Reporting Tool]].

## Examples

- Finance uses one tool, sales another, and an AI assistant answers questions. All three ask the same layer for net revenue.

## Related Decisions

- [[Select Where Metrics Are Defined]]
