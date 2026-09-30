---
id: DA-CON-0017
type: concept
title: Data Lineage
domain: Metadata Management
layer:
- cross-layer
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
maturity: 3
publication_tier: community
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
definition: Metadata describing the origin of data and the path, transformations and dependencies through which it flows from source to consumption.
aliases:
- Lineage
part-of:
- '[[Metadata]]'
---

# Data Lineage

## Definition

Data Lineage is metadata describing the origin of data and the path, transformations and dependencies through which it flows from source to consumption.

## Explanation

Lineage can be captured at several granularities (system, dataset, column) and in two flavours:

- **Design lineage**: intended flows derived from mappings and models.
- **Runtime (operational) lineage**: flows actually executed, captured from job execution.

It supports impact analysis (see [[Architecture Change Process]]), root-cause analysis of [[Data Quality]] issues, regulatory traceability and migration reconciliation.

## Distinctions

- Lineage vs **provenance**: provenance emphasises the origin and history of a specific data item; lineage emphasises flows between assets. Usage overlaps.
- Lineage vs **knowledge traceability** (this knowledge base's source → decision → implementation chain): same idea applied to architecture knowledge instead of data.

## Examples

- Report KPI "claims ratio" ← mart table ← warehouse fact ← two source systems, with transformation rules on each hop.
