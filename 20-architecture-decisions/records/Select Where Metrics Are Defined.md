---
id: DA-ADR-0018
type: decision
title: Select Where Metrics Are Defined
domain: Analytics & BI
layer:
- information
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-23
updated: 2026-12-30
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/183", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
summary: Reusable decision record for choosing where metrics such as revenue are calculated, in the reporting tool, in a shared semantic layer or in prepared tables.
aliases:
- Metric Placement
decision_status: proposed
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[Metric Placement Decision Tree]]'
depends-on:
- '[[Meaning Before Representation]]'
decides:
- '[[Governed Analytical Data Platform]]'
---

# Select Where Metrics Are Defined

## Context

Reports show different numbers for the same thing, or a new tool needs figures that exist elsewhere. Decision archetype.

## Problem

Where is a metric calculated, so that everyone gets the same number?

## Options

1. [[Metrics in the Reporting Tool]]
2. [[Metrics in a Shared Semantic Layer]]
3. [[Metrics as Prepared Tables]]

In all cases: a [[Governed Metric Definition]] for the metrics that matter.

## Evaluation Criteria

Number of tools; freedom to group; what tools can connect to; effort to run; dependence on one product.

## Trade-offs

The reporting tool is simplest but serves one tool. A shared layer serves many, and is one more thing to run. Tables work everywhere, with fixed groupings.

## Decision

Pending — per context. The [[Data Owner]] decides what a metric means. This decision is only about where it is calculated.

## Consequences

Calculations elsewhere have to be removed. As long as they exist, the numbers will differ.

## Assumptions

- The meaning of the metrics is agreed, or will be.

## Constraints

- The reporting tools that are in use.

## Related Architecture

- [[Governed Analytical Data Platform]]
