---
id: DA-SCM-0024
type: scoring-model
title: Data Sharing Scoring Model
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
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/191", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/273", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of ways to share data with other organisations on control, freshness, ease for the partner, how little is shown and work.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: control
    name: Control after delivery
    weight: 1
  - id: fresh
    name: Up-to-date data
    weight: 1
  - id: easy
    name: Easy for a new partner
    weight: 1
  - id: little
    name: Shows as little as possible
    weight: 1
  - id: effort
    name: Little work
    weight: 1
  options:
  - option: '[[File Exchange]]'
    scores:
      control: 1
      fresh: 2
      easy: 5
      little: 2
      effort: 4
    because:
      control: "A complete copy is outside."
      fresh: "As old as the last file."
      easy: "Everyone can read a file."
      little: "The whole set, unless you leave fields out."
      effort: "Making, placing and checking a file."
  - option: '[[Partner Interface]]'
    scores:
      control: 4
      fresh: 5
      easy: 3
      little: 4
      effort: 2
    because:
      control: "You see each question and can stop access."
      fresh: "Each answer is current."
      easy: "The partner has to build a connection."
      little: "One item per question."
      effort: "A service that must always be available."
  - option: '[[Live Data Share]]'
    scores:
      control: 3
      fresh: 5
      easy: 2
      little: 3
      effort: 4
    because:
      control: "Access can end, but you cannot take back what the partner saved."
      fresh: "The partner reads the present data, unless they get a copy in another region or cloud."
      easy: "Only with technology that fits."
      little: "All records in the chosen part."
      effort: "A view and a right to read."
  - option: '[[Data Clean Room]]'
    scores:
      control: 5
      fresh: 3
      easy: 1
      little: 5
      effort: 2
    because:
      control: "Only approved results come out."
      fresh: "As recent as the data that both sides bring in."
      easy: "Both sides have to prepare a lot."
      little: "No separate records."
      effort: "Rules, questions and tests for each case."
  - option: '[[Data Space]]'
    scores:
      control: 3
      fresh: 4
      easy: 3
      little: 3
      effort: 1
    because:
      control: "Conditions are recorded, but hard to check."
      fresh: "Members get the data from the source."
      easy: "Join once, and then share with many."
      little: "Depends on the conditions of each member."
      effort: "Rules, members and technology have to be set up."
assesses:
- '[[File Exchange]]'
- '[[Partner Interface]]'
- '[[Live Data Share]]'
- '[[Data Clean Room]]'
- '[[Data Space]]'
supports:
- '[[Select Data Sharing Between Organisations]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Data Sharing Scoring Model

## Purpose

Make the trade-offs between ways to give another organisation data explicit. The [[Data Sharing Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Control after delivery (w1) | Up-to-date data (w1) | Easy for a new partner (w1) | Shows as little as possible (w1) | Little work (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[File Exchange]] | 1 | 2 | 5 | 2 | 4 | 56.0% |
| [[Partner Interface]] | 4 | 5 | 3 | 4 | 2 | 72.0% |
| [[Live Data Share]] | 3 | 5 | 2 | 3 | 4 | 68.0% |
| [[Data Clean Room]] | 5 | 3 | 1 | 5 | 2 | 64.0% |
| [[Data Space]] | 3 | 4 | 3 | 3 | 1 | 56.0% |

Why these scores:

- **[[File Exchange]]**
    - Control after delivery, 1: A complete copy is outside.
    - Up-to-date data, 2: As old as the last file.
    - Easy for a new partner, 5: Everyone can read a file.
    - Shows as little as possible, 2: The whole set, unless you leave fields out.
    - Little work, 4: Making, placing and checking a file.
- **[[Partner Interface]]**
    - Control after delivery, 4: You see each question and can stop access.
    - Up-to-date data, 5: Each answer is current.
    - Easy for a new partner, 3: The partner has to build a connection.
    - Shows as little as possible, 4: One item per question.
    - Little work, 2: A service that must always be available.
- **[[Live Data Share]]**
    - Control after delivery, 3: Access can end, but you cannot take back what the partner saved.
    - Up-to-date data, 5: The partner reads the present data, unless they get a copy in another region or cloud.
    - Easy for a new partner, 2: Only with technology that fits.
    - Shows as little as possible, 3: All records in the chosen part.
    - Little work, 4: A view and a right to read.
- **[[Data Clean Room]]**
    - Control after delivery, 5: Only approved results come out.
    - Up-to-date data, 3: As recent as the data that both sides bring in.
    - Easy for a new partner, 1: Both sides have to prepare a lot.
    - Shows as little as possible, 5: No separate records.
    - Little work, 2: Rules, questions and tests for each case.
- **[[Data Space]]**
    - Control after delivery, 3: Conditions are recorded, but hard to check.
    - Up-to-date data, 4: Members get the data from the source.
    - Easy for a new partner, 3: Join once, and then share with many.
    - Shows as little as possible, 3: Depends on the conditions of each member.
    - Little work, 1: Rules, members and technology have to be set up.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Data Sharing Scoring Model" --weight control=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
