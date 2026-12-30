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
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "Microsoft, Semantic models in the Power BI service, https://learn.microsoft.com/en-us/power-bi/connect-data/service-datasets-understand"
  - "Microsoft, Promote and certify Power BI content with endorsement, https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-endorsement-overview"
  - "Microsoft, Power BI Desktop projects, https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview"
evidence:
  - {type: source-check, ref: "Microsoft, Power BI semantic models", date: 2026-12-23, note: "Grade A for Power BI. Supports: a reporting product can hold a data model that is ready for reports. Does not compare this with other places. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Power BI endorsement", date: 2026-12-30, note: "Grade A for Power BI. Supports: content can be marked as certified, and only reviewers that the administrator appoints can do that. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Power BI Desktop projects", date: 2026-12-30, note: "Grade A for Power BI. Supports: a shared model can be saved as text files, with a version history in Git. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/217", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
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

Define the metrics once in a shared data model of the reporting tool. All reports use that model, and do not add their own version of the same metric. Mark that model as the official one, so that people do not copy it. Save the definitions as text with a version history, if the tool can.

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
