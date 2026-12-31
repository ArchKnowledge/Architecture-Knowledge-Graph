---
id: DA-SCM-0021
type: scoring-model
title: Record Matching Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/189", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/251", note: "Prepared by an AI assistant. Verdict: good, given on a description. The highest and lowest scores of the new option were shown to the reviewer, without the reasons."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of ways to match records on false matches, missed matches, explanation, dirty data and work.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: precision
    name: Few false matches
    weight: 1
  - id: recall
    name: Few missed matches
    weight: 1
  - id: explain
    name: Easy to explain
    weight: 1
  - id: dirty
    name: Copes with mistakes and empty fields
    weight: 1
  - id: effort
    name: Little work
    weight: 1
  options:
  - option: '[[Matching on a Shared Identifier]]'
    scores:
      precision: 5
      recall: 2
      explain: 5
      dirty: 1
      effort: 5
    because:
      precision: "A good number stands for one thing only."
      recall: "Finds nothing where the number is missing."
      explain: "The number is the same."
      dirty: "One wrong digit is enough to miss it."
      effort: "One comparison, and hardly any upkeep."
  - option: '[[Matching with Fixed Rules]]'
    scores:
      precision: 4
      recall: 2
      explain: 4
      dirty: 2
      effort: 4
    because:
      precision: "Strict rules that combine fields are seldom wrong."
      recall: "A typing mistake is enough to miss a match."
      explain: "Each link names the rule that made it."
      dirty: "Only mistakes that somebody thought of."
      effort: "Easy to begin, harder as rules are added."
  - option: '[[Matching by Score]]'
    scores:
      precision: 3
      recall: 4
      explain: 2
      dirty: 5
      effort: 2
    because:
      precision: "Depends on the limit that you choose."
      recall: "One wrong field does not stop a match."
      explain: "A sum of points, hard to put into one sentence."
      dirty: "Made for data with mistakes and gaps."
      effort: "Needs knowledge, examples and regular tests."
  - option: '[[Small Job by Hand]]'
    only_when:
    - fact: matching.few_records
      equals: true
    scores:
      precision: 4
      recall: 4
      explain: 3
      dirty: 4
      effort: 1
    because:
      precision: "People look at the whole record, but they get tired."
      recall: "People recognise a name that is spelled in another way."
      explain: "Only if somebody writes down why."
      dirty: "People understand most mistakes and gaps."
      effort: "Every record takes time, so it only works for a short list."
assesses:
- '[[Matching on a Shared Identifier]]'
- '[[Matching with Fixed Rules]]'
- '[[Matching by Score]]'
- '[[Small Job by Hand]]'
supports:
- '[[Select Record Matching Approach]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Record Matching Scoring Model

## Purpose

Make the trade-offs between ways to find records that belong together explicit. The [[Record Matching Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Few false matches (w1) | Few missed matches (w1) | Easy to explain (w1) | Copes with mistakes and empty fields (w1) | Little work (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Matching on a Shared Identifier]] | 5 | 2 | 5 | 1 | 5 | 72.0% |
| [[Matching with Fixed Rules]] | 4 | 2 | 4 | 2 | 4 | 64.0% |
| [[Matching by Score]] | 3 | 4 | 2 | 5 | 2 | 64.0% |
| [[Small Job by Hand]] | 4 | 4 | 3 | 4 | 1 | 64.0% |

Why these scores:

- **[[Matching on a Shared Identifier]]**
    - Few false matches, 5: A good number stands for one thing only.
    - Few missed matches, 2: Finds nothing where the number is missing.
    - Easy to explain, 5: The number is the same.
    - Copes with mistakes and empty fields, 1: One wrong digit is enough to miss it.
    - Little work, 5: One comparison, and hardly any upkeep.
- **[[Matching with Fixed Rules]]**
    - Few false matches, 4: Strict rules that combine fields are seldom wrong.
    - Few missed matches, 2: A typing mistake is enough to miss a match.
    - Easy to explain, 4: Each link names the rule that made it.
    - Copes with mistakes and empty fields, 2: Only mistakes that somebody thought of.
    - Little work, 4: Easy to begin, harder as rules are added.
- **[[Matching by Score]]**
    - Few false matches, 3: Depends on the limit that you choose.
    - Few missed matches, 4: One wrong field does not stop a match.
    - Easy to explain, 2: A sum of points, hard to put into one sentence.
    - Copes with mistakes and empty fields, 5: Made for data with mistakes and gaps.
    - Little work, 2: Needs knowledge, examples and regular tests.
- **[[Small Job by Hand]]**
    - Few false matches, 4: People look at the whole record, but they get tired.
    - Few missed matches, 4: People recognise a name that is spelled in another way.
    - Easy to explain, 3: Only if somebody writes down why.
    - Copes with mistakes and empty fields, 4: People understand most mistakes and gaps.
    - Little work, 1: Every record takes time, so it only works for a short list.

Only in some situations:

- **[[Small Job by Hand]]** takes part only when: Are the records that you still have to match so few that people can compare them all within a few days, and is it needed only once? → yes

Named by the decision tree, without a score here: [[Human Review of Doubtful Matches]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Record Matching Scoring Model" --weight precision=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
