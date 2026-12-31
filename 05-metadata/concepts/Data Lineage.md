---
id: DA-CON-0017
type: concept
title: Data Lineage
domain: Metadata Management
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-09-29
updated: 2026-12-31
sources:
  - "OpenLineage, About OpenLineage, https://openlineage.io/docs/"
  - "W3C, PROV-Overview, 2013, https://www.w3.org/TR/prov-overview/"
  - "IBM, What is data lineage?, https://www.ibm.com/think/topics/data-lineage"
evidence:
  - {type: source-check, ref: "OpenLineage, Design", date: 2026-12-23, note: "Grade B. Supports runtime lineage only: metadata about jobs, their runs and the data sets they use, recorded during execution. Checked by an AI assistant."}
  - {type: source-check, ref: "W3C, PROV-Overview, abstract", date: 2026-12-23, note: "Grade A for provenance. Supports the distinction: provenance is about the entities, activities and people that produced a piece of data. Neither source gives the definition of lineage used here. Checked by an AI assistant."}
  - {type: source-check, ref: "IBM, What is data lineage?", date: 2026-12-31, note: "Grade C, a vendor on a wide subject. Supports the definition: where data came from, how it changed and where it went. It describes lineage as the work of tracking this, not as metadata. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/252", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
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
