---
id: DA-SCM-0025
type: scoring-model
title: Pipeline Orchestration Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/189", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/243", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw the scores of the new option, without the reasons."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of ways to start pipeline steps on order, overview, repair, early results and maintenance.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: order
    name: Steps run in the right order
    weight: 1
  - id: overview
    name: One overview
    weight: 1
  - id: repair
    name: Easy to repair after a failure
    weight: 1
  - id: early
    name: Results are early
    weight: 1
  - id: effort
    name: Little to maintain
    weight: 1
  options:
  - option: '[[Separate Timers]]'
    scores:
      order: 1
      overview: 1
      repair: 2
      early: 2
      effort: 5
    because:
      order: "Only the clock connects jobs."
      overview: "Each job stands alone."
      repair: "By hand, job by job."
      early: "Waits for the set time, also when all is ready."
      effort: "Every system can do it."
  - option: '[[Workflow Inside the Platform]]'
    scores:
      order: 4
      overview: 3
      repair: 4
      early: 3
      effort: 4
    because:
      order: "The order is stated, inside one platform."
      overview: "Everything in the platform, nothing outside it."
      repair: "Run again from the failed step."
      early: "Each step follows at once; the first waits for its time."
      effort: "Part of what you already run."
  - option: '[[Separate Orchestrator]]'
    scores:
      order: 5
      overview: 5
      repair: 5
      early: 3
      effort: 1
    because:
      order: "The order is stated across all tools."
      overview: "All steps in all tools."
      repair: "Run one step or an old period again."
      early: "Each step follows at once; the first waits for its time."
      effort: "An extra system that everything depends on."
  - option: '[[Start When Data Arrives]]'
    scores:
      order: 3
      overview: 2
      repair: 3
      early: 5
      effort: 3
    because:
      order: "Each step follows its input, but nobody states the whole."
      overview: "Hard to see what will run today."
      repair: "Send the start signal again."
      early: "Starts as soon as the data is complete."
      effort: "Signals, checks and a latest moment for each data set."
  - option: '[[One Script for All Steps]]'
    scores:
      order: 4
      overview: 2
      repair: 3
      early: 3
      effort: 4
    because:
      order: "Written down in the script."
      overview: "Only its own steps, in its own log."
      repair: "Run the whole script again."
      early: "Each step follows at once; the first waits for its time."
      effort: "One script, one timer and one message."
assesses:
- '[[One Script for All Steps]]'
- '[[Separate Timers]]'
- '[[Workflow Inside the Platform]]'
- '[[Separate Orchestrator]]'
- '[[Start When Data Arrives]]'
supports:
- '[[Select Pipeline Orchestration]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Pipeline Orchestration Scoring Model

## Purpose

Make the trade-offs between ways to start the steps of a pipeline explicit. The [[Pipeline Orchestration Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Steps run in the right order (w1) | One overview (w1) | Easy to repair after a failure (w1) | Results are early (w1) | Little to maintain (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Separate Timers]] | 1 | 1 | 2 | 2 | 5 | 44.0% |
| [[Workflow Inside the Platform]] | 4 | 3 | 4 | 3 | 4 | 72.0% |
| [[Separate Orchestrator]] | 5 | 5 | 5 | 3 | 1 | 76.0% |
| [[Start When Data Arrives]] | 3 | 2 | 3 | 5 | 3 | 64.0% |
| [[One Script for All Steps]] | 4 | 2 | 3 | 3 | 4 | 64.0% |

Why these scores:

- **[[Separate Timers]]**
    - Steps run in the right order, 1: Only the clock connects jobs.
    - One overview, 1: Each job stands alone.
    - Easy to repair after a failure, 2: By hand, job by job.
    - Results are early, 2: Waits for the set time, also when all is ready.
    - Little to maintain, 5: Every system can do it.
- **[[Workflow Inside the Platform]]**
    - Steps run in the right order, 4: The order is stated, inside one platform.
    - One overview, 3: Everything in the platform, nothing outside it.
    - Easy to repair after a failure, 4: Run again from the failed step.
    - Results are early, 3: Each step follows at once; the first waits for its time.
    - Little to maintain, 4: Part of what you already run.
- **[[Separate Orchestrator]]**
    - Steps run in the right order, 5: The order is stated across all tools.
    - One overview, 5: All steps in all tools.
    - Easy to repair after a failure, 5: Run one step or an old period again.
    - Results are early, 3: Each step follows at once; the first waits for its time.
    - Little to maintain, 1: An extra system that everything depends on.
- **[[Start When Data Arrives]]**
    - Steps run in the right order, 3: Each step follows its input, but nobody states the whole.
    - One overview, 2: Hard to see what will run today.
    - Easy to repair after a failure, 3: Send the start signal again.
    - Results are early, 5: Starts as soon as the data is complete.
    - Little to maintain, 3: Signals, checks and a latest moment for each data set.
- **[[One Script for All Steps]]**
    - Steps run in the right order, 4: Written down in the script.
    - One overview, 2: Only its own steps, in its own log.
    - Easy to repair after a failure, 3: Run the whole script again.
    - Results are early, 3: Each step follows at once; the first waits for its time.
    - Little to maintain, 4: One script, one timer and one message.

Named by the decision tree, without a score here: [[Repeatable Load Step]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Pipeline Orchestration Scoring Model" --weight order=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
