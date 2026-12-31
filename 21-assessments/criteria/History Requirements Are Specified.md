---
id: DA-ACR-0005
type: assessment-criterion
title: History Requirements Are Specified
domain: Data Lifecycle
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
summary: For data with history needs, are the required time dimensions and reconstruction questions specified before choosing a mechanism?
scoring: binary
maturity_level: 3
assesses:
- '[[Temporal Data Management]]'
part-of:
- '[[Data Architecture Practice Assessment]]'
---

# History Requirements Are Specified

## Question

For data with history needs, are the required time dimensions and reconstruction questions specified before choosing a mechanism?

## Criterion

History requirements (valid time, transaction time, reconstruction questions, retention) are documented at the information layer.

## Evidence

Information models or requirement documents with explicit history annotations.

## Scoring Mechanism

Binary: yes / no, per assessed data domain.

## Interpretation

'No' predicts costly redesign of history mechanisms.

## Recommended Actions

Apply [[Historical Requirements Are Explicit]]; use [[Database History Pattern Decision Tree]].

## Related Maturity Level

Evidences level 3 of the practice maturity scale (see [[Data Architecture Practice Assessment]]).
