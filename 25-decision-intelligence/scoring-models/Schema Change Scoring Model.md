---
id: DA-SCM-0017
type: scoring-model
title: Schema Change Scoring Model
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
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/187", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/273", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of ways to change shared data on disturbance, unknown users, work for the owner, a clean structure and what they can repair.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: calm
    name: Users do not have to do anything soon
    weight: 1
  - id: unknown
    name: Works when you do not know all users
    weight: 1
  - id: effort
    name: Little work for the owner
    weight: 1
  - id: clean
    name: Old forms do not stay behind
    weight: 1
  - id: repair
    name: Can repair a wrong structure
    weight: 1
  options:
  - option: '[[Compatible Changes Only]]'
    scores:
      calm: 5
      unknown: 5
      effort: 4
      clean: 2
      repair: 1
    because:
      calm: "Users notice nothing, if they can handle a new field or a new value in a list."
      unknown: "Nobody has to be asked, but tell the users you know that values can be added."
      effort: "A tool does most of the checking."
      clean: "Old fields stay for ever."
      repair: "Can only add."
  - option: '[[Coordinated Change]]'
    scores:
      calm: 1
      unknown: 1
      effort: 4
      clean: 5
      repair: 5
    because:
      calm: "Everyone has to change at the same moment."
      unknown: "One forgotten user breaks."
      effort: "One release, but it needs good preparation."
      clean: "The old form is gone at once."
      repair: "Anything can change."
  - option: '[[Parallel Change]]'
    scores:
      calm: 3
      unknown: 2
      effort: 2
      clean: 4
      repair: 5
    because:
      calm: "Users have to move, but within a period."
      unknown: "You have to know when the last user has moved."
      effort: "Two forms to fill, and users to follow up."
      clean: "The old form goes, if somebody does the last step."
      repair: "Anything can change."
  - option: '[[Versions Side by Side]]'
    scores:
      calm: 4
      unknown: 4
      effort: 1
      clean: 2
      repair: 5
    because:
      calm: "The old version stays for a long time."
      unknown: "The announced end reaches most users."
      effort: "Every version needs maintenance."
      clean: "Old versions stay for years."
      repair: "Anything can change in a new version."
assesses:
- '[[Compatible Changes Only]]'
- '[[Coordinated Change]]'
- '[[Parallel Change]]'
- '[[Versions Side by Side]]'
supports:
- '[[Select Schema Change Policy]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Schema Change Scoring Model

## Purpose

Make the trade-offs between ways of changing shared data explicit. The [[Schema Change Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Users do not have to do anything soon (w1) | Works when you do not know all users (w1) | Little work for the owner (w1) | Old forms do not stay behind (w1) | Can repair a wrong structure (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Compatible Changes Only]] | 5 | 5 | 4 | 2 | 1 | 68.0% |
| [[Coordinated Change]] | 1 | 1 | 4 | 5 | 5 | 64.0% |
| [[Parallel Change]] | 3 | 2 | 2 | 4 | 5 | 64.0% |
| [[Versions Side by Side]] | 4 | 4 | 1 | 2 | 5 | 64.0% |

Why these scores:

- **[[Compatible Changes Only]]**
    - Users do not have to do anything soon, 5: Users notice nothing, if they can handle a new field or a new value in a list.
    - Works when you do not know all users, 5: Nobody has to be asked, but tell the users you know that values can be added.
    - Little work for the owner, 4: A tool does most of the checking.
    - Old forms do not stay behind, 2: Old fields stay for ever.
    - Can repair a wrong structure, 1: Can only add.
- **[[Coordinated Change]]**
    - Users do not have to do anything soon, 1: Everyone has to change at the same moment.
    - Works when you do not know all users, 1: One forgotten user breaks.
    - Little work for the owner, 4: One release, but it needs good preparation.
    - Old forms do not stay behind, 5: The old form is gone at once.
    - Can repair a wrong structure, 5: Anything can change.
- **[[Parallel Change]]**
    - Users do not have to do anything soon, 3: Users have to move, but within a period.
    - Works when you do not know all users, 2: You have to know when the last user has moved.
    - Little work for the owner, 2: Two forms to fill, and users to follow up.
    - Old forms do not stay behind, 4: The old form goes, if somebody does the last step.
    - Can repair a wrong structure, 5: Anything can change.
- **[[Versions Side by Side]]**
    - Users do not have to do anything soon, 4: The old version stays for a long time.
    - Works when you do not know all users, 4: The announced end reaches most users.
    - Little work for the owner, 1: Every version needs maintenance.
    - Old forms do not stay behind, 2: Old versions stay for years.
    - Can repair a wrong structure, 5: Anything can change in a new version.

Named by the decision tree, without a score here: [[Tolerant Reader]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Schema Change Scoring Model" --weight calm=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
