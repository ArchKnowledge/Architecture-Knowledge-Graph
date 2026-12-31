---
id: DA-ACR-0006
type: assessment-criterion
title: Data Quality Rules Are Defined and Measured
domain: Data Quality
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
summary: Are data quality requirements defined as owned, measurable rules and measured continuously?
scoring: ordinal-1-5
maturity_level: 4
assesses:
- '[[Data Quality]]'
part-of:
- '[[Data Architecture Practice Assessment]]'
---

# Data Quality Rules Are Defined and Measured

## Question

Are data quality requirements defined as owned, measurable rules and measured continuously?

## Criterion

Key data has owned quality rules per dimension, measured at gates, with issue follow-up to the source.

## Evidence

Rule catalog; measurement dashboards; issue logs.

## Scoring Mechanism

1 none · 2 ad hoc checks · 3 rules for key data · 4 measured at gates with ownership · 5 rules generated/validated from metadata

## Interpretation

Low scores mean quality is managed downstream, if at all.

## Recommended Actions

Apply [[Quality Is Managed at the Source]]; implement [[Data Quality Gate]]; specify rules with [[Data Quality Rule Specification]].

## Related Maturity Level

Evidences level 4 of the practice maturity scale (see [[Data Architecture Practice Assessment]]).
