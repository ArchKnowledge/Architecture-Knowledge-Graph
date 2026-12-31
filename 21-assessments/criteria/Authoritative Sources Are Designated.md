---
id: DA-ACR-0009
type: assessment-criterion
title: Authoritative Sources Are Designated
domain: Architecture
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Is exactly one authoritative source designated for each shared data element?
scoring: ordinal-1-5
maturity_level: 4
assesses:
- '[[Master Data]]'
part-of:
- '[[Data Architecture Practice Assessment]]'
---

# Authoritative Sources Are Designated

## Question

Is exactly one authoritative source designated for each shared data element?

## Criterion

Authoritative sources are registered for shared data; copies are derived and traceable.

## Evidence

Register of authoritative sources; integration inventory.

## Scoring Mechanism

1 unknown · 2 known informally · 3 registered for master/reference data · 4 enforced in integration design · 5 validated automatically

## Interpretation

Low scores coincide with [[Point-to-Point Integration Sprawl]] and conflicting reports.

## Recommended Actions

Apply [[Each Data Element Has an Authoritative Source]]; look first whether [[One Existing System Leads]] is enough; otherwise evaluate [[Master Data Hub]] / [[Reference Data Hub]].

## Related Maturity Level

Evidences level 4 of the practice maturity scale (see [[Data Architecture Practice Assessment]]).
