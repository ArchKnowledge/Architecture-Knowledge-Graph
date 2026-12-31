---
id: DA-SCM-0012
type: scoring-model
title: Metric Placement Scoring Model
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
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/183", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of places to define metrics on consistency, freedom, reach, effort and independence.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: consistency
    name: Same number everywhere
    weight: 1
  - id: freedom
    name: Free grouping
    weight: 1
  - id: reach
    name: Works with every tool
    weight: 1
  - id: effort
    name: Little to run
    weight: 1
  - id: independence
    name: Independent of one product
    weight: 1
  options:
  - option: '[[Metrics in the Reporting Tool]]'
    scores:
      consistency: 2
      freedom: 4
      reach: 1
      effort: 5
      independence: 1
    because:
      consistency: "Only within that tool."
      freedom: "Any grouping the model knows."
      reach: "Other tools cannot use it, or only with difficulty."
      effort: "No extra system."
      independence: "Has to be built again in another tool."
  - option: '[[Metrics in a Shared Semantic Layer]]'
    scores:
      consistency: 5
      freedom: 5
      reach: 3
      effort: 2
      independence: 3
    because:
      consistency: "All tools ask the same layer."
      freedom: "Calculated on request for any grouping."
      reach: "Only tools that can connect."
      effort: "One more system, or tied to the platform."
      independence: "Free of the reporting tool, but not of the layer."
  - option: '[[Metrics as Prepared Tables]]'
    scores:
      consistency: 4
      freedom: 1
      reach: 5
      effort: 3
      independence: 5
    because:
      consistency: "One calculation, but tables can multiply."
      freedom: "Only the prepared groupings."
      reach: "Every tool reads tables."
      effort: "Part of loading, with more tables to look after."
      independence: "Tables can be moved anywhere."
assesses:
- '[[Metrics in the Reporting Tool]]'
- '[[Metrics in a Shared Semantic Layer]]'
- '[[Metrics as Prepared Tables]]'
supports:
- '[[Select Where Metrics Are Defined]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Metric Placement Scoring Model

## Purpose

Make the trade-offs between places to define metrics explicit. The [[Metric Placement Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Same number everywhere (w1) | Free grouping (w1) | Works with every tool (w1) | Little to run (w1) | Independent of one product (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Metrics in the Reporting Tool]] | 2 | 4 | 1 | 5 | 1 | 52.0% |
| [[Metrics in a Shared Semantic Layer]] | 5 | 5 | 3 | 2 | 3 | 72.0% |
| [[Metrics as Prepared Tables]] | 4 | 1 | 5 | 3 | 5 | 72.0% |

Why these scores:

- **[[Metrics in the Reporting Tool]]**
    - Same number everywhere, 2: Only within that tool.
    - Free grouping, 4: Any grouping the model knows.
    - Works with every tool, 1: Other tools cannot use it, or only with difficulty.
    - Little to run, 5: No extra system.
    - Independent of one product, 1: Has to be built again in another tool.
- **[[Metrics in a Shared Semantic Layer]]**
    - Same number everywhere, 5: All tools ask the same layer.
    - Free grouping, 5: Calculated on request for any grouping.
    - Works with every tool, 3: Only tools that can connect.
    - Little to run, 2: One more system, or tied to the platform.
    - Independent of one product, 3: Free of the reporting tool, but not of the layer.
- **[[Metrics as Prepared Tables]]**
    - Same number everywhere, 4: One calculation, but tables can multiply.
    - Free grouping, 1: Only the prepared groupings.
    - Works with every tool, 5: Every tool reads tables.
    - Little to run, 3: Part of loading, with more tables to look after.
    - Independent of one product, 5: Tables can be moved anywhere.

Named by the decision tree, without a score here: [[Governed Metric Definition]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Metric Placement Scoring Model" --weight consistency=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
