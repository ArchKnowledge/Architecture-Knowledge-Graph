---
id: DA-SCM-0002
type: scoring-model
title: Integration Style Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-23
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-22
sources: []
evidence: []
summary: Comparison of integration styles on fresh data, load on the source, history, business meaning, changes to the source application and effort.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: freshness
    name: Fresh data
    weight: 1
  - id: source_load
    name: Low load on the source
    weight: 1
  - id: history
    name: Keeps history
    weight: 1
  - id: meaning
    name: Carries business meaning
    weight: 1
  - id: source_change
    name: No change to the source application
    weight: 1
  - id: effort
    name: Low effort to build and run
    weight: 1
  options:
  - option: '[[Batch Extract-Transform-Load]]'
    scores:
      freshness: 1
      source_load: 3
      history: 3
      meaning: 2
      source_change: 4
      effort: 4
    because:
      freshness: "The data is as old as the last run."
      source_load: "Reads large sets, but outside busy hours."
      history: "Every load can be kept; changes between two loads are lost."
      meaning: "Delivers the tables of the source; meaning is added in the transformation."
      source_change: "Needs read access only."
      effort: "Simple, easy to restart and to reconcile."
  - option: '[[Change Data Capture]]'
    scores:
      freshness: 5
      source_load: 4
      history: 4
      meaning: 1
      source_change: 4
      effort: 2
    because:
      freshness: "Changes arrive shortly after they happen."
      source_load: "Reads the log instead of the tables."
      history: "Passes on every row change, including deletes; the target has to keep them."
      meaning: "Shows which rows changed, not why, in the structure of the source tables."
      source_change: "The application stays as it is, but the database must give access to its log."
      effort: "Needs a connector, monitoring and repair after gaps."
  - option: '[[Event Sourcing]]'
    scores:
      freshness: 5
      source_load: 4
      history: 5
      meaning: 5
      source_change: 1
      effort: 1
    because:
      freshness: "Events can be passed on as they happen."
      source_load: "Consumers read the events, not the operational tables."
      history: "All events are kept and can be replayed."
      meaning: "An event says what happened in business terms."
      source_change: "The application has to be designed around events."
      effort: "Needs event design, versions and projections."
  - option: '[[Data Virtualization]]'
    scores:
      freshness: 5
      source_load: 1
      history: 1
      meaning: 3
      source_change: 4
      effort: 4
    because:
      freshness: "Reads the source at the moment of the question."
      source_load: "Every question runs on the source systems."
      history: "Shows only what the source still has."
      meaning: "The view can add shared names and definitions."
      source_change: "Needs read access only."
      effort: "Quick to set up; there are no copies to manage."
assesses:
- '[[Batch Extract-Transform-Load]]'
- '[[Change Data Capture]]'
- '[[Event Sourcing]]'
- '[[Data Virtualization]]'
supports:
- '[[Select Data Integration Style]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Integration Style Scoring Model

## Purpose

Make the trade-offs between integration styles explicit. The [[Data Integration Pattern Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Fresh data (w1) | Low load on the source (w1) | Keeps history (w1) | Carries business meaning (w1) | No change to the source application (w1) | Low effort to build and run (w1) | Weighted |
|---|---|---|---|---|---|---|---|
| [[Batch Extract-Transform-Load]] | 1 | 3 | 3 | 2 | 4 | 4 | 56.7% |
| [[Change Data Capture]] | 5 | 4 | 4 | 1 | 4 | 2 | 66.7% |
| [[Event Sourcing]] | 5 | 4 | 5 | 5 | 1 | 1 | 70.0% |
| [[Data Virtualization]] | 5 | 1 | 1 | 3 | 4 | 4 | 60.0% |

Why these scores:

- **[[Batch Extract-Transform-Load]]**
    - Fresh data, 1: The data is as old as the last run.
    - Low load on the source, 3: Reads large sets, but outside busy hours.
    - Keeps history, 3: Every load can be kept; changes between two loads are lost.
    - Carries business meaning, 2: Delivers the tables of the source; meaning is added in the transformation.
    - No change to the source application, 4: Needs read access only.
    - Low effort to build and run, 4: Simple, easy to restart and to reconcile.
- **[[Change Data Capture]]**
    - Fresh data, 5: Changes arrive shortly after they happen.
    - Low load on the source, 4: Reads the log instead of the tables.
    - Keeps history, 4: Passes on every row change, including deletes; the target has to keep them.
    - Carries business meaning, 1: Shows which rows changed, not why, in the structure of the source tables.
    - No change to the source application, 4: The application stays as it is, but the database must give access to its log.
    - Low effort to build and run, 2: Needs a connector, monitoring and repair after gaps.
- **[[Event Sourcing]]**
    - Fresh data, 5: Events can be passed on as they happen.
    - Low load on the source, 4: Consumers read the events, not the operational tables.
    - Keeps history, 5: All events are kept and can be replayed.
    - Carries business meaning, 5: An event says what happened in business terms.
    - No change to the source application, 1: The application has to be designed around events.
    - Low effort to build and run, 1: Needs event design, versions and projections.
- **[[Data Virtualization]]**
    - Fresh data, 5: Reads the source at the moment of the question.
    - Low load on the source, 1: Every question runs on the source systems.
    - Keeps history, 1: Shows only what the source still has.
    - Carries business meaning, 3: The view can add shared names and definitions.
    - No change to the source application, 4: Needs read access only.
    - Low effort to build and run, 4: Quick to set up; there are no copies to manage.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. No architect has reviewed them yet.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Integration Style Scoring Model" --weight freshness=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
