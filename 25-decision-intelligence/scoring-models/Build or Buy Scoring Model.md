---
id: DA-SCM-0019
type: scoring-model
title: Build or Buy Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/191", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/251", note: "Prepared by an AI assistant. Verdict: good, given on a description. The highest and lowest scores of the new option were shown to the reviewer, without the reasons."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/275", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked. The scores for risk were named as the least certain part."}
summary: Comparison of ways to get software on speed, fit, freedom to change, own work, leaving and risk.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: speed
    name: Soon in use
    weight: 1
  - id: fit
    name: Fits a special task
    weight: 1
  - id: freedom
    name: Free to change it
    weight: 1
  - id: effort
    name: Little work and knowledge of your own
    weight: 1
  - id: exit
    name: Easy to leave or replace
    weight: 1
  - id: risk
    name: Small chance of a costly failure
    weight: 1
  options:
  - option: '[[Reuse of Existing Software]]'
    scores:
      speed: 5
      fit: 2
      freedom: 2
      effort: 4
      exit: 3
      risk: 4
    because:
      speed: "It already runs."
      fit: "It was made for somebody else."
      freedom: "The owner decides, and others wait too."
      effort: "The owner does most of the work."
      exit: "No contract, but your data is in someone else's system."
      risk: "It has proved itself, but maybe not with your use."
  - option: '[[Existing Software Improved]]'
    only_when:
    - fact: sourcing.exists_already
      equals: true
    scores:
      speed: 4
      fit: 3
      freedom: 3
      effort: 3
      exit: 2
      risk: 4
    because:
      speed: "Each small change is soon in use."
      fit: "Better than before, within what the software allows."
      freedom: "You choose the changes, but the core stays as it is."
      effort: "No move, but the old software and its changes need care."
      exit: "You stay where you are, and each change ties you a little more."
      risk: "Small steps that you can undo."
  - option: '[[Ready-Made Software]]'
    scores:
      speed: 4
      fit: 1
      freedom: 2
      effort: 4
      exit: 2
      risk: 2
    because:
      speed: "Set up and connect, without building."
      fit: "Made for what everybody needs."
      freedom: "Settings only; the supplier decides the rest."
      effort: "The supplier maintains it, but you follow its versions."
      exit: "Depends on how you can get your data out."
      risk: "Moving data, connections and people can cost far more than planned."
  - option: '[[Custom Part Beside a Product]]'
    scores:
      speed: 3
      fit: 4
      freedom: 4
      effort: 2
      exit: 3
      risk: 2
    because:
      speed: "The common part is there soon, the special part later."
      fit: "The special part is made to measure."
      freedom: "Your own part is free, the product is not."
      effort: "A product, your own part and a connection."
      exit: "Each part can be replaced separately."
      risk: "The same as with a product, and a connection that has to work."
  - option: '[[Custom Software]]'
    scores:
      speed: 1
      fit: 5
      freedom: 5
      effort: 1
      exit: 4
      risk: 2
    because:
      speed: "Everything has to be made first."
      fit: "Made for this task."
      freedom: "You decide about every change."
      effort: "All maintenance and knowledge is yours."
      exit: "No supplier holds you, but the knowledge is with a few people."
      risk: "Everything has to be made, and large projects can go far over budget."
  - option: '[[One Shared Spreadsheet]]'
    only_when:
    - fact: sourcing.office_programs_enough
      equals: true
    scores:
      speed: 5
      fit: 2
      freedom: 4
      effort: 4
      exit: 5
      risk: 4
    because:
      speed: "The programs are already there."
      fit: "You can make any list, but it guards few rules."
      freedom: "You change it yourself, within what the program can do."
      effort: "Nothing to maintain, but somebody has to keep the list clean."
      exit: "A list is easy to move to something else."
      risk: "You can stop at any moment, but nothing guards the list."
assesses:
- '[[Reuse of Existing Software]]'
- '[[Existing Software Improved]]'
- '[[Ready-Made Software]]'
- '[[Custom Part Beside a Product]]'
- '[[Custom Software]]'
- '[[One Shared Spreadsheet]]'
supports:
- '[[Select Build or Buy]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Build or Buy Scoring Model

## Purpose

Make the trade-offs between ways to get software explicit. The [[Build or Buy Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Soon in use (w1) | Fits a special task (w1) | Free to change it (w1) | Little work and knowledge of your own (w1) | Easy to leave or replace (w1) | Small chance of a costly failure (w1) | Weighted |
|---|---|---|---|---|---|---|---|
| [[Reuse of Existing Software]] | 5 | 2 | 2 | 4 | 3 | 4 | 66.7% |
| [[Existing Software Improved]] | 4 | 3 | 3 | 3 | 2 | 4 | 63.3% |
| [[Ready-Made Software]] | 4 | 1 | 2 | 4 | 2 | 2 | 50.0% |
| [[Custom Part Beside a Product]] | 3 | 4 | 4 | 2 | 3 | 2 | 60.0% |
| [[Custom Software]] | 1 | 5 | 5 | 1 | 4 | 2 | 60.0% |
| [[One Shared Spreadsheet]] | 5 | 2 | 4 | 4 | 5 | 4 | 80.0% |

Why these scores:

- **[[Reuse of Existing Software]]**
    - Soon in use, 5: It already runs.
    - Fits a special task, 2: It was made for somebody else.
    - Free to change it, 2: The owner decides, and others wait too.
    - Little work and knowledge of your own, 4: The owner does most of the work.
    - Easy to leave or replace, 3: No contract, but your data is in someone else's system.
    - Small chance of a costly failure, 4: It has proved itself, but maybe not with your use.
- **[[Existing Software Improved]]**
    - Soon in use, 4: Each small change is soon in use.
    - Fits a special task, 3: Better than before, within what the software allows.
    - Free to change it, 3: You choose the changes, but the core stays as it is.
    - Little work and knowledge of your own, 3: No move, but the old software and its changes need care.
    - Easy to leave or replace, 2: You stay where you are, and each change ties you a little more.
    - Small chance of a costly failure, 4: Small steps that you can undo.
- **[[Ready-Made Software]]**
    - Soon in use, 4: Set up and connect, without building.
    - Fits a special task, 1: Made for what everybody needs.
    - Free to change it, 2: Settings only; the supplier decides the rest.
    - Little work and knowledge of your own, 4: The supplier maintains it, but you follow its versions.
    - Easy to leave or replace, 2: Depends on how you can get your data out.
    - Small chance of a costly failure, 2: Moving data, connections and people can cost far more than planned.
- **[[Custom Part Beside a Product]]**
    - Soon in use, 3: The common part is there soon, the special part later.
    - Fits a special task, 4: The special part is made to measure.
    - Free to change it, 4: Your own part is free, the product is not.
    - Little work and knowledge of your own, 2: A product, your own part and a connection.
    - Easy to leave or replace, 3: Each part can be replaced separately.
    - Small chance of a costly failure, 2: The same as with a product, and a connection that has to work.
- **[[Custom Software]]**
    - Soon in use, 1: Everything has to be made first.
    - Fits a special task, 5: Made for this task.
    - Free to change it, 5: You decide about every change.
    - Little work and knowledge of your own, 1: All maintenance and knowledge is yours.
    - Easy to leave or replace, 4: No supplier holds you, but the knowledge is with a few people.
    - Small chance of a costly failure, 2: Everything has to be made, and large projects can go far over budget.
- **[[One Shared Spreadsheet]]**
    - Soon in use, 5: The programs are already there.
    - Fits a special task, 2: You can make any list, but it guards few rules.
    - Free to change it, 4: You change it yourself, within what the program can do.
    - Little work and knowledge of your own, 4: Nothing to maintain, but somebody has to keep the list clean.
    - Easy to leave or replace, 5: A list is easy to move to something else.
    - Small chance of a costly failure, 4: You can stop at any moment, but nothing guards the list.

Only in some situations:

- **[[Existing Software Improved]]** takes part only when: Do you already have software that does most of what is needed, or can you share that of another organisation? → yes
- **[[One Shared Spreadsheet]]** takes part only when: Can you do it well enough with the office programs that you have, such as a shared list, a form and a calendar? → yes

Named by the decision tree, without a score here: [[Replacement in Steps]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Build or Buy Scoring Model" --weight speed=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

No option gets extra points. That improving comes first is a matter of the order of the questions in the tree, and not of the scores.

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
