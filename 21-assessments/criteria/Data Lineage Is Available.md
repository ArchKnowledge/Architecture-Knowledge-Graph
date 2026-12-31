---
id: DA-ACR-0008
type: assessment-criterion
title: Data Lineage Is Available
domain: Metadata Management
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Can the figures in important reports be followed back to their source, with every step in between?
aliases:
- Figures Can Be Followed Back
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
