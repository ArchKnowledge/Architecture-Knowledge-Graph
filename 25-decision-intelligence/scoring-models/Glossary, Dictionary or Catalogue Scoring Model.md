---
id: DA-SCM-0032
type: scoring-model
title: Glossary, Dictionary or Catalogue Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-30
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/239", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw all scores, without the reasons."}
summary: Comparison of a glossary, a dictionary, a catalogue and a simple list on words, fields, finding, staying current and set-up.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: words
    name: Explains the words
    weight: 1
  - id: fields
    name: Explains the fields
    weight: 1
  - id: find
    name: Helps to find data
    weight: 1
  - id: current
    name: Stays current
    weight: 1
  - id: effort
    name: Little to set up
    weight: 1
  options:
  - option: '[[Business Glossary]]'
    scores:
      words: 5
      fields: 1
      find: 2
      current: 3
      effort: 3
    because:
      words: "Made for exactly that."
      fields: "Knows no fields or codes."
      find: "At most it names the systems."
      current: "Words change slowly, but somebody has to ask now and then."
      effort: "Little technique, but departments have to agree."
  - option: '[[Data Dictionary]]'
    scores:
      words: 2
      fields: 5
      find: 1
      current: 4
      effort: 3
    because:
      words: "Only the words in one data set."
      fields: "Every field, with its unit and codes."
      find: "Useful only when you have the data already."
      current: "Names and types come from the database; the rest changes in the same step."
      effort: "One data set at a time."
  - option: '[[Data Catalogue]]'
    scores:
      words: 2
      fields: 3
      find: 5
      current: 4
      effort: 1
    because:
      words: "Only where people have added the meaning."
      fields: "Shows all fields, but explains few of them by itself."
      find: "Search over all systems."
      current: "Technical facts by themselves; the meaning by hand."
      effort: "A product and a connection to each system."
  - option: '[[Shared List of Data Sets]]'
    scores:
      words: 2
      fields: 1
      find: 4
      current: 2
      effort: 5
    because:
      words: "A few lines for each data set."
      fields: "Shows no fields."
      find: "One list that everybody can read."
      current: "By hand, confirmed once a year."
      effort: "Can start this week."
assesses:
- '[[Business Glossary]]'
- '[[Data Dictionary]]'
- '[[Data Catalogue]]'
- '[[Shared List of Data Sets]]'
supports:
- '[[Select Glossary, Dictionary or Catalogue]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Glossary, Dictionary or Catalogue Scoring Model

## Purpose

Make the trade-offs between a business glossary, a data dictionary and a data catalogue explicit. The [[Glossary, Dictionary or Catalogue Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Explains the words (w1) | Explains the fields (w1) | Helps to find data (w1) | Stays current (w1) | Little to set up (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Business Glossary]] | 5 | 1 | 2 | 3 | 3 | 56.0% |
| [[Data Dictionary]] | 2 | 5 | 1 | 4 | 3 | 60.0% |
| [[Data Catalogue]] | 2 | 3 | 5 | 4 | 1 | 60.0% |
| [[Shared List of Data Sets]] | 2 | 1 | 4 | 2 | 5 | 56.0% |

Why these scores:

- **[[Business Glossary]]**
    - Explains the words, 5: Made for exactly that.
    - Explains the fields, 1: Knows no fields or codes.
    - Helps to find data, 2: At most it names the systems.
    - Stays current, 3: Words change slowly, but somebody has to ask now and then.
    - Little to set up, 3: Little technique, but departments have to agree.
- **[[Data Dictionary]]**
    - Explains the words, 2: Only the words in one data set.
    - Explains the fields, 5: Every field, with its unit and codes.
    - Helps to find data, 1: Useful only when you have the data already.
    - Stays current, 4: Names and types come from the database; the rest changes in the same step.
    - Little to set up, 3: One data set at a time.
- **[[Data Catalogue]]**
    - Explains the words, 2: Only where people have added the meaning.
    - Explains the fields, 3: Shows all fields, but explains few of them by itself.
    - Helps to find data, 5: Search over all systems.
    - Stays current, 4: Technical facts by themselves; the meaning by hand.
    - Little to set up, 1: A product and a connection to each system.
- **[[Shared List of Data Sets]]**
    - Explains the words, 2: A few lines for each data set.
    - Explains the fields, 1: Shows no fields.
    - Helps to find data, 4: One list that everybody can read.
    - Stays current, 2: By hand, confirmed once a year.
    - Little to set up, 5: Can start this week.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Glossary, Dictionary or Catalogue Scoring Model" --weight words=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
