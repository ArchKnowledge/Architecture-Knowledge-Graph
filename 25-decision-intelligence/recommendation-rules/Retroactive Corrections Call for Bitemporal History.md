---
id: DA-RRL-0001
type: recommendation-rule
title: Retroactive Corrections Call for Bitemporal History
domain: Decision Intelligence
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-02-22
sources: []
evidence: []
summary: If backdated corrections must be reconstructable and past states must be reproducible, recommend a bitemporal data model.
rule:
  when:
  - fact: history.retroactive_corrections
    equals: true
  - fact: history.reproducibility_required
    equals: true
  recommend:
  - '[[Bitemporal Data Model]]'
  because:
  - '[[Historical Requirements Are Explicit]]'
recommends:
- '[[Bitemporal Data Model]]'
derived-from:
- '[[Historical Requirements Are Explicit]]'
supports:
- '[[Select Historical Data Strategy]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Retroactive Corrections Call for Bitemporal History

## Rule

<!-- BEGIN GENERATED -->
- **IF** all of:
  - `history.retroactive_corrections` equals `True`
  - `history.reproducibility_required` equals `True`
- **THEN** recommend: [[Bitemporal Data Model]]
- **BECAUSE**: [[Historical Requirements Are Explicit]]
<!-- END GENERATED -->

## Rationale

Only a model with both valid time and transaction time can answer "what did we believe at time T′ about time T?" after backdated corrections ([[Bitemporal Data Model]]).

## Evidence

Common practice in regulated domains; no verified source attached yet.

## Limitations

Does not weigh cost; combine with [[History Strategy Scoring Model]].
