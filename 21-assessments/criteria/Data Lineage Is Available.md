---
id: DA-ACR-0008
type: assessment-criterion
title: Data Lineage Is Available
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
summary: Can the origin and transformations of key reported figures be traced to their sources?
scoring: ordinal-1-5
maturity_level: 4
assesses:
- '[[Data Lineage]]'
part-of:
- '[[Data Architecture Practice Assessment]]'
---

# Data Lineage Is Available

## Question

Can the origin and transformations of key reported figures be traced to their sources?

## Criterion

Lineage is available at least at data set level for key flows, and at column level for regulatory figures.

## Evidence

Lineage graph; sample trace of a KPI to its sources.

## Scoring Mechanism

1 none · 2 tribal knowledge · 3 documented for key flows · 4 harvested and maintained · 5 used for automated impact analysis

## Interpretation

Low scores impede root-cause analysis, migration reconciliation and audits.

## Recommended Actions

Implement [[Metadata Harvesting]]; see [[Metadata Management Reference Architecture]].

## Related Maturity Level

Evidences level 4 of the practice maturity scale (see [[Data Architecture Practice Assessment]]).
