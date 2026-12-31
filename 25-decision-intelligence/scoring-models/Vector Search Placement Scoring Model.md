---
id: DA-SCM-0028
type: scoring-model
title: Vector Search Placement Scoring Model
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
summary: Comparison of places for vectors on exact words, being up to date, growth, extra systems and start.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: words
    name: Finds exact words and codes too
    weight: 1
  - id: fresh
    name: Always up to date
    weight: 1
  - id: growth
    name: Room to grow
    weight: 1
  - id: systems
    name: Few extra systems
    weight: 1
  - id: start
    name: Quick to start
    weight: 1
  options:
  - option: '[[Compare All Vectors]]'
    scores:
      words: 1
      fresh: 2
      growth: 1
      systems: 5
      start: 5
    because:
      words: "Only by meaning, unless you build the rest."
      fresh: "Calculated again after a change."
      growth: "Slower with each passage."
      systems: "A file is enough."
      start: "A small program."
  - option: '[[Vectors in the Existing Database]]'
    scores:
      words: 3
      fresh: 5
      growth: 3
      systems: 5
      start: 4
    because:
      words: "Next to the text search of the database."
      fresh: "Written together with the record."
      growth: "Until the database gets too busy."
      systems: "The database that you have."
      start: "A column and a job."
  - option: '[[Vectors in the Search Index]]'
    scores:
      words: 5
      fresh: 3
      growth: 4
      systems: 3
      start: 3
    because:
      words: "Made to combine both."
      fresh: "A copy that runs a little behind."
      growth: "Spreads over several servers."
      systems: "None extra if you already have one."
      start: "Fill and tune an index."
  - option: '[[Separate Vector Database]]'
    scores:
      words: 3
      fresh: 3
      growth: 5
      systems: 1
      start: 2
    because:
      words: "Some products also search on words."
      fresh: "A copy that runs a little behind."
      growth: "Made for very large numbers."
      systems: "A new system to run and secure."
      start: "Set up, fill and connect."
assesses:
- '[[Compare All Vectors]]'
- '[[Vectors in the Existing Database]]'
- '[[Vectors in the Search Index]]'
- '[[Separate Vector Database]]'
supports:
- '[[Select Vector Search Placement]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Vector Search Placement Scoring Model

## Purpose

Make the trade-offs between places for vectors explicit. The [[Vector Search Placement Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Finds exact words and codes too (w1) | Always up to date (w1) | Room to grow (w1) | Few extra systems (w1) | Quick to start (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Compare All Vectors]] | 1 | 2 | 1 | 5 | 5 | 56.0% |
| [[Vectors in the Existing Database]] | 3 | 5 | 3 | 5 | 4 | 80.0% |
| [[Vectors in the Search Index]] | 5 | 3 | 4 | 3 | 3 | 72.0% |
| [[Separate Vector Database]] | 3 | 3 | 5 | 1 | 2 | 56.0% |

Why these scores:

- **[[Compare All Vectors]]**
    - Finds exact words and codes too, 1: Only by meaning, unless you build the rest.
    - Always up to date, 2: Calculated again after a change.
    - Room to grow, 1: Slower with each passage.
    - Few extra systems, 5: A file is enough.
    - Quick to start, 5: A small program.
- **[[Vectors in the Existing Database]]**
    - Finds exact words and codes too, 3: Next to the text search of the database.
    - Always up to date, 5: Written together with the record.
    - Room to grow, 3: Until the database gets too busy.
    - Few extra systems, 5: The database that you have.
    - Quick to start, 4: A column and a job.
- **[[Vectors in the Search Index]]**
    - Finds exact words and codes too, 5: Made to combine both.
    - Always up to date, 3: A copy that runs a little behind.
    - Room to grow, 4: Spreads over several servers.
    - Few extra systems, 3: None extra if you already have one.
    - Quick to start, 3: Fill and tune an index.
- **[[Separate Vector Database]]**
    - Finds exact words and codes too, 3: Some products also search on words.
    - Always up to date, 3: A copy that runs a little behind.
    - Room to grow, 5: Made for very large numbers.
    - Few extra systems, 1: A new system to run and secure.
    - Quick to start, 2: Set up, fill and connect.

Named by the decision tree, without a score here: [[Search Index]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Vector Search Placement Scoring Model" --weight words=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
