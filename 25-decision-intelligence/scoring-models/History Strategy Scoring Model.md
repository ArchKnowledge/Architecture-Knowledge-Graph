---
id: DA-SCM-0001
type: scoring-model
title: History Strategy Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.4.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/231", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The reviewer was shown the totals and the changed scores."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.4.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/251", note: "Prepared by an AI assistant. Verdict: good, given on a description. The highest and lowest scores of the new option were shown to the reviewer, without the reasons."}
summary: Weighted comparison of history patterns against criteria such as retroactive corrections, query simplicity, change intent, effort and tool support.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: retroactive
    name: Retroactive corrections
    weight: 1
  - id: query
    name: Query simplicity
    weight: 1
  - id: intent
    name: Change intent captured
    weight: 1
  - id: effort
    name: Low implementation effort
    weight: 1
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
    because:
      retroactive: "Keeps what was true and what was known, so a backdated correction is a new version."
      query: "Every query has to deal with two time periods."
      intent: "Shows when a value changed, not why."
      effort: "Two time dimensions affect tables, keys and applications."
      tooling: "Few databases support both periods directly."
  - option: '[[System-Versioned History Table]]'
    scores:
      retroactive: 2
      query: 4
      intent: 2
      effort: 5
      tooling: 4
    because:
      retroactive: "Keeps the old and the new record, but not from when a correction applies."
      query: "The current state is a normal query; earlier states use 'as of'."
      intent: "Shows when a value changed. The reason is there only if the application fills in a field for it."
      effort: "The database keeps the versions by itself."
      tooling: "Several databases have it, each in its own way."
  - option: '[[Slowly Changing Dimension Type 2]]'
    scores:
      retroactive: 2
      query: 4
      intent: 2
      effort: 4
      tooling: 5
    because:
      retroactive: "Has one period per row, so corrections in the past are awkward."
      query: "A fact joins to the right version by its key."
      intent: "Shows when a value changed, not why."
      effort: "A well-known way of loading a dimension."
      tooling: "Widely supported by tools for data warehouses."
  - option: '[[Event Sourcing]]'
    scores:
      retroactive: 4
      query: 2
      intent: 5
      effort: 1
      tooling: 2
    because:
      retroactive: "A correction is a new event, and states can be rebuilt."
      query: "The current state has to be built from events first."
      intent: "Every event says what happened and why."
      effort: "The application has to be designed around events and their versions."
      tooling: "Needs an event store and its own projections."
  - option: '[[Dated Copy]]'
    only_when:
    - fact: history.fixed_moments_enough
      equals: true
    scores:
      retroactive: 1
      query: 5
      intent: 1
      effort: 5
      tooling: 5
    because:
      retroactive: "A copy stays as it was, so a later correction is not in it."
      query: "One date is one list."
      intent: "Does not even show when a value changed."
      effort: "One copy at each fixed moment, and the daily system does not change."
      tooling: "Every database and spreadsheet can copy a table."
assesses:
- '[[Bitemporal Data Model]]'
- '[[System-Versioned History Table]]'
- '[[Slowly Changing Dimension Type 2]]'
- '[[Event Sourcing]]'
- '[[Dated Copy]]'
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
| Option | Retroactive corrections (w1) | Query simplicity (w1) | Change intent captured (w1) | Low implementation effort (w1) | Tool and platform support (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Bitemporal Data Model]] | 5 | 2 | 2 | 1 | 2 | 48.0% |
| [[System-Versioned History Table]] | 2 | 4 | 2 | 5 | 4 | 68.0% |
| [[Slowly Changing Dimension Type 2]] | 2 | 4 | 2 | 4 | 5 | 68.0% |
| [[Event Sourcing]] | 4 | 2 | 5 | 1 | 2 | 56.0% |
| [[Dated Copy]] | 1 | 5 | 1 | 5 | 5 | 68.0% |

Why these scores:

- **[[Bitemporal Data Model]]**
    - Retroactive corrections, 5: Keeps what was true and what was known, so a backdated correction is a new version.
    - Query simplicity, 2: Every query has to deal with two time periods.
    - Change intent captured, 2: Shows when a value changed, not why.
    - Low implementation effort, 1: Two time dimensions affect tables, keys and applications.
    - Tool and platform support, 2: Few databases support both periods directly.
- **[[System-Versioned History Table]]**
    - Retroactive corrections, 2: Keeps the old and the new record, but not from when a correction applies.
    - Query simplicity, 4: The current state is a normal query; earlier states use 'as of'.
    - Change intent captured, 2: Shows when a value changed. The reason is there only if the application fills in a field for it.
    - Low implementation effort, 5: The database keeps the versions by itself.
    - Tool and platform support, 4: Several databases have it, each in its own way.
- **[[Slowly Changing Dimension Type 2]]**
    - Retroactive corrections, 2: Has one period per row, so corrections in the past are awkward.
    - Query simplicity, 4: A fact joins to the right version by its key.
    - Change intent captured, 2: Shows when a value changed, not why.
    - Low implementation effort, 4: A well-known way of loading a dimension.
    - Tool and platform support, 5: Widely supported by tools for data warehouses.
- **[[Event Sourcing]]**
    - Retroactive corrections, 4: A correction is a new event, and states can be rebuilt.
    - Query simplicity, 2: The current state has to be built from events first.
    - Change intent captured, 5: Every event says what happened and why.
    - Low implementation effort, 1: The application has to be designed around events and their versions.
    - Tool and platform support, 2: Needs an event store and its own projections.
- **[[Dated Copy]]**
    - Retroactive corrections, 1: A copy stays as it was, so a later correction is not in it.
    - Query simplicity, 5: One date is one list.
    - Change intent captured, 1: Does not even show when a value changed.
    - Low implementation effort, 5: One copy at each fixed moment, and the daily system does not change.
    - Tool and platform support, 5: Every database and spreadsheet can copy a table.

Only in some situations:

- **[[Dated Copy]]** takes part only when: Is it enough to know how the data was at a few fixed moments, such as the end of each year? → yes

Named by the decision tree, without a score here: [[Change Data Capture]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

The options are the history patterns; each score is a judgement on a scale of 1 to 5, with its reason. A review by a person, if there is one, is listed under `evidence`.

## How to Use
All weights start at 1, because the situation decides what matters. When corrections with a date in the past are important, give them a higher weight.

`python 00-system/validation/dakb.py score "History Strategy Scoring Model" --weight retroactive=5 --weight effort=1` re-ranks the options with weights for your context. Record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. The model does not replace the requirement analysis in [[Historical Requirements Are Explicit]]; it helps compare options that already satisfy it.
