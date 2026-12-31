---
id: DA-SCM-0010
type: scoring-model
title: Data Modeling Paradigm Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.2
created: 2026-12-23
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/185", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of data modeling paradigms on reading, changing, adding sources, following connections and skills.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: reports
    name: Easy to report on
    weight: 1
  - id: changes
    name: Safe to change
    weight: 1
  - id: sources
    name: Easy to add sources
    weight: 1
  - id: paths
    name: Follows connections
    weight: 1
  - id: skills
    name: Fits common skills
    weight: 1
  options:
  - option: '[[Normalised Model]]'
    scores:
      reports: 2
      changes: 5
      sources: 2
      paths: 3
      skills: 5
    because:
      reports: "Reports join many tables."
      changes: "Each fact is stored once."
      sources: "A new source can change the central tables."
      paths: "Each step is another join."
      skills: "Taught everywhere, and most databases are made for it."
  - option: '[[Dimensional Model]]'
    scores:
      reports: 5
      changes: 2
      sources: 3
      paths: 1
      skills: 4
    because:
      reports: "Made for reports, with few joins."
      changes: "Descriptions are repeated."
      sources: "Shared dimensions must be extended with care."
      paths: "Only the planned connections."
      skills: "Well known among people who build reports."
  - option: '[[Data Vault]]'
    scores:
      reports: 1
      changes: 3
      sources: 5
      paths: 2
      skills: 2
    because:
      reports: "Needs a second model for users."
      changes: "New rows only, but spread over many tables."
      sources: "A new source adds tables and leaves the others alone."
      paths: "Links exist, but every step takes more joins."
      skills: "Needs training and tools that generate the loading."
  - option: '[[Document Model]]'
    scores:
      reports: 2
      changes: 3
      sources: 3
      paths: 1
      skills: 3
    because:
      reports: "Totals across documents are harder."
      changes: "Safe within one document, not across copies."
      sources: "Structure is free, but has to be agreed."
      paths: "Connections across documents need extra reads."
      skills: "Known among developers, less among analysts."
  - option: '[[Property Graph Model]]'
    scores:
      reports: 2
      changes: 4
      sources: 4
      paths: 5
      skills: 2
    because:
      reports: "Slower for totals over all data."
      changes: "Each thing and connection is stored once."
      sources: "New kinds of things and connections fit in easily."
      paths: "Made for it."
      skills: "Few people have experience with it."
assesses:
- '[[Normalised Model]]'
- '[[Dimensional Model]]'
- '[[Data Vault]]'
- '[[Document Model]]'
- '[[Property Graph Model]]'
supports:
- '[[Select Data Modeling Paradigm]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Data Modeling Paradigm Scoring Model

## Purpose

Make the trade-offs between ways to structure data explicit. The [[Data Modeling Paradigm Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Easy to report on (w1) | Safe to change (w1) | Easy to add sources (w1) | Follows connections (w1) | Fits common skills (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Normalised Model]] | 2 | 5 | 2 | 3 | 5 | 68.0% |
| [[Dimensional Model]] | 5 | 2 | 3 | 1 | 4 | 60.0% |
| [[Data Vault]] | 1 | 3 | 5 | 2 | 2 | 52.0% |
| [[Document Model]] | 2 | 3 | 3 | 1 | 3 | 48.0% |
| [[Property Graph Model]] | 2 | 4 | 4 | 5 | 2 | 68.0% |

Why these scores:

- **[[Normalised Model]]**
    - Easy to report on, 2: Reports join many tables.
    - Safe to change, 5: Each fact is stored once.
    - Easy to add sources, 2: A new source can change the central tables.
    - Follows connections, 3: Each step is another join.
    - Fits common skills, 5: Taught everywhere, and most databases are made for it.
- **[[Dimensional Model]]**
    - Easy to report on, 5: Made for reports, with few joins.
    - Safe to change, 2: Descriptions are repeated.
    - Easy to add sources, 3: Shared dimensions must be extended with care.
    - Follows connections, 1: Only the planned connections.
    - Fits common skills, 4: Well known among people who build reports.
- **[[Data Vault]]**
    - Easy to report on, 1: Needs a second model for users.
    - Safe to change, 3: New rows only, but spread over many tables.
    - Easy to add sources, 5: A new source adds tables and leaves the others alone.
    - Follows connections, 2: Links exist, but every step takes more joins.
    - Fits common skills, 2: Needs training and tools that generate the loading.
- **[[Document Model]]**
    - Easy to report on, 2: Totals across documents are harder.
    - Safe to change, 3: Safe within one document, not across copies.
    - Easy to add sources, 3: Structure is free, but has to be agreed.
    - Follows connections, 1: Connections across documents need extra reads.
    - Fits common skills, 3: Known among developers, less among analysts.
- **[[Property Graph Model]]**
    - Easy to report on, 2: Slower for totals over all data.
    - Safe to change, 4: Each thing and connection is stored once.
    - Easy to add sources, 4: New kinds of things and connections fit in easily.
    - Follows connections, 5: Made for it.
    - Fits common skills, 2: Few people have experience with it.

Named by the decision tree, without a score here: [[Layered Data Refinement]], [[Wide Table]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Data Modeling Paradigm Scoring Model" --weight reports=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
