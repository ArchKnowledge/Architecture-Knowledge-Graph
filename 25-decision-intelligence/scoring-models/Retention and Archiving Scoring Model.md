---
id: DA-SCM-0020
type: scoring-model
title: Retention and Archiving Scoring Model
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
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/183", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of ways to treat data after its daily use on access, costs, risk for people, use for later and own work.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: access
    name: Quickly at hand
    weight: 1
  - id: cost
    name: Low costs of keeping
    weight: 1
  - id: risk
    name: Little harm when data leaks
    weight: 1
  - id: later
    name: Can still answer new questions
    weight: 1
  - id: effort
    name: Little work
    weight: 1
  options:
  - option: '[[Old Data Kept in Place]]'
    scores:
      access: 5
      cost: 2
      risk: 1
      later: 5
      effort: 4
    because:
      access: "Users find it in the same system."
      cost: "Stays on expensive storage."
      risk: "Everything is still there, within reach of many."
      later: "All details are kept."
      effort: "Divide the data once, then remove a part each year."
  - option: '[[Separate Archive]]'
    scores:
      access: 2
      cost: 4
      risk: 3
      later: 4
      effort: 2
    because:
      access: "Fetching can take hours."
      cost: "Cheap storage, but fetching costs money."
      risk: "Everything is still there, but few can reach it."
      later: "All details, if it can still be read and understood."
      effort: "Moving, checking, and keeping it readable for years."
  - option: '[[Anonymisation]]'
    scores:
      access: 4
      cost: 5
      risk: 4
      later: 2
      effort: 2
    because:
      access: "Totals are small and easy to use."
      cost: "Little is left to keep."
      risk: "Nobody can be recognised, if it was tested well."
      later: "Only questions that the totals can answer."
      effort: "Testing whether nobody can be recognised is hard."
  - option: '[[Deletion on Schedule]]'
    scores:
      access: 1
      cost: 5
      risk: 5
      later: 1
      effort: 3
    because:
      access: "It is gone."
      cost: "Nothing to keep."
      risk: "What is gone cannot leak."
      later: "Nothing is left."
      effort: "Easy in one system, more work with many copies."
assesses:
- '[[Old Data Kept in Place]]'
- '[[Separate Archive]]'
- '[[Anonymisation]]'
- '[[Deletion on Schedule]]'
supports:
- '[[Select Retention and Archiving Approach]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Retention and Archiving Scoring Model

## Purpose

Make the trade-offs between what to do with data after its daily use explicit. The [[Retention and Archiving Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Quickly at hand (w1) | Low costs of keeping (w1) | Little harm when data leaks (w1) | Can still answer new questions (w1) | Little work (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Old Data Kept in Place]] | 5 | 2 | 1 | 5 | 4 | 68.0% |
| [[Separate Archive]] | 2 | 4 | 3 | 4 | 2 | 60.0% |
| [[Anonymisation]] | 4 | 5 | 4 | 2 | 2 | 68.0% |
| [[Deletion on Schedule]] | 1 | 5 | 5 | 1 | 3 | 60.0% |

Why these scores:

- **[[Old Data Kept in Place]]**
    - Quickly at hand, 5: Users find it in the same system.
    - Low costs of keeping, 2: Stays on expensive storage.
    - Little harm when data leaks, 1: Everything is still there, within reach of many.
    - Can still answer new questions, 5: All details are kept.
    - Little work, 4: Divide the data once, then remove a part each year.
- **[[Separate Archive]]**
    - Quickly at hand, 2: Fetching can take hours.
    - Low costs of keeping, 4: Cheap storage, but fetching costs money.
    - Little harm when data leaks, 3: Everything is still there, but few can reach it.
    - Can still answer new questions, 4: All details, if it can still be read and understood.
    - Little work, 2: Moving, checking, and keeping it readable for years.
- **[[Anonymisation]]**
    - Quickly at hand, 4: Totals are small and easy to use.
    - Low costs of keeping, 5: Little is left to keep.
    - Little harm when data leaks, 4: Nobody can be recognised, if it was tested well.
    - Can still answer new questions, 2: Only questions that the totals can answer.
    - Little work, 2: Testing whether nobody can be recognised is hard.
- **[[Deletion on Schedule]]**
    - Quickly at hand, 1: It is gone.
    - Low costs of keeping, 5: Nothing to keep.
    - Little harm when data leaks, 5: What is gone cannot leak.
    - Can still answer new questions, 1: Nothing is left.
    - Little work, 3: Easy in one system, more work with many copies.

Named by the decision tree, without a score here: [[Legal Hold]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Retention and Archiving Scoring Model" --weight access=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
