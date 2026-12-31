---
id: DA-SCM-0007
type: scoring-model
title: Data Access Model Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-23
updated: 2026-12-30
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/185", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
summary: Comparison of role-based and attribute-based access on precision, explanation, change, required data and effort.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: precision
    name: Precise access per record
    weight: 1
  - id: explain
    name: Easy to explain and review
    weight: 1
  - id: change
    name: Follows changes without manual work
    weight: 1
  - id: prerequisites
    name: Needs little other data
    weight: 1
  - id: effort
    name: Low effort to build and run
    weight: 1
  options:
  - option: '[[Role-Based Access Control]]'
    scores:
      precision: 2
      explain: 5
      change: 2
      prerequisites: 4
      effort: 4
    because:
      precision: "A role covers a whole data set, not single records."
      explain: "A list of roles and who has them."
      change: "Someone has to change the roles when a job changes."
      prerequisites: "Needs only a list of job functions."
      effort: "Built into almost every database and platform."
  - option: '[[Attribute-Based Access Control]]'
    scores:
      precision: 5
      explain: 2
      change: 4
      prerequisites: 1
      effort: 2
    because:
      precision: "Rules look at the record, the user and the situation."
      explain: "Who can see a record has to be calculated."
      change: "Access changes when a property changes."
      prerequisites: "Needs correct properties of all users and data."
      effort: "Rules have to be written, tested and enforced in every tool."
assesses:
- '[[Role-Based Access Control]]'
- '[[Attribute-Based Access Control]]'
supports:
- '[[Select Data Access Model]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Data Access Model Scoring Model

## Purpose

Make the trade-offs between access by role and access by attributes explicit. The [[Data Access Model Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Precise access per record (w1) | Easy to explain and review (w1) | Follows changes without manual work (w1) | Needs little other data (w1) | Low effort to build and run (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Role-Based Access Control]] | 2 | 5 | 2 | 4 | 4 | 68.0% |
| [[Attribute-Based Access Control]] | 5 | 2 | 4 | 1 | 2 | 56.0% |

Why these scores:

- **[[Role-Based Access Control]]**
    - Precise access per record, 2: A role covers a whole data set, not single records.
    - Easy to explain and review, 5: A list of roles and who has them.
    - Follows changes without manual work, 2: Someone has to change the roles when a job changes.
    - Needs little other data, 4: Needs only a list of job functions.
    - Low effort to build and run, 4: Built into almost every database and platform.
- **[[Attribute-Based Access Control]]**
    - Precise access per record, 5: Rules look at the record, the user and the situation.
    - Easy to explain and review, 2: Who can see a record has to be calculated.
    - Follows changes without manual work, 4: Access changes when a property changes.
    - Needs little other data, 1: Needs correct properties of all users and data.
    - Low effort to build and run, 2: Rules have to be written, tested and enforced in every tool.

Named by the decision tree, without a score here: [[Emergency Access]], [[Relationship-Based Access Control]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Data Access Model Scoring Model" --weight precision=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
