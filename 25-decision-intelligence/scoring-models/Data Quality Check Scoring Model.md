---
id: DA-SCM-0018
type: scoring-model
title: Data Quality Check Scoring Model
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
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/187", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of places to check data on how early mistakes are found, protection of users, going on with the work, kinds of mistakes and effort.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: early
    name: Finds mistakes early
    weight: 1
  - id: protection
    name: Wrong data does not reach users
    weight: 1
  - id: flow
    name: The work goes on
    weight: 1
  - id: range
    name: Finds many kinds of mistakes
    weight: 1
  - id: effort
    name: Little effort
    weight: 1
  options:
  - option: '[[Check at Entry]]'
    scores:
      early: 5
      protection: 4
      flow: 3
      range: 2
      effort: 3
    because:
      early: "The person who knows the answer is still there."
      protection: "The mistake never gets in, but damage on the way is not seen."
      flow: "People have to correct before they can go on."
      range: "Sees one record, not the whole."
      effort: "Each system needs its own checks."
  - option: '[[Data Quality Gate]]'
    scores:
      early: 3
      protection: 4
      flow: 4
      range: 3
      effort: 3
    because:
      early: "Finds them on the way, after the entry."
      protection: "Records that fail are set aside."
      flow: "The other records go on."
      range: "Rules for single records, not for what is missing."
      effort: "Rules, and somebody who handles the records that were set aside."
  - option: '[[Check Before Publishing]]'
    scores:
      early: 2
      protection: 5
      flow: 2
      range: 4
      effort: 3
    because:
      early: "Finds them just before use."
      protection: "Users see nothing until the whole is right."
      flow: "One serious mistake holds back everything."
      range: "Also sees missing data and strange totals."
      effort: "Needs a hidden copy and a safe way to switch."
  - option: '[[Data Quality Monitoring]]'
    scores:
      early: 1
      protection: 1
      flow: 5
      range: 5
      effort: 4
    because:
      early: "The data has already been used."
      protection: "Warns, but stops nothing."
      flow: "Nothing has to wait."
      range: "Also finds changes that nobody made a rule for."
      effort: "Easy to add to what exists, but the warnings need attention."
assesses:
- '[[Check at Entry]]'
- '[[Data Quality Gate]]'
- '[[Check Before Publishing]]'
- '[[Data Quality Monitoring]]'
supports:
- '[[Select Where Data Quality Is Checked]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Data Quality Check Scoring Model

## Purpose

Make the trade-offs between places to check data quality explicit. The [[Data Quality Check Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Finds mistakes early (w1) | Wrong data does not reach users (w1) | The work goes on (w1) | Finds many kinds of mistakes (w1) | Little effort (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Check at Entry]] | 5 | 4 | 3 | 2 | 3 | 68.0% |
| [[Data Quality Gate]] | 3 | 4 | 4 | 3 | 3 | 68.0% |
| [[Check Before Publishing]] | 2 | 5 | 2 | 4 | 3 | 64.0% |
| [[Data Quality Monitoring]] | 1 | 1 | 5 | 5 | 4 | 64.0% |

Why these scores:

- **[[Check at Entry]]**
    - Finds mistakes early, 5: The person who knows the answer is still there.
    - Wrong data does not reach users, 4: The mistake never gets in, but damage on the way is not seen.
    - The work goes on, 3: People have to correct before they can go on.
    - Finds many kinds of mistakes, 2: Sees one record, not the whole.
    - Little effort, 3: Each system needs its own checks.
- **[[Data Quality Gate]]**
    - Finds mistakes early, 3: Finds them on the way, after the entry.
    - Wrong data does not reach users, 4: Records that fail are set aside.
    - The work goes on, 4: The other records go on.
    - Finds many kinds of mistakes, 3: Rules for single records, not for what is missing.
    - Little effort, 3: Rules, and somebody who handles the records that were set aside.
- **[[Check Before Publishing]]**
    - Finds mistakes early, 2: Finds them just before use.
    - Wrong data does not reach users, 5: Users see nothing until the whole is right.
    - The work goes on, 2: One serious mistake holds back everything.
    - Finds many kinds of mistakes, 4: Also sees missing data and strange totals.
    - Little effort, 3: Needs a hidden copy and a safe way to switch.
- **[[Data Quality Monitoring]]**
    - Finds mistakes early, 1: The data has already been used.
    - Wrong data does not reach users, 1: Warns, but stops nothing.
    - The work goes on, 5: Nothing has to wait.
    - Finds many kinds of mistakes, 5: Also finds changes that nobody made a rule for.
    - Little effort, 4: Easy to add to what exists, but the warnings need attention.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Data Quality Check Scoring Model" --weight early=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
