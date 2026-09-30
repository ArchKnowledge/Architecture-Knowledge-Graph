---
id: DA-SCM-0001
type: scoring-model
title: History Strategy Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
publication_tier: professional
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
summary: Weighted comparison of history patterns against criteria such as retroactive corrections, query simplicity, change intent, effort and tool support.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: retroactive
    name: Retroactive corrections
    weight: 3
  - id: query
    name: Query simplicity
    weight: 2
  - id: intent
    name: Change intent captured
    weight: 1
  - id: effort
    name: Low implementation effort
    weight: 2
  - id: tooling
    name: Tool and platform support
    weight: 1
  options:
  - option: '[[Bitemporal Data Model]]'
    scores:
      retroactive: 5
      query: 2
      intent: 2
      effort: 1
      tooling: 2
  - option: '[[System-Versioned History Table]]'
    scores:
      retroactive: 2
      query: 4
      intent: 1
      effort: 5
      tooling: 4
  - option: '[[Slowly Changing Dimension Type 2]]'
    scores:
      retroactive: 2
      query: 4
      intent: 1
      effort: 4
      tooling: 5
  - option: '[[Event Sourcing]]'
    scores:
      retroactive: 4
      query: 2
      intent: 5
      effort: 1
      tooling: 2
assesses:
- '[[Bitemporal Data Model]]'
- '[[System-Versioned History Table]]'
- '[[Slowly Changing Dimension Type 2]]'
- '[[Event Sourcing]]'
supports:
- '[[Select Historical Data Strategy]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# History Strategy Scoring Model

## Purpose

Compare history patterns once the [[Database History Pattern Decision Tree]] has narrowed the options, making the trade-offs explicit and adjustable.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Retroactive corrections (w3) | Query simplicity (w2) | Change intent captured (w1) | Low implementation effort (w2) | Tool and platform support (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Bitemporal Data Model]] | 5 | 2 | 2 | 1 | 2 | 55.6% |
| [[System-Versioned History Table]] | 2 | 4 | 1 | 5 | 4 | 64.4% |
| [[Slowly Changing Dimension Type 2]] | 2 | 4 | 1 | 4 | 5 | 62.2% |
| [[Event Sourcing]] | 4 | 2 | 5 | 1 | 2 | 55.6% |

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

The options are the history patterns; each score is a judgement on a 1–5 scale, flagged as expert interpretation with low confidence until reviewed.

## How to Use

`python 00-system/validation/dakb.py score "History Strategy Scoring Model" --weight retroactive=5 --weight effort=1` re-ranks the options with weights for your context. Record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. The model does not replace the requirement analysis in [[Historical Requirements Are Explicit]]; it helps compare options that already satisfy it.
