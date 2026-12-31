---
id: DA-SCM-0031
type: scoring-model
title: Backup and Recovery Scoring Model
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
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/193", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of ways to get data back on protection, loss, speed, costs and practice.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: mistakes
    name: Helps against mistakes and attackers
    weight: 1
  - id: loss
    name: Loses little
    weight: 1
  - id: speed
    name: Works again quickly
    weight: 1
  - id: costs
    name: Low costs
    weight: 1
  - id: practise
    name: Easy to practise
    weight: 1
  options:
  - option: '[[Backup Kept Apart]]'
    scores:
      mistakes: 5
      loss: 2
      speed: 2
      costs: 4
      practise: 4
    because:
      mistakes: "Older versions stay, out of reach."
      loss: "Everything since the last copy is gone."
      speed: "Restoring can take hours."
      costs: "Only storage."
      practise: "Restore a part in a test system."
  - option: '[[Recovery to Any Moment]]'
    scores:
      mistakes: 4
      loss: 5
      speed: 2
      costs: 3
      practise: 3
    because:
      mistakes: "Returns to just before the mistake, if the log is out of reach."
      loss: "Loses minutes at most."
      speed: "Restoring and replaying take time."
      costs: "More storage and watching."
      practise: "More steps."
  - option: '[[Standby Copy That Takes Over]]'
    scores:
      mistakes: 1
      loss: 4
      speed: 5
      costs: 1
      practise: 2
    because:
      mistakes: "Mistakes are copied along."
      loss: "Only the last seconds."
      speed: "Takes over within minutes."
      costs: "Nearly a second system."
      practise: "Switching over and back is exciting."
  - option: '[[Rebuild From the Source]]'
    scores:
      mistakes: 4
      loss: 4
      speed: 2
      costs: 5
      practise: 4
    because:
      mistakes: "The source is somewhere else."
      loss: "Nothing, if the source is complete."
      speed: "Depends on the amount."
      costs: "No extra storage."
      practise: "Can be done beside the live set."
assesses:
- '[[Backup Kept Apart]]'
- '[[Recovery to Any Moment]]'
- '[[Standby Copy That Takes Over]]'
- '[[Rebuild From the Source]]'
supports:
- '[[Select Backup and Recovery Approach]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Backup and Recovery Scoring Model

## Purpose

Make the trade-offs between ways to get data back explicit. The [[Backup and Recovery Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Helps against mistakes and attackers (w1) | Loses little (w1) | Works again quickly (w1) | Low costs (w1) | Easy to practise (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Backup Kept Apart]] | 5 | 2 | 2 | 4 | 4 | 68.0% |
| [[Recovery to Any Moment]] | 4 | 5 | 2 | 3 | 3 | 68.0% |
| [[Standby Copy That Takes Over]] | 1 | 4 | 5 | 1 | 2 | 52.0% |
| [[Rebuild From the Source]] | 4 | 4 | 2 | 5 | 4 | 76.0% |

Why these scores:

- **[[Backup Kept Apart]]**
    - Helps against mistakes and attackers, 5: Older versions stay, out of reach.
    - Loses little, 2: Everything since the last copy is gone.
    - Works again quickly, 2: Restoring can take hours.
    - Low costs, 4: Only storage.
    - Easy to practise, 4: Restore a part in a test system.
- **[[Recovery to Any Moment]]**
    - Helps against mistakes and attackers, 4: Returns to just before the mistake, if the log is out of reach.
    - Loses little, 5: Loses minutes at most.
    - Works again quickly, 2: Restoring and replaying take time.
    - Low costs, 3: More storage and watching.
    - Easy to practise, 3: More steps.
- **[[Standby Copy That Takes Over]]**
    - Helps against mistakes and attackers, 1: Mistakes are copied along.
    - Loses little, 4: Only the last seconds.
    - Works again quickly, 5: Takes over within minutes.
    - Low costs, 1: Nearly a second system.
    - Easy to practise, 2: Switching over and back is exciting.
- **[[Rebuild From the Source]]**
    - Helps against mistakes and attackers, 4: The source is somewhere else.
    - Loses little, 4: Nothing, if the source is complete.
    - Works again quickly, 2: Depends on the amount.
    - Low costs, 5: No extra storage.
    - Easy to practise, 4: Can be done beside the live set.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Backup and Recovery Scoring Model" --weight mistakes=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
