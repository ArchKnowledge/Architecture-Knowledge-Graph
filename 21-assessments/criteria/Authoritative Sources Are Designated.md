---
id: DA-ACR-0009
type: assessment-criterion
title: Authoritative Sources Are Designated
domain: Architecture
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
publication_tier: professional
owner: unassigned
reviewer: unassigned
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_date: 2027-03-29
sources: []
summary: Is exactly one authoritative source designated for each shared data element?
scoring: ordinal-1-5
maturity_level: 4
derived-from:
- '[[Each Data Element Has an Authoritative Source]]'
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

Apply [[Each Data Element Has an Authoritative Source]]; evaluate [[Master Data Hub]] / [[Reference Data Hub]].

## Related Maturity Level

Evidences level 4 of the practice maturity scale (see [[Data Architecture Practice Assessment]]).
