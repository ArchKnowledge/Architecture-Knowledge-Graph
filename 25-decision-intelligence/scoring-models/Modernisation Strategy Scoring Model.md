---
id: DA-SCM-0035
type: scoring-model
title: Modernisation Strategy Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/291", note: "Prepared by an AI assistant. Verdict: good, given on a description. The scores were shown. Whether the reviewer read the whole page was not asked."}
summary: Comparison of extending old systems, renewing them first, and doing both side by side, on value, costs, durability, risk, speed, growth and what it asks of the organisation.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: value
    name: Value for the business
    weight: 1
  - id: cost
    name: Low costs over the whole life
    weight: 1
  - id: sustainable
    name: Can be kept and changed for years
    weight: 1
  - id: safety
    name: Low risk of the change
    weight: 1
  - id: speed
    name: New features soon
    weight: 1
  - id: scale
    name: Can grow
    weight: 1
  - id: simplicity
    name: Asks little of the organisation
    weight: 1
  options:
  - option: '[[New Features on the Existing Landscape]]'
    scores:
      value: 3
      cost: 2
      sustainable: 1
      safety: 4
      speed: 4
      scale: 2
      simplicity: 5
    because:
      value: "Quick results at first, fewer each year."
      cost: "Little to pay now, but every change and repair gets more expensive."
      sustainable: "What makes change slow stays, and grows."
      safety: "No large move. The old systems themselves do become less safe with the years."
      speed: "Nothing to wait for, although each feature is slower than the last."
      scale: "The limits of the old systems stay."
      simplicity: "Everybody keeps working as now."
  - option: '[[Modernisation Before New Features]]'
    scores:
      value: 2
      cost: 2
      sustainable: 5
      safety: 1
      speed: 1
      scale: 5
      simplicity: 3
    because:
      value: "Nothing new for a long time, and then everything at once."
      cost: "A large sum at the start, and a real chance of going over it."
      sustainable: "Everything is new and made to one design, if it is finished."
      safety: "One large move, and value only at the end."
      speed: "New features wait until it is done."
      scale: "The new landscape is made for it."
      simplicity: "A large project, but with one plan and one goal."
  - option: '[[Modernisation Alongside New Features]]'
    scores:
      value: 4
      cost: 3
      sustainable: 4
      safety: 3
      speed: 3
      scale: 4
      simplicity: 2
    because:
      value: "Results all the time, on the parts that matter."
      cost: "Two landscapes for years, but only the parts that pay off are renewed."
      sustainable: "The parts that change most are renewed. Quiet old parts stay."
      safety: "Many small moves, each with a way back."
      speed: "Part of the time goes to renewal, so the first features come later."
      scale: "The parts that must grow are renewed first."
      simplicity: "Needs shared principles, guarded time and somebody who can say no."
assesses:
- '[[New Features on the Existing Landscape]]'
- '[[Modernisation Before New Features]]'
- '[[Modernisation Alongside New Features]]'
supports:
- '[[Select Modernisation Strategy]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Modernisation Strategy Scoring Model

## Purpose

Make the trade-offs between modernisation strategies explicit. The [[Modernisation Strategy Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Value for the business (w1) | Low costs over the whole life (w1) | Can be kept and changed for years (w1) | Low risk of the change (w1) | New features soon (w1) | Can grow (w1) | Asks little of the organisation (w1) | Weighted |
|---|---|---|---|---|---|---|---|---|
| [[New Features on the Existing Landscape]] | 3 | 2 | 1 | 4 | 4 | 2 | 5 | 60.0% |
| [[Modernisation Before New Features]] | 2 | 2 | 5 | 1 | 1 | 5 | 3 | 54.3% |
| [[Modernisation Alongside New Features]] | 4 | 3 | 4 | 3 | 3 | 4 | 2 | 65.7% |

Why these scores:

- **[[New Features on the Existing Landscape]]**
    - Value for the business, 3: Quick results at first, fewer each year.
    - Low costs over the whole life, 2: Little to pay now, but every change and repair gets more expensive.
    - Can be kept and changed for years, 1: What makes change slow stays, and grows.
    - Low risk of the change, 4: No large move. The old systems themselves do become less safe with the years.
    - New features soon, 4: Nothing to wait for, although each feature is slower than the last.
    - Can grow, 2: The limits of the old systems stay.
    - Asks little of the organisation, 5: Everybody keeps working as now.
- **[[Modernisation Before New Features]]**
    - Value for the business, 2: Nothing new for a long time, and then everything at once.
    - Low costs over the whole life, 2: A large sum at the start, and a real chance of going over it.
    - Can be kept and changed for years, 5: Everything is new and made to one design, if it is finished.
    - Low risk of the change, 1: One large move, and value only at the end.
    - New features soon, 1: New features wait until it is done.
    - Can grow, 5: The new landscape is made for it.
    - Asks little of the organisation, 3: A large project, but with one plan and one goal.
- **[[Modernisation Alongside New Features]]**
    - Value for the business, 4: Results all the time, on the parts that matter.
    - Low costs over the whole life, 3: Two landscapes for years, but only the parts that pay off are renewed.
    - Can be kept and changed for years, 4: The parts that change most are renewed. Quiet old parts stay.
    - Low risk of the change, 3: Many small moves, each with a way back.
    - New features soon, 3: Part of the time goes to renewal, so the first features come later.
    - Can grow, 4: The parts that must grow are renewed first.
    - Asks little of the organisation, 2: Needs shared principles, guarded time and somebody who can say no.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Modernisation Strategy Scoring Model" --weight speed=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## What Changes the Order

| Weights | Order |
|---|---|
| All 1 | side by side, extend, renew first |
| New features soon 3, asks little of the organisation 3, the rest 1 | extend, side by side, renew first |
| Kept and changed for years 5, can grow 5, the rest 1 | renew first, side by side, extend |

Two things follow. Extending wins when the coming year and rest in the organisation count most. Renewing first wins only when the long term counts much more than everything else, and even then only if it is finished.

## Limitations

The scores for side by side assume that its conditions are met: parts can be loosened, and time for renewal is guarded. The scores for renewing first assume that it is finished. If not, both score lower on almost everything.

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
