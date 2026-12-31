---
id: DA-SCM-0022
type: scoring-model
title: Reference Data Management Scoring Model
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
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/191", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of ways to manage a list of codes on consistency, own say, fit with others, speed of change and work.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: consistency
    name: Same codes in all systems
    weight: 1
  - id: own-say
    name: Own say in the content
    weight: 1
  - id: outside
    name: Fits with other organisations
    weight: 1
  - id: change
    name: Changes arrive quickly
    weight: 1
  - id: effort
    name: Little work
    weight: 1
  options:
  - option: '[[Code List Inside One Application]]'
    scores:
      consistency: 1
      own-say: 5
      outside: 1
      change: 4
      effort: 5
    because:
      consistency: "Only one application knows the list."
      own-say: "The team decides alone."
      outside: "Others do not know the codes."
      change: "At once, but only in this application."
      effort: "A table in the application."
  - option: '[[Adopted Standard Code List]]'
    scores:
      consistency: 4
      own-say: 1
      outside: 5
      change: 2
      effort: 4
    because:
      consistency: "One known list, if everybody follows its changes."
      own-say: "The recognised body decides."
      outside: "Others use the same codes."
      change: "You wait for a new version."
      effort: "Others keep it up; you take over the changes."
  - option: '[[Published Code List]]'
    scores:
      consistency: 3
      own-say: 4
      outside: 2
      change: 3
      effort: 4
    because:
      consistency: "One source, but copies can be behind."
      own-say: "The owner decides, after asking the users."
      outside: "Only partners who know your list."
      change: "When each system takes a new copy."
      effort: "A file or table, and a person for a few hours."
  - option: '[[Reference Data Hub]]'
    scores:
      consistency: 5
      own-say: 4
      outside: 3
      change: 4
      effort: 1
    because:
      consistency: "Shows which system has which version."
      own-say: "The owner decides, after asking the users."
      outside: "Can translate to the codes of others."
      change: "Passes a change on to all systems."
      effort: "One more system to buy, connect and look after."
assesses:
- '[[Code List Inside One Application]]'
- '[[Adopted Standard Code List]]'
- '[[Published Code List]]'
- '[[Reference Data Hub]]'
supports:
- '[[Select Reference Data Management Style]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Reference Data Management Scoring Model

## Purpose

Make the trade-offs between ways to keep a list of codes explicit. The [[Reference Data Management Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Same codes in all systems (w1) | Own say in the content (w1) | Fits with other organisations (w1) | Changes arrive quickly (w1) | Little work (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Code List Inside One Application]] | 1 | 5 | 1 | 4 | 5 | 64.0% |
| [[Adopted Standard Code List]] | 4 | 1 | 5 | 2 | 4 | 64.0% |
| [[Published Code List]] | 3 | 4 | 2 | 3 | 4 | 64.0% |
| [[Reference Data Hub]] | 5 | 4 | 3 | 4 | 1 | 68.0% |

Why these scores:

- **[[Code List Inside One Application]]**
    - Same codes in all systems, 1: Only one application knows the list.
    - Own say in the content, 5: The team decides alone.
    - Fits with other organisations, 1: Others do not know the codes.
    - Changes arrive quickly, 4: At once, but only in this application.
    - Little work, 5: A table in the application.
- **[[Adopted Standard Code List]]**
    - Same codes in all systems, 4: One known list, if everybody follows its changes.
    - Own say in the content, 1: The recognised body decides.
    - Fits with other organisations, 5: Others use the same codes.
    - Changes arrive quickly, 2: You wait for a new version.
    - Little work, 4: Others keep it up; you take over the changes.
- **[[Published Code List]]**
    - Same codes in all systems, 3: One source, but copies can be behind.
    - Own say in the content, 4: The owner decides, after asking the users.
    - Fits with other organisations, 2: Only partners who know your list.
    - Changes arrive quickly, 3: When each system takes a new copy.
    - Little work, 4: A file or table, and a person for a few hours.
- **[[Reference Data Hub]]**
    - Same codes in all systems, 5: Shows which system has which version.
    - Own say in the content, 4: The owner decides, after asking the users.
    - Fits with other organisations, 3: Can translate to the codes of others.
    - Changes arrive quickly, 4: Passes a change on to all systems.
    - Little work, 1: One more system to buy, connect and look after.

Named by the decision tree, without a score here: [[Code List Mapping]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Reference Data Management Scoring Model" --weight consistency=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
