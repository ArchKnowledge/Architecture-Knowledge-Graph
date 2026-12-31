---
id: DA-SCM-0029
type: scoring-model
title: Application Division Scoring Model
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
summary: Comparison of ways to divide an application on teams, growth, running, borders and data.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: teams
    name: Teams can release on their own
    weight: 1
  - id: growth
    name: Parts can grow apart
    weight: 1
  - id: run
    name: Simple to run
    weight: 1
  - id: borders
    name: Easy to move a border
    weight: 1
  - id: data
    name: Data stays consistent
    weight: 1
  options:
  - option: '[[One Application with Modules]]'
    scores:
      teams: 2
      growth: 2
      run: 5
      borders: 4
      data: 5
    because:
      teams: "One common release, though it can be daily."
      growth: "All parts grow together."
      run: "One thing to release and watch."
      borders: "Moving code inside one application."
      data: "One transaction can cover everything."
  - option: '[[One Part as a Separate Service]]'
    scores:
      teams: 3
      growth: 4
      run: 3
      borders: 3
      data: 4
    because:
      teams: "Only for the part that was split off."
      growth: "The busy part grows alone."
      run: "Two things, and a call that can fail."
      borders: "Easy inside, harder around the service."
      data: "Only one border to guard."
  - option: '[[Separate Services per Domain]]'
    scores:
      teams: 5
      growth: 5
      run: 1
      borders: 1
      data: 2
    because:
      teams: "Each team at its own moment."
      growth: "Each service apart."
      run: "Many things to set up, watch and secure."
      borders: "Code, data and teams have to move."
      data: "No common transaction between services."
assesses:
- '[[One Application with Modules]]'
- '[[One Part as a Separate Service]]'
- '[[Separate Services per Domain]]'
supports:
- '[[Select One Application or Separate Services]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Application Division Scoring Model

## Purpose

Make the trade-offs between ways to divide an application explicit. The [[Application Division Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Teams can release on their own (w1) | Parts can grow apart (w1) | Simple to run (w1) | Easy to move a border (w1) | Data stays consistent (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[One Application with Modules]] | 2 | 2 | 5 | 4 | 5 | 72.0% |
| [[One Part as a Separate Service]] | 3 | 4 | 3 | 3 | 4 | 68.0% |
| [[Separate Services per Domain]] | 5 | 5 | 1 | 1 | 2 | 56.0% |

Why these scores:

- **[[One Application with Modules]]**
    - Teams can release on their own, 2: One common release, though it can be daily.
    - Parts can grow apart, 2: All parts grow together.
    - Simple to run, 5: One thing to release and watch.
    - Easy to move a border, 4: Moving code inside one application.
    - Data stays consistent, 5: One transaction can cover everything.
- **[[One Part as a Separate Service]]**
    - Teams can release on their own, 3: Only for the part that was split off.
    - Parts can grow apart, 4: The busy part grows alone.
    - Simple to run, 3: Two things, and a call that can fail.
    - Easy to move a border, 3: Easy inside, harder around the service.
    - Data stays consistent, 4: Only one border to guard.
- **[[Separate Services per Domain]]**
    - Teams can release on their own, 5: Each team at its own moment.
    - Parts can grow apart, 5: Each service apart.
    - Simple to run, 1: Many things to set up, watch and secure.
    - Easy to move a border, 1: Code, data and teams have to move.
    - Data stays consistent, 2: No common transaction between services.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Application Division Scoring Model" --weight teams=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
