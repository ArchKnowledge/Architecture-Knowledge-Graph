---
id: DA-SCM-0003
type: scoring-model
title: Master Data Hub Style Scoring Model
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
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-28, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/137"}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/243", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw the scores of the new option, without the reasons."}
summary: Comparison of one leading system and four master data hub styles on consistency, data quality, changes to source systems, central control and effort.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: consistency
    name: Same values in every system
    weight: 1
  - id: quality
    name: Better data quality
    weight: 1
  - id: source_change
    name: Few changes to source systems
    weight: 1
  - id: control
    name: Central control over changes
    weight: 1
  - id: effort
    name: Low effort to build and run
    weight: 1
  options:
  - option: '[[One Existing System Leads]]'
    label: One existing system leads
    outcome: leading
    scores:
      consistency: 4
      quality: 3
      source_change: 2
      control: 4
      effort: 4
    because:
      consistency: "The others have the same values, once their copy is refreshed."
      quality: "Corrected in one place, with the checks that this system happens to have."
      source_change: "The others stop editing, and need a copy."
      control: "Changed in one system only, which belongs to one department."
      effort: "No new system, only copies to the others."
  - option: '[[Master Data Hub]]'
    label: Registry style
    outcome: registry
    scores:
      consistency: 2
      quality: 2
      source_change: 5
      control: 1
      effort: 4
    because:
      consistency: "Links the records, but every system keeps its own values."
      quality: "Finds duplicates, but does not correct them in the sources."
      source_change: "The sources stay as they are."
      control: "Everyone keeps changing data in their own system."
      effort: "Stores only the index and the cross-references."
  - option: '[[Master Data Hub]]'
    label: Consolidation style
    outcome: consolidation
    scores:
      consistency: 3
      quality: 3
      source_change: 5
      control: 2
      effort: 3
    because:
      consistency: "One agreed record for reports; operational systems still differ."
      quality: "Cleans and merges in the hub, not in the sources."
      source_change: "The sources only deliver data."
      control: "The hub controls its own merged copy only."
      effort: "Needs matching, merging and rules for which value wins."
  - option: '[[Master Data Hub]]'
    label: Coexistence style
    outcome: coexistence
    scores:
      consistency: 4
      quality: 4
      source_change: 2
      control: 3
      effort: 1
    because:
      consistency: "Improvements go back to the sources, with some delay and possible conflicts."
      quality: "Corrections reach the sources as well."
      source_change: "The sources must accept updates from the hub."
      control: "Data is changed both in the hub and in the sources."
      effort: "Synchronising in two directions is complex."
  - option: '[[Master Data Hub]]'
    label: Centralized style
    outcome: centralized
    scores:
      consistency: 5
      quality: 5
      source_change: 1
      control: 5
      effort: 1
    because:
      consistency: "One place holds the values and distributes them."
      quality: "Checks apply when the data is entered."
      source_change: "Applications must take their master data from the hub."
      control: "Data is changed in the hub only."
      effort: "Applications and ways of working have to change."
assesses:
- '[[One Existing System Leads]]'
- '[[Master Data Hub]]'
supports:
- '[[Select Master Data Hub Style]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Master Data Hub Style Scoring Model

## Purpose

Make the trade-offs between styles of a [[Master Data Hub]] explicit. The [[Master Data Architecture Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Same values in every system (w1) | Better data quality (w1) | Few changes to source systems (w1) | Central control over changes (w1) | Low effort to build and run (w1) | Weighted |
|---|---|---|---|---|---|---|
| One existing system leads ([[One Existing System Leads]]) | 4 | 3 | 2 | 4 | 4 | 68.0% |
| Registry style ([[Master Data Hub]]) | 2 | 2 | 5 | 1 | 4 | 56.0% |
| Consolidation style ([[Master Data Hub]]) | 3 | 3 | 5 | 2 | 3 | 64.0% |
| Coexistence style ([[Master Data Hub]]) | 4 | 4 | 2 | 3 | 1 | 56.0% |
| Centralized style ([[Master Data Hub]]) | 5 | 5 | 1 | 5 | 1 | 68.0% |

Why these scores:

- **One existing system leads ([[One Existing System Leads]])**
    - Same values in every system, 4: The others have the same values, once their copy is refreshed.
    - Better data quality, 3: Corrected in one place, with the checks that this system happens to have.
    - Few changes to source systems, 2: The others stop editing, and need a copy.
    - Central control over changes, 4: Changed in one system only, which belongs to one department.
    - Low effort to build and run, 4: No new system, only copies to the others.
- **Registry style ([[Master Data Hub]])**
    - Same values in every system, 2: Links the records, but every system keeps its own values.
    - Better data quality, 2: Finds duplicates, but does not correct them in the sources.
    - Few changes to source systems, 5: The sources stay as they are.
    - Central control over changes, 1: Everyone keeps changing data in their own system.
    - Low effort to build and run, 4: Stores only the index and the cross-references.
- **Consolidation style ([[Master Data Hub]])**
    - Same values in every system, 3: One agreed record for reports; operational systems still differ.
    - Better data quality, 3: Cleans and merges in the hub, not in the sources.
    - Few changes to source systems, 5: The sources only deliver data.
    - Central control over changes, 2: The hub controls its own merged copy only.
    - Low effort to build and run, 3: Needs matching, merging and rules for which value wins.
- **Coexistence style ([[Master Data Hub]])**
    - Same values in every system, 4: Improvements go back to the sources, with some delay and possible conflicts.
    - Better data quality, 4: Corrections reach the sources as well.
    - Few changes to source systems, 2: The sources must accept updates from the hub.
    - Central control over changes, 3: Data is changed both in the hub and in the sources.
    - Low effort to build and run, 1: Synchronising in two directions is complex.
- **Centralized style ([[Master Data Hub]])**
    - Same values in every system, 5: One place holds the values and distributes them.
    - Better data quality, 5: Checks apply when the data is entered.
    - Few changes to source systems, 1: Applications must take their master data from the hub.
    - Central control over changes, 5: Data is changed in the hub only.
    - Low effort to build and run, 1: Applications and ways of working have to change.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. No architect has reviewed them yet.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Master Data Hub Style Scoring Model" --weight consistency=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
