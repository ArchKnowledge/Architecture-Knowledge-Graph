---
id: DA-SCM-0011
type: scoring-model
title: Data Ownership Model Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.2
created: 2026-12-23
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/231", note: "Prepared by an AI assistant. Verdict: good, without changes. All scores were shown to the reviewer, without the reasons."}
summary: Comparison of a central data team, a central team with embedded specialists, and federated ownership on speed, knowledge, consistency, skills and effort to start.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: speed
    name: Quick when demand grows
    weight: 1
  - id: knowledge
    name: Knowledge of the data
    weight: 1
  - id: consistency
    name: Data fits together
    weight: 1
  - id: skills
    name: Needs few specialists
    weight: 1
  - id: start
    name: Easy to start
    weight: 1
  options:
  - option: '[[Central Data Team]]'
    scores:
      speed: 2
      knowledge: 2
      consistency: 4
      skills: 4
      start: 4
    because:
      speed: "All requests wait in one queue."
      knowledge: "The team has to ask the business."
      consistency: "One team, one way of working."
      skills: "Specialists are in one place."
      start: "Needs one team and one budget."
  - option: '[[Central Team with Embedded Specialists]]'
    scores:
      speed: 3
      knowledge: 4
      consistency: 4
      skills: 2
      start: 3
    because:
      speed: "Departments have their own contact, but the team stays one team."
      knowledge: "The specialists learn the data in the department."
      consistency: "One team and one way of working, if the specialists keep to it."
      skills: "Needs enough people to give departments their own specialist."
      start: "The team exists already; its people get another place to work."
  - option: '[[Federated Data Ownership]]'
    scores:
      speed: 4
      knowledge: 5
      consistency: 3
      skills: 1
      start: 1
    because:
      speed: "Teams work side by side."
      knowledge: "The people who know the data deliver it."
      consistency: "Only if shared rules are kept."
      skills: "Every team needs its own."
      start: "Changes tasks and budgets across the organisation."
assesses:
- '[[Central Data Team]]'
- '[[Central Team with Embedded Specialists]]'
- '[[Federated Data Ownership]]'
supports:
- '[[Select Data Ownership Model]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Data Ownership Model Scoring Model

## Purpose

Make the trade-offs between ways to organise data work explicit. The [[Data Ownership Model Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Quick when demand grows (w1) | Knowledge of the data (w1) | Data fits together (w1) | Needs few specialists (w1) | Easy to start (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Central Data Team]] | 2 | 2 | 4 | 4 | 4 | 64.0% |
| [[Central Team with Embedded Specialists]] | 3 | 4 | 4 | 2 | 3 | 64.0% |
| [[Federated Data Ownership]] | 4 | 5 | 3 | 1 | 1 | 56.0% |

Why these scores:

- **[[Central Data Team]]**
    - Quick when demand grows, 2: All requests wait in one queue.
    - Knowledge of the data, 2: The team has to ask the business.
    - Data fits together, 4: One team, one way of working.
    - Needs few specialists, 4: Specialists are in one place.
    - Easy to start, 4: Needs one team and one budget.
- **[[Central Team with Embedded Specialists]]**
    - Quick when demand grows, 3: Departments have their own contact, but the team stays one team.
    - Knowledge of the data, 4: The specialists learn the data in the department.
    - Data fits together, 4: One team and one way of working, if the specialists keep to it.
    - Needs few specialists, 2: Needs enough people to give departments their own specialist.
    - Easy to start, 3: The team exists already; its people get another place to work.
- **[[Federated Data Ownership]]**
    - Quick when demand grows, 4: Teams work side by side.
    - Knowledge of the data, 5: The people who know the data deliver it.
    - Data fits together, 3: Only if shared rules are kept.
    - Needs few specialists, 1: Every team needs its own.
    - Easy to start, 1: Changes tasks and budgets across the organisation.

Named by the decision tree, without a score here: [[Data Contract]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Data Ownership Model Scoring Model" --weight speed=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about. Working without a data team is not in this table, because there is nothing to compare: the decision tree asks about it.
