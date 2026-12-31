---
id: DA-SCM-0009
type: scoring-model
title: Data Processing Style Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/185", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
summary: Comparison of batch, small batches and streaming on delay, correct results, repair, skills and running cost.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: delay
    name: Short delay
    weight: 1
  - id: correctness
    name: Correct results without extra work
    weight: 1
  - id: repair
    name: Easy to repeat after a mistake
    weight: 1
  - id: skills
    name: Fits common skills
    weight: 1
  - id: operations
    name: Low effort to run
    weight: 1
  options:
  - option: '[[Batch Extract-Transform-Load]]'
    scores:
      delay: 1
      correctness: 4
      repair: 5
      skills: 5
      operations: 4
    because:
      delay: "The result is as old as the last run."
      correctness: "Works on a whole set of data, but records that arrive late are missed until a later run."
      repair: "Run the job again."
      skills: "The best-known way of processing data."
      operations: "Runs at fixed times, mostly at night."
  - option: '[[Micro-Batch Processing]]'
    scores:
      delay: 3
      correctness: 4
      repair: 4
      skills: 4
      operations: 3
    because:
      delay: "A few minutes."
      correctness: "Late records need attention."
      repair: "Repeat the failed run, if runs do not overlap."
      skills: "Uses the same skills as batch."
      operations: "Many runs a day have to be watched."
  - option: '[[Stream Processing]]'
    scores:
      delay: 5
      correctness: 2
      repair: 2
      skills: 2
      operations: 1
    because:
      delay: "Seconds or less."
      correctness: "Late, repeated and unordered events must be handled."
      repair: "Needs stored events and a careful restart."
      skills: "Few teams have experience with it."
      operations: "Always on, so it needs support at any hour."
assesses:
- '[[Batch Extract-Transform-Load]]'
- '[[Micro-Batch Processing]]'
- '[[Stream Processing]]'
supports:
- '[[Select Data Processing Style]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Data Processing Style Scoring Model

## Purpose

Make the trade-offs between ways to process new data explicit. The [[Data Processing Style Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Short delay (w1) | Correct results without extra work (w1) | Easy to repeat after a mistake (w1) | Fits common skills (w1) | Low effort to run (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Batch Extract-Transform-Load]] | 1 | 4 | 5 | 5 | 4 | 76.0% |
| [[Micro-Batch Processing]] | 3 | 4 | 4 | 4 | 3 | 72.0% |
| [[Stream Processing]] | 5 | 2 | 2 | 2 | 1 | 48.0% |

Why these scores:

- **[[Batch Extract-Transform-Load]]**
    - Short delay, 1: The result is as old as the last run.
    - Correct results without extra work, 4: Works on a whole set of data, but records that arrive late are missed until a later run.
    - Easy to repeat after a mistake, 5: Run the job again.
    - Fits common skills, 5: The best-known way of processing data.
    - Low effort to run, 4: Runs at fixed times, mostly at night.
- **[[Micro-Batch Processing]]**
    - Short delay, 3: A few minutes.
    - Correct results without extra work, 4: Late records need attention.
    - Easy to repeat after a mistake, 4: Repeat the failed run, if runs do not overlap.
    - Fits common skills, 4: Uses the same skills as batch.
    - Low effort to run, 3: Many runs a day have to be watched.
- **[[Stream Processing]]**
    - Short delay, 5: Seconds or less.
    - Correct results without extra work, 2: Late, repeated and unordered events must be handled.
    - Easy to repeat after a mistake, 2: Needs stored events and a careful restart.
    - Fits common skills, 2: Few teams have experience with it.
    - Low effort to run, 1: Always on, so it needs support at any hour.

Named by the decision tree, without a score here: [[Data Contract]], [[Event-Driven Integration]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Data Processing Style Scoring Model" --weight delay=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
