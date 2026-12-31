---
id: DA-SCM-0014
type: scoring-model
title: Identifier Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.2
created: 2026-12-23
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/187", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of kinds of identifiers on stability, independence, speed, discretion and readability.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: stable
    name: Never has to change
    weight: 1
  - id: independent
    name: Created without asking one place
    weight: 1
  - id: compact
    name: Small and fast
    weight: 1
  - id: discreet
    name: Shows outsiders nothing
    weight: 1
  - id: readable
    name: People can read it
    weight: 1
  options:
  - option: '[[Natural Identifier]]'
    scores:
      stable: 2
      independent: 3
      compact: 3
      discreet: 2
      readable: 5
    because:
      stable: "Somebody else decides, and most codes change at some point."
      independent: "Exists already, but new items wait for the body that gives the code."
      compact: "Depends on the length of the code."
      discreet: "Means something to everyone who knows the list."
      readable: "People already know it."
  - option: '[[Sequence Number]]'
    scores:
      stable: 5
      independent: 1
      compact: 5
      discreet: 1
      readable: 4
    because:
      stable: "Has no meaning that can change."
      independent: "Only the database can give the next number."
      compact: "4 or 8 bytes, and new values follow each other."
      discreet: "The next number is easy to guess and shows volumes."
      readable: "Short, but without meaning."
  - option: '[[Time-Ordered UUID]]'
    scores:
      stable: 5
      independent: 5
      compact: 4
      discreet: 3
      readable: 1
    because:
      stable: "Has no meaning that can change."
      independent: "Any device can create one."
      compact: "16 bytes, and new values are close together."
      discreet: "Volumes stay hidden, but the time of creation is visible."
      readable: "Too long to read out."
  - option: '[[Separate Public Identifier]]'
    scores:
      stable: 5
      independent: 2
      compact: 3
      discreet: 5
      readable: 2
    because:
      stable: "Has no meaning, and the number inside can change freely."
      independent: "The number inside still comes from one database."
      compact: "One more field, index and translation."
      discreet: "Random, so it shows nothing."
      readable: "Random, but it can be made shorter than a UUID."
assesses:
- '[[Natural Identifier]]'
- '[[Sequence Number]]'
- '[[Time-Ordered UUID]]'
- '[[Separate Public Identifier]]'
supports:
- '[[Select Identifier Strategy]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Identifier Scoring Model

## Purpose

Make the trade-offs between kinds of identifiers explicit. The [[Identifier Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Never has to change (w1) | Created without asking one place (w1) | Small and fast (w1) | Shows outsiders nothing (w1) | People can read it (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Natural Identifier]] | 2 | 3 | 3 | 2 | 5 | 60.0% |
| [[Sequence Number]] | 5 | 1 | 5 | 1 | 4 | 64.0% |
| [[Time-Ordered UUID]] | 5 | 5 | 4 | 3 | 1 | 72.0% |
| [[Separate Public Identifier]] | 5 | 2 | 3 | 5 | 2 | 68.0% |

Why these scores:

- **[[Natural Identifier]]**
    - Never has to change, 2: Somebody else decides, and most codes change at some point.
    - Created without asking one place, 3: Exists already, but new items wait for the body that gives the code.
    - Small and fast, 3: Depends on the length of the code.
    - Shows outsiders nothing, 2: Means something to everyone who knows the list.
    - People can read it, 5: People already know it.
- **[[Sequence Number]]**
    - Never has to change, 5: Has no meaning that can change.
    - Created without asking one place, 1: Only the database can give the next number.
    - Small and fast, 5: 4 or 8 bytes, and new values follow each other.
    - Shows outsiders nothing, 1: The next number is easy to guess and shows volumes.
    - People can read it, 4: Short, but without meaning.
- **[[Time-Ordered UUID]]**
    - Never has to change, 5: Has no meaning that can change.
    - Created without asking one place, 5: Any device can create one.
    - Small and fast, 4: 16 bytes, and new values are close together.
    - Shows outsiders nothing, 3: Volumes stay hidden, but the time of creation is visible.
    - People can read it, 1: Too long to read out.
- **[[Separate Public Identifier]]**
    - Never has to change, 5: Has no meaning, and the number inside can change freely.
    - Created without asking one place, 2: The number inside still comes from one database.
    - Small and fast, 3: One more field, index and translation.
    - Shows outsiders nothing, 5: Random, so it shows nothing.
    - People can read it, 2: Random, but it can be made shorter than a UUID.

Named by the decision tree, without a score here: [[Check Digit]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Identifier Scoring Model" --weight stable=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
