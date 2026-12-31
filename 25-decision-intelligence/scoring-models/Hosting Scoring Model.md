---
id: DA-SCM-0030
type: scoring-model
title: Hosting Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.3
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/193", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.3, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of places to run an application on growth, work, costs, control and leaving.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: growth
    name: Grows and shrinks with the load
    weight: 1
  - id: work
    name: Little work for your own people
    weight: 1
  - id: steady
    name: Low costs at a steady, heavy load
    weight: 1
  - id: control
    name: Short distance and full control
    weight: 1
  - id: leave
    name: Easy to leave
    weight: 1
  options:
  - option: '[[Public Cloud with Managed Services]]'
    scores:
      growth: 5
      work: 4
      steady: 2
      control: 2
      leave: 2
    because:
      growth: "Within minutes."
      work: "The supplier does much, and you do rights and settings."
      steady: "You also pay for flexibility that you do not use."
      control: "The supplier decides about the base."
      leave: "Special services tie you to one supplier."
  - option: '[[Servers Run by a Hosting Partner]]'
    scores:
      growth: 2
      work: 4
      steady: 4
      control: 3
      leave: 3
    because:
      growth: "New servers take days or weeks."
      work: "The partner does the servers."
      steady: "Fixed costs, without people of your own."
      control: "Your own servers, in the building of another."
      leave: "Ordinary servers, but a contract."
  - option: '[[Own Data Centre]]'
    scores:
      growth: 1
      work: 1
      steady: 4
      control: 5
      leave: 3
    because:
      growth: "You have to buy first."
      work: "Everything, day and night."
      steady: "Low, when the people are there anyway."
      control: "Your equipment, your building."
      leave: "No supplier, but equipment that is paid for."
  - option: '[[Cloud and Own Data Centre Together]]'
    scores:
      growth: 3
      work: 2
      steady: 3
      control: 4
      leave: 3
    because:
      growth: "Only the part in the cloud."
      work: "Two worlds and a connection."
      steady: "Depends on the division."
      control: "What must stay close, stays close."
      leave: "The part in the cloud can move again."
assesses:
- '[[Public Cloud with Managed Services]]'
- '[[Servers Run by a Hosting Partner]]'
- '[[Own Data Centre]]'
- '[[Cloud and Own Data Centre Together]]'
supports:
- '[[Select Cloud or Own Data Centre]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Hosting Scoring Model

## Purpose

Make the trade-offs between places to run an application explicit. The [[Hosting Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Grows and shrinks with the load (w1) | Little work for your own people (w1) | Low costs at a steady, heavy load (w1) | Short distance and full control (w1) | Easy to leave (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Public Cloud with Managed Services]] | 5 | 4 | 2 | 2 | 2 | 60.0% |
| [[Servers Run by a Hosting Partner]] | 2 | 4 | 4 | 3 | 3 | 64.0% |
| [[Own Data Centre]] | 1 | 1 | 4 | 5 | 3 | 56.0% |
| [[Cloud and Own Data Centre Together]] | 3 | 2 | 3 | 4 | 3 | 60.0% |

Why these scores:

- **[[Public Cloud with Managed Services]]**
    - Grows and shrinks with the load, 5: Within minutes.
    - Little work for your own people, 4: The supplier does much, and you do rights and settings.
    - Low costs at a steady, heavy load, 2: You also pay for flexibility that you do not use.
    - Short distance and full control, 2: The supplier decides about the base.
    - Easy to leave, 2: Special services tie you to one supplier.
- **[[Servers Run by a Hosting Partner]]**
    - Grows and shrinks with the load, 2: New servers take days or weeks.
    - Little work for your own people, 4: The partner does the servers.
    - Low costs at a steady, heavy load, 4: Fixed costs, without people of your own.
    - Short distance and full control, 3: Your own servers, in the building of another.
    - Easy to leave, 3: Ordinary servers, but a contract.
- **[[Own Data Centre]]**
    - Grows and shrinks with the load, 1: You have to buy first.
    - Little work for your own people, 1: Everything, day and night.
    - Low costs at a steady, heavy load, 4: Low, when the people are there anyway.
    - Short distance and full control, 5: Your equipment, your building.
    - Easy to leave, 3: No supplier, but equipment that is paid for.
- **[[Cloud and Own Data Centre Together]]**
    - Grows and shrinks with the load, 3: Only the part in the cloud.
    - Little work for your own people, 2: Two worlds and a connection.
    - Low costs at a steady, heavy load, 3: Depends on the division.
    - Short distance and full control, 4: What must stay close, stays close.
    - Easy to leave, 3: The part in the cloud can move again.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Hosting Scoring Model" --weight growth=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about. A program that its supplier runs is not in this table, because there is nothing to compare: the decision tree asks about it.
