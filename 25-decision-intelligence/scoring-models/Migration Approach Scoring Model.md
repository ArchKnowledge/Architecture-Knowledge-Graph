---
id: DA-SCM-0004
type: scoring-model
title: Migration Approach Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.1
created: 2026-12-23
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/191", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/197", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The scores were shown to the reviewer, without the reasons."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/251", note: "Prepared by an AI assistant. Verdict: good, given on a description. The highest and lowest scores of the new option were shown to the reviewer, without the reasons."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of ways to move data to another system on interruption, impact of errors, learning, temporary interfaces, duration and data that cannot be split.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: downtime
    name: Short interruption
    weight: 1
  - id: impact
    name: Small impact when something goes wrong
    weight: 1
  - id: learning
    name: Learning along the way
    weight: 1
  - id: interfaces
    name: Few temporary interfaces
    weight: 1
  - id: duration
    name: Short total duration
    weight: 1
  - id: inseparable
    name: Works for data that cannot be split
    weight: 1
  options:
  - option: '[[Big Bang Data Migration]]'
    scores:
      downtime: 1
      impact: 1
      learning: 2
      interfaces: 5
      duration: 4
      inseparable: 5
    because:
      downtime: "The systems stop during the whole switch."
      impact: "All risk comes together in one moment, and going back is hard once people work in the new system."
      learning: "Only rehearsals show what will go wrong."
      interfaces: "Old and new never have to run side by side."
      duration: "There is one switch, although rehearsals take time."
      inseparable: "Everything moves at once, so nothing has to be split."
  - option: '[[Phased Data Migration]]'
    scores:
      downtime: 4
      impact: 4
      learning: 5
      interfaces: 1
      duration: 2
      inseparable: 1
    because:
      downtime: "Each wave needs only a short stop."
      impact: "A problem affects one wave, not everyone."
      learning: "Every wave improves the next one."
      interfaces: "Old and new must be kept in step until the last wave."
      duration: "Several waves together take longer."
      inseparable: "Needs boundaries that do not cut through shared data."
  - option: '[[Migration with a Running Copy]]'
    scores:
      downtime: 5
      impact: 2
      learning: 3
      interfaces: 2
      duration: 3
      inseparable: 5
    because:
      downtime: "People wait only a few minutes, during the switch."
      impact: "Everybody still switches at once, although the comparison beforehand finds many problems."
      learning: "You can compare with real data for weeks, but nobody works in the new system yet."
      interfaces: "The stream of changes has to be built, and is thrown away afterwards."
      duration: "One switch, after the time that is needed to build and compare the copy."
      inseparable: "Everything is copied and switched together, so nothing has to be split."
  - option: '[[Small Job by Hand]]'
    only_when:
    - fact: migration.few_records
      equals: true
    scores:
      downtime: 3
      impact: 4
      learning: 4
      interfaces: 5
      duration: 3
      inseparable: 4
    because:
      downtime: "People can go on, but changes in those days have to be made in both systems."
      impact: "Every record is checked, and the old data stays as it was."
      learning: "People see each strange record while they move it."
      interfaces: "Nothing is built between old and new."
      duration: "A few days for little data, and not possible for much."
      inseparable: "Everything moves in the same few days, so nothing has to be split."
assesses:
- '[[Big Bang Data Migration]]'
- '[[Phased Data Migration]]'
- '[[Migration with a Running Copy]]'
- '[[Small Job by Hand]]'
supports:
- '[[Select Data Migration Approach]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Migration Approach Scoring Model

## Purpose

Make the trade-offs between migration approaches explicit. The [[Data Migration Approach Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Short interruption (w1) | Small impact when something goes wrong (w1) | Learning along the way (w1) | Few temporary interfaces (w1) | Short total duration (w1) | Works for data that cannot be split (w1) | Weighted |
|---|---|---|---|---|---|---|---|
| [[Big Bang Data Migration]] | 1 | 1 | 2 | 5 | 4 | 5 | 60.0% |
| [[Phased Data Migration]] | 4 | 4 | 5 | 1 | 2 | 1 | 56.7% |
| [[Migration with a Running Copy]] | 5 | 2 | 3 | 2 | 3 | 5 | 66.7% |
| [[Small Job by Hand]] | 3 | 4 | 4 | 5 | 3 | 4 | 76.7% |

Why these scores:

- **[[Big Bang Data Migration]]**
    - Short interruption, 1: The systems stop during the whole switch.
    - Small impact when something goes wrong, 1: All risk comes together in one moment, and going back is hard once people work in the new system.
    - Learning along the way, 2: Only rehearsals show what will go wrong.
    - Few temporary interfaces, 5: Old and new never have to run side by side.
    - Short total duration, 4: There is one switch, although rehearsals take time.
    - Works for data that cannot be split, 5: Everything moves at once, so nothing has to be split.
- **[[Phased Data Migration]]**
    - Short interruption, 4: Each wave needs only a short stop.
    - Small impact when something goes wrong, 4: A problem affects one wave, not everyone.
    - Learning along the way, 5: Every wave improves the next one.
    - Few temporary interfaces, 1: Old and new must be kept in step until the last wave.
    - Short total duration, 2: Several waves together take longer.
    - Works for data that cannot be split, 1: Needs boundaries that do not cut through shared data.
- **[[Migration with a Running Copy]]**
    - Short interruption, 5: People wait only a few minutes, during the switch.
    - Small impact when something goes wrong, 2: Everybody still switches at once, although the comparison beforehand finds many problems.
    - Learning along the way, 3: You can compare with real data for weeks, but nobody works in the new system yet.
    - Few temporary interfaces, 2: The stream of changes has to be built, and is thrown away afterwards.
    - Short total duration, 3: One switch, after the time that is needed to build and compare the copy.
    - Works for data that cannot be split, 5: Everything is copied and switched together, so nothing has to be split.
- **[[Small Job by Hand]]**
    - Short interruption, 3: People can go on, but changes in those days have to be made in both systems.
    - Small impact when something goes wrong, 4: Every record is checked, and the old data stays as it was.
    - Learning along the way, 4: People see each strange record while they move it.
    - Few temporary interfaces, 5: Nothing is built between old and new.
    - Short total duration, 3: A few days for little data, and not possible for much.
    - Works for data that cannot be split, 4: Everything moves in the same few days, so nothing has to be split.

Only in some situations:

- **[[Small Job by Hand]]** takes part only when: Is it so little data that people can move it with their own hands and check every record within a few days? → yes

Named by the decision tree, without a score here: [[Change Data Capture]], [[Data Quality Gate]], [[Separate Archive]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Migration Approach Scoring Model" --weight downtime=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
