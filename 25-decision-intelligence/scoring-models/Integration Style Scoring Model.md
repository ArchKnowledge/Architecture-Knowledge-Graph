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
version: 0.4.1
created: 2026-12-23
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/231", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The reviewer was shown the new scores and two totals."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.4.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/251", note: "Prepared by an AI assistant. Verdict: good, given on a description. The highest and lowest scores of the new option were shown to the reviewer, without the reasons."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.4.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/273", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of integration styles on fresh data, load on the source, history, business meaning, changes to the source application, effort, and whether it works when the source is down.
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
  - id: independence
    name: Works when the source is down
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
      independence: 4
    because:
      freshness: "The data is as old as the last run."
      source_load: "Reads large sets, but outside busy hours."
      history: "Every load can be kept; changes between two loads are lost."
      meaning: "Delivers the tables of the source; meaning is added in the transformation."
      source_change: "Needs read access only."
      effort: "Simple, easy to restart and to reconcile."
      independence: "The receiver has its own copy, as old as the last run."
  - option: '[[Micro-Batch Processing]]'
    scores:
      freshness: 3
      source_load: 2
      history: 3
      meaning: 2
      source_change: 4
      effort: 3
      independence: 4
    because:
      freshness: "The data is some minutes old."
      source_load: "Reads the source every few minutes, also in busy hours."
      history: "Every load can be kept; changes between two loads are lost."
      meaning: "Delivers the tables of the source; meaning is added in the transformation."
      source_change: "Needs read access only."
      effort: "Works like batch, but each run has to be finished before the next one starts."
      independence: "The receiver has its own copy, some minutes old."
  - option: '[[Change Data Capture]]'
    scores:
      freshness: 5
      source_load: 4
      history: 4
      meaning: 1
      source_change: 4
      effort: 2
      independence: 4
    because:
      freshness: "Changes arrive shortly after they happen."
      source_load: "Reads the log instead of the tables."
      history: "Passes on every row change, including deletes; the target has to keep them."
      meaning: "Shows which rows changed, not why, in the structure of the source tables."
      source_change: "The application stays as it is, but the database must give access to its log."
      effort: "Needs a connector, monitoring and repair after gaps."
      independence: "The receiver has its own copy; changes wait until the source is back."
  - option: '[[Event-Driven Integration]]'
    scores:
      freshness: 5
      source_load: 4
      history: 3
      meaning: 5
      source_change: 2
      effort: 2
      independence: 4
    because:
      freshness: "Events are passed on as they happen."
      source_load: "Consumers read the channel, not the operational tables."
      history: "A log keeps events for as long as it is set up to; the receiver has to keep them for longer."
      meaning: "An event says what happened in business terms."
      source_change: "The application has to publish the events."
      effort: "Needs a channel, agreements on events, and receivers that can handle a message twice."
      independence: "The receiver works on with what it has kept; new events wait until the source is back."
  - option: '[[Data Virtualization]]'
    scores:
      freshness: 5
      source_load: 1
      history: 1
      meaning: 3
      source_change: 4
      effort: 4
      independence: 1
    because:
      freshness: "Reads the source at the moment of the question."
      source_load: "Every question runs on the source systems."
      history: "Shows only what the source still has."
      meaning: "The view can add shared names and definitions."
      source_change: "Needs read access only."
      effort: "Quick to set up; there are no copies to manage, unless you use a cache."
      independence: "Without the source there is no answer."
  - option: '[[Small Job by Hand]]'
    only_when:
    - fact: integration.rare_and_small
      equals: true
    scores:
      freshness: 1
      source_load: 5
      history: 2
      meaning: 3
      source_change: 5
      effort: 4
      independence: 4
    because:
      freshness: "As old as the last time that somebody did it."
      source_load: "One small export, a few times a year."
      history: "Only if each export is kept, with its date."
      meaning: "The person can explain the figures and add a note."
      source_change: "Uses the screens and exports that are already there."
      effort: "Nothing to build or run, but the same work again each time."
      independence: "The receiver has its own copy, as old as the last time."
assesses:
- '[[Batch Extract-Transform-Load]]'
- '[[Micro-Batch Processing]]'
- '[[Change Data Capture]]'
- '[[Event-Driven Integration]]'
- '[[Data Virtualization]]'
- '[[Small Job by Hand]]'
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
| Option | Fresh data (w1) | Low load on the source (w1) | Keeps history (w1) | Carries business meaning (w1) | No change to the source application (w1) | Low effort to build and run (w1) | Works when the source is down (w1) | Weighted |
|---|---|---|---|---|---|---|---|---|
| [[Batch Extract-Transform-Load]] | 1 | 3 | 3 | 2 | 4 | 4 | 4 | 60.0% |
| [[Micro-Batch Processing]] | 3 | 2 | 3 | 2 | 4 | 3 | 4 | 60.0% |
| [[Change Data Capture]] | 5 | 4 | 4 | 1 | 4 | 2 | 4 | 68.6% |
| [[Event-Driven Integration]] | 5 | 4 | 3 | 5 | 2 | 2 | 4 | 71.4% |
| [[Data Virtualization]] | 5 | 1 | 1 | 3 | 4 | 4 | 1 | 54.3% |
| [[Small Job by Hand]] | 1 | 5 | 2 | 3 | 5 | 4 | 4 | 68.6% |

Why these scores:

- **[[Batch Extract-Transform-Load]]**
    - Fresh data, 1: The data is as old as the last run.
    - Low load on the source, 3: Reads large sets, but outside busy hours.
    - Keeps history, 3: Every load can be kept; changes between two loads are lost.
    - Carries business meaning, 2: Delivers the tables of the source; meaning is added in the transformation.
    - No change to the source application, 4: Needs read access only.
    - Low effort to build and run, 4: Simple, easy to restart and to reconcile.
    - Works when the source is down, 4: The receiver has its own copy, as old as the last run.
- **[[Micro-Batch Processing]]**
    - Fresh data, 3: The data is some minutes old.
    - Low load on the source, 2: Reads the source every few minutes, also in busy hours.
    - Keeps history, 3: Every load can be kept; changes between two loads are lost.
    - Carries business meaning, 2: Delivers the tables of the source; meaning is added in the transformation.
    - No change to the source application, 4: Needs read access only.
    - Low effort to build and run, 3: Works like batch, but each run has to be finished before the next one starts.
    - Works when the source is down, 4: The receiver has its own copy, some minutes old.
- **[[Change Data Capture]]**
    - Fresh data, 5: Changes arrive shortly after they happen.
    - Low load on the source, 4: Reads the log instead of the tables.
    - Keeps history, 4: Passes on every row change, including deletes; the target has to keep them.
    - Carries business meaning, 1: Shows which rows changed, not why, in the structure of the source tables.
    - No change to the source application, 4: The application stays as it is, but the database must give access to its log.
    - Low effort to build and run, 2: Needs a connector, monitoring and repair after gaps.
    - Works when the source is down, 4: The receiver has its own copy; changes wait until the source is back.
- **[[Event-Driven Integration]]**
    - Fresh data, 5: Events are passed on as they happen.
    - Low load on the source, 4: Consumers read the channel, not the operational tables.
    - Keeps history, 3: A log keeps events for as long as it is set up to; the receiver has to keep them for longer.
    - Carries business meaning, 5: An event says what happened in business terms.
    - No change to the source application, 2: The application has to publish the events.
    - Low effort to build and run, 2: Needs a channel, agreements on events, and receivers that can handle a message twice.
    - Works when the source is down, 4: The receiver works on with what it has kept; new events wait until the source is back.
- **[[Data Virtualization]]**
    - Fresh data, 5: Reads the source at the moment of the question.
    - Low load on the source, 1: Every question runs on the source systems.
    - Keeps history, 1: Shows only what the source still has.
    - Carries business meaning, 3: The view can add shared names and definitions.
    - No change to the source application, 4: Needs read access only.
    - Low effort to build and run, 4: Quick to set up; there are no copies to manage, unless you use a cache.
    - Works when the source is down, 1: Without the source there is no answer.
- **[[Small Job by Hand]]**
    - Fresh data, 1: As old as the last time that somebody did it.
    - Low load on the source, 5: One small export, a few times a year.
    - Keeps history, 2: Only if each export is kept, with its date.
    - Carries business meaning, 3: The person can explain the figures and add a note.
    - No change to the source application, 5: Uses the screens and exports that are already there.
    - Low effort to build and run, 4: Nothing to build or run, but the same work again each time.
    - Works when the source is down, 4: The receiver has its own copy, as old as the last time.

Only in some situations:

- **[[Small Job by Hand]]** takes part only when: Is the data needed only a few times a year, and is it so little that one person can copy and check it within an hour or two? → yes

Named by the decision tree, without a score here: [[Data Contract]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Integration Style Scoring Model" --weight freshness=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
