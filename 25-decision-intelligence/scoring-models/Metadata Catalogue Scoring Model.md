---
id: DA-SCM-0026
type: scoring-model
title: Metadata Catalogue Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.2
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/189", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of ways to describe data on finding, keeping current, meaning, origin and set-up.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: find
    name: Others can find it
    weight: 1
  - id: current
    name: Stays current
    weight: 1
  - id: meaning
    name: Explains the meaning
    weight: 1
  - id: origin
    name: Shows where data comes from
    weight: 1
  - id: effort
    name: Little to set up
    weight: 1
  options:
  - option: '[[Descriptions Beside the Data]]'
    scores:
      find: 2
      current: 4
      meaning: 4
      origin: 1
      effort: 4
    because:
      find: "You have to know where to look."
      current: "Changes together with the data."
      meaning: "Written by the makers."
      origin: "One system at a time."
      effort: "A habit and a check, no product."
  - option: '[[Shared List of Data Sets]]'
    scores:
      find: 4
      current: 2
      meaning: 3
      origin: 1
      effort: 5
    because:
      find: "One list that everybody can read."
      current: "By hand, confirmed once a year."
      meaning: "A few lines and a person to ask."
      origin: "Not in the list."
      effort: "Can start this week."
  - option: '[[Data Catalogue]]'
    scores:
      find: 5
      current: 4
      meaning: 3
      origin: 5
      effort: 1
    because:
      find: "Search over all systems."
      current: "Technical facts by themselves; the meaning by hand."
      meaning: "Only where people have added it."
      origin: "Collected from the pipelines."
      effort: "A product and a connection to each system."
  - option: '[[Connected Catalogues]]'
    scores:
      find: 4
      current: 3
      meaning: 3
      origin: 2
      effort: 2
    because:
      find: "One search page, for the common facts."
      current: "As current as each catalogue."
      meaning: "As good as each catalogue."
      origin: "Usually stops at the border of a catalogue."
      effort: "Agreements and a connection for each catalogue."
assesses:
- '[[Descriptions Beside the Data]]'
- '[[Shared List of Data Sets]]'
- '[[Data Catalogue]]'
- '[[Connected Catalogues]]'
supports:
- '[[Select Metadata Catalogue Approach]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Metadata Catalogue Scoring Model

## Purpose

Make the trade-offs between ways to describe data explicit. The [[Metadata Catalogue Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Others can find it (w1) | Stays current (w1) | Explains the meaning (w1) | Shows where data comes from (w1) | Little to set up (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Descriptions Beside the Data]] | 2 | 4 | 4 | 1 | 4 | 60.0% |
| [[Shared List of Data Sets]] | 4 | 2 | 3 | 1 | 5 | 60.0% |
| [[Data Catalogue]] | 5 | 4 | 3 | 5 | 1 | 72.0% |
| [[Connected Catalogues]] | 4 | 3 | 3 | 2 | 2 | 56.0% |

Why these scores:

- **[[Descriptions Beside the Data]]**
    - Others can find it, 2: You have to know where to look.
    - Stays current, 4: Changes together with the data.
    - Explains the meaning, 4: Written by the makers.
    - Shows where data comes from, 1: One system at a time.
    - Little to set up, 4: A habit and a check, no product.
- **[[Shared List of Data Sets]]**
    - Others can find it, 4: One list that everybody can read.
    - Stays current, 2: By hand, confirmed once a year.
    - Explains the meaning, 3: A few lines and a person to ask.
    - Shows where data comes from, 1: Not in the list.
    - Little to set up, 5: Can start this week.
- **[[Data Catalogue]]**
    - Others can find it, 5: Search over all systems.
    - Stays current, 4: Technical facts by themselves; the meaning by hand.
    - Explains the meaning, 3: Only where people have added it.
    - Shows where data comes from, 5: Collected from the pipelines.
    - Little to set up, 1: A product and a connection to each system.
- **[[Connected Catalogues]]**
    - Others can find it, 4: One search page, for the common facts.
    - Stays current, 3: As current as each catalogue.
    - Explains the meaning, 3: As good as each catalogue.
    - Shows where data comes from, 2: Usually stops at the border of a catalogue.
    - Little to set up, 2: Agreements and a connection for each catalogue.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Metadata Catalogue Scoring Model" --weight find=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
