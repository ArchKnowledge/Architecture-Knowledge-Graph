---
id: DA-TPL-0004
type: template
title: Metadata Specification
domain: Metadata Management
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
publication_tier: professional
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
| Quality | rules, last score | for critical data | harvested | [[Data Steward]] | — |
| Security | classification | yes | curated | [[Data Owner]] | allowed class |
| Lineage | upstream sources | yes | harvested | [[Data Architect]] | resolves |

## Usage Guidance

Keep mandatory metadata minimal and automatable; see [[Metadata Is Captured by Design]].
