---
id: DA-ACR-0010
type: assessment-criterion
title: Migration Is Reconciled
domain: Data Migration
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
summary: Are migrations reconciled (completeness and correctness) with evidence before go-live?
scoring: binary
maturity_level: 3
assesses:
- '[[Data Migration]]'
part-of:
- '[[Data Architecture Practice Assessment]]'
---

# Migration Is Reconciled

## Question

Are migrations reconciled (completeness and correctness) with evidence before go-live?

## Criterion

Each migration load has reconciliation evidence (counts, amounts, business checks) signed off by the owner.

## Evidence

Reconciliation reports; sign-off records.

## Scoring Mechanism

Binary: yes / no, per migration.

## Interpretation

'No' is a go-live blocker.

## Recommended Actions

Use [[Data Migration Approach Decision Tree]]; apply [[Data Quality Gate]]; avoid [[Migration Without Data Profiling]].

## Related Maturity Level

Evidences level 3 of the practice maturity scale (see [[Data Architecture Practice Assessment]]).
