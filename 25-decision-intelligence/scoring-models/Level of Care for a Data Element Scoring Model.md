---
id: DA-SCM-0036
type: scoring-model
title: Level of Care for a Data Element Scoring Model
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
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/294", note: "Prepared by an AI assistant. Verdict: good, given on a description. The separate scores were not shown. Whether the reviewer read the whole page was not asked."}
summary: Comparison of full care, a check where the data is used, and basic rules for all data, on faults found, proof, work, speed and reach.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: prevents
    name: Finds faults before they do harm
    weight: 1
  - id: proof
    name: Can show how a figure came about
    weight: 1
  - id: effort
    name: Little work
    weight: 1
  - id: quick
    name: Quick to arrange
    weight: 1
  - id: reach
    name: Also protects other uses
    weight: 1
  options:
  - option: '[[Full Care for Critical Data]]'
    scores:
      prevents: 5
      proof: 5
      effort: 1
      quick: 2
      reach: 5
    because:
      prevents: "Checked at the entry and again before the use."
      proof: "Each step from source to use is written down."
      effort: "An owner, a register and checks, for as long as it is used."
      quick: "Owners, limits and checks have to be agreed first."
      reach: "Everybody gets the same checked value."
  - option: '[[Check Where the Data Is Used]]'
    scores:
      prevents: 3
      proof: 2
      effort: 4
      quick: 5
      reach: 1
    because:
      prevents: "Found just in time, if the check is really done."
      proof: "Only the check is written down, not the way there."
      effort: "One check at one place."
      quick: "Can start tomorrow."
      reach: "Others can still use the wrong value."
  - option: '[[Basic Rules for All Data]]'
    scores:
      prevents: 1
      proof: 1
      effort: 5
      quick: 4
      reach: 2
    because:
      prevents: "Only impossible values are refused."
      proof: "There is a description, but no record of the steps."
      effort: "A few rules that ask hardly any work."
      quick: "A few rules, but for all data."
      reach: "The rules hold everywhere, but find little."
assesses:
- '[[Full Care for Critical Data]]'
- '[[Check Where the Data Is Used]]'
- '[[Basic Rules for All Data]]'
supports:
- '[[Select Level of Care for a Data Element]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Level of Care for a Data Element Scoring Model

## Purpose

Make the trade-offs between levels of care for data explicit. The [[Level of Care for a Data Element Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Finds faults before they do harm (w1) | Can show how a figure came about (w1) | Little work (w1) | Quick to arrange (w1) | Also protects other uses (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Full Care for Critical Data]] | 5 | 5 | 1 | 2 | 5 | 72.0% |
| [[Check Where the Data Is Used]] | 3 | 2 | 4 | 5 | 1 | 60.0% |
| [[Basic Rules for All Data]] | 1 | 1 | 5 | 4 | 2 | 52.0% |

Why these scores:

- **[[Full Care for Critical Data]]**
    - Finds faults before they do harm, 5: Checked at the entry and again before the use.
    - Can show how a figure came about, 5: Each step from source to use is written down.
    - Little work, 1: An owner, a register and checks, for as long as it is used.
    - Quick to arrange, 2: Owners, limits and checks have to be agreed first.
    - Also protects other uses, 5: Everybody gets the same checked value.
- **[[Check Where the Data Is Used]]**
    - Finds faults before they do harm, 3: Found just in time, if the check is really done.
    - Can show how a figure came about, 2: Only the check is written down, not the way there.
    - Little work, 4: One check at one place.
    - Quick to arrange, 5: Can start tomorrow.
    - Also protects other uses, 1: Others can still use the wrong value.
- **[[Basic Rules for All Data]]**
    - Finds faults before they do harm, 1: Only impossible values are refused.
    - Can show how a figure came about, 1: There is a description, but no record of the steps.
    - Little work, 5: A few rules that ask hardly any work.
    - Quick to arrange, 4: A few rules, but for all data.
    - Also protects other uses, 2: The rules hold everywhere, but find little.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Level of Care for a Data Element Scoring Model" --weight effort=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

With equal weights, full care has the highest total. That does not mean that all data should get it: the table does not count that the work returns for every element. Use the tree first.

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
