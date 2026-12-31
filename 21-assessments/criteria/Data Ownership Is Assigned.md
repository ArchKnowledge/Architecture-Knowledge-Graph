---
id: DA-ACR-0001
type: assessment-criterion
title: Data Ownership Is Assigned
domain: Data Governance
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
summary: Do all governed data sets and key concepts have an accountable owner with real decision authority?
scoring: ordinal-1-5
maturity_level: 4
assesses:
- '[[Data Ownership]]'
part-of:
- '[[Data Architecture Practice Assessment]]'
---

# Data Ownership Is Assigned

## Question

Do all governed data sets and key concepts have an accountable owner with real decision authority?

## Criterion

Every governed data set and key business concept has exactly one named owner who actively takes decisions.

## Evidence

Ownership register; examples of decisions taken by owners; catalog owner fields.

## Scoring Mechanism

1 none · 2 listed on paper · 3 registered for key data · 4 owners actively decide, recorded · 5 ownership checked automatically

## Interpretation

Below 3: governance lacks a decider; most other criteria will stall.

## Recommended Actions

Apply [[Data Has an Accountable Owner]]; implement [[Ownership Control]]; define roles from [[Data Owner]].

## Related Maturity Level

Evidences level 4 of the practice maturity scale (see [[Data Architecture Practice Assessment]]).
