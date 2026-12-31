---
id: DA-ACR-0007
type: assessment-criterion
title: Metadata Is Captured and Maintained
domain: Metadata Management
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Is mandatory metadata captured as part of delivery and kept current?
scoring: ordinal-1-5
maturity_level: 4
assesses:
- '[[Metadata]]'
part-of:
- '[[Data Architecture Practice Assessment]]'
---

# Metadata Is Captured and Maintained

## Question

Is mandatory metadata captured as part of delivery and kept current?

## Criterion

Mandatory metadata is defined per asset type, captured in the delivery flow and largely harvested automatically.

## Evidence

Catalog completeness metrics; Definition of Done; harvesting configuration.

## Scoring Mechanism

1 none · 2 manual documentation · 3 mandatory metadata defined · 4 enforced in delivery · 5 automated harvesting and validation

## Interpretation

Low scores make lineage, impact analysis and governance unreliable.

## Recommended Actions

Apply [[Metadata Is Captured by Design]]; implement [[Mandatory Metadata Control]] and [[Metadata Harvesting]].

## Related Maturity Level

Evidences level 4 of the practice maturity scale (see [[Data Architecture Practice Assessment]]).
