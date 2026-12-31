---
id: DA-SCM-0027
type: scoring-model
title: Encryption Key Management Scoring Model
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
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/273", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of ways to look after encryption keys on secrecy, control, loss, functions and work.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: secrecy
    name: The supplier cannot read the data
    weight: 1
  - id: control
    name: You can block access and see the use
    weight: 1
  - id: loss
    name: Small chance of losing the key
    weight: 1
  - id: functions
    name: Functions of the store keep working
    weight: 1
  - id: effort
    name: Little work
    weight: 1
  options:
  - option: '[[Keys Managed by the Platform]]'
    scores:
      secrecy: 1
      control: 1
      loss: 5
      functions: 5
      effort: 5
    because:
      secrecy: "The supplier has data and key."
      control: "Only through rights on the data."
      loss: "The platform makes backups of the keys."
      functions: "Everything works."
      effort: "On by default."
  - option: '[[Own Keys in the Key Service]]'
    scores:
      secrecy: 2
      control: 4
      loss: 3
      functions: 5
      effort: 3
    because:
      secrecy: "The platform still handles readable data."
      control: "Block a key and see each use."
      loss: "Deleting is possible, with a waiting time."
      functions: "Nearly everything works."
      effort: "Rights, log and practice for each key."
  - option: '[[Keys Kept Outside the Platform]]'
    scores:
      secrecy: 3
      control: 5
      loss: 2
      functions: 3
      effort: 1
    because:
      secrecy: "You can refuse, but data in use is readable."
      control: "Fully outside the platform."
      loss: "Nobody else can recover it."
      functions: "Not with every service, and slower."
      effort: "A second system, day and night."
  - option: '[[Encryption Before Storing]]'
    scores:
      secrecy: 5
      control: 4
      loss: 2
      functions: 1
      effort: 2
    because:
      secrecy: "The store only gets unreadable data."
      control: "Without your key nobody reads it."
      loss: "Nobody else can recover it."
      functions: "Most stores cannot search or add up the field."
      effort: "Changes in every application that uses the field."
assesses:
- '[[Keys Managed by the Platform]]'
- '[[Own Keys in the Key Service]]'
- '[[Keys Kept Outside the Platform]]'
- '[[Encryption Before Storing]]'
supports:
- '[[Select Encryption Key Management]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Encryption Key Management Scoring Model

## Purpose

Make the trade-offs between ways to look after keys explicit. The [[Encryption Key Management Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | The supplier cannot read the data (w1) | You can block access and see the use (w1) | Small chance of losing the key (w1) | Functions of the store keep working (w1) | Little work (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Keys Managed by the Platform]] | 1 | 1 | 5 | 5 | 5 | 68.0% |
| [[Own Keys in the Key Service]] | 2 | 4 | 3 | 5 | 3 | 68.0% |
| [[Keys Kept Outside the Platform]] | 3 | 5 | 2 | 3 | 1 | 56.0% |
| [[Encryption Before Storing]] | 5 | 4 | 2 | 1 | 2 | 56.0% |

Why these scores:

- **[[Keys Managed by the Platform]]**
    - The supplier cannot read the data, 1: The supplier has data and key.
    - You can block access and see the use, 1: Only through rights on the data.
    - Small chance of losing the key, 5: The platform makes backups of the keys.
    - Functions of the store keep working, 5: Everything works.
    - Little work, 5: On by default.
- **[[Own Keys in the Key Service]]**
    - The supplier cannot read the data, 2: The platform still handles readable data.
    - You can block access and see the use, 4: Block a key and see each use.
    - Small chance of losing the key, 3: Deleting is possible, with a waiting time.
    - Functions of the store keep working, 5: Nearly everything works.
    - Little work, 3: Rights, log and practice for each key.
- **[[Keys Kept Outside the Platform]]**
    - The supplier cannot read the data, 3: You can refuse, but data in use is readable.
    - You can block access and see the use, 5: Fully outside the platform.
    - Small chance of losing the key, 2: Nobody else can recover it.
    - Functions of the store keep working, 3: Not with every service, and slower.
    - Little work, 1: A second system, day and night.
- **[[Encryption Before Storing]]**
    - The supplier cannot read the data, 5: The store only gets unreadable data.
    - You can block access and see the use, 4: Without your key nobody reads it.
    - Small chance of losing the key, 2: Nobody else can recover it.
    - Functions of the store keep working, 1: Most stores cannot search or add up the field.
    - Little work, 2: Changes in every application that uses the field.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Encryption Key Management Scoring Model" --weight secrecy=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
