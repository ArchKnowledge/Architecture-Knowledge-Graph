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
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Fowler, Bitemporal History, 2021, https://martinfowler.com/articles/bitemporal-history.html"
evidence:
  - {type: source-check, ref: "Fowler 2021, Bitemporal History", date: 2026-12-31, note: "Grade C, a known author on his own site. Supports: two time dimensions are useful when history itself is corrected later, and are better avoided otherwise. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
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

Only a model with both valid time and transaction time can answer "what did we think on one date about another date?" after backdated corrections ([[Bitemporal Data Model]]).

## Evidence

Martin Fowler advises two timelines when changes count from an earlier date, and advises against them otherwise, because they make a system more complicated. That regulated organisations often work this way is common practice, without a checked source.

## Limitations

Does not weigh cost; combine with [[History Strategy Scoring Model]].
