---
id: DA-TPL-0004
type: template
title: Metadata Specification
domain: Metadata Management
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Template specifying the mandatory and optional metadata for a data asset type across the nine metadata categories.
schema_ref: ../metadata/metadata-schema.yaml
supports:
- '[[Mandatory Metadata Control]]'
derived-from:
- '[[Metadata]]'
---

# Metadata Specification

## Purpose

Define, per asset type (data set, data element, report, pipeline), which metadata is mandatory — the data-asset equivalent of this repository's `00-system/metadata/metadata-schema.yaml`.

## Template

| Category | Metadata element | Mandatory? | Source (harvested / curated) | Owner | Validation |
|---|---|---|---|---|---|
| Business | definition, business owner | yes | curated | [[Data Owner]] | non-empty |
| Semantic | concept link | yes for governed data | curated | [[Semantic Architect]] | resolves |
| Technical | schema, data types, keys | yes | harvested | [[Data Custodian]] | harvested < 24h |
| Operational | refresh time, volume | yes | harvested | platform | — |
| Process | producing process | yes | curated | process owner | — |
| Governance | status, steward | yes | curated | [[Data Steward]] | lifecycle value |
| Governance | how long it is kept ([[Retention Period]]) | yes | curated | [[Data Owner]] | a period, or an event that ends it |
| Quality | rules, last score | for critical data | harvested | [[Data Steward]] | — |
| Security | classification | yes | curated | [[Data Owner]] | allowed class |
| Lineage | upstream sources | yes | harvested | [[Data Architect]] | resolves |

## Usage Guidance

For critical data, more is needed; see [[Critical Data Element Register]].

Keep mandatory metadata minimal and automatable; see [[Metadata Is Captured by Design]].
