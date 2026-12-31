---
id: DA-SCM-0013
type: scoring-model
title: AI Grounding Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.2
created: 2026-12-23
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/183", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked. The scores for being up to date were added after the verdict."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of ways to ground AI answers on figures, connections, traceability, being up to date, effort and growth.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: figures
    name: Right figures
    weight: 1
  - id: connections
    name: Connected questions
    weight: 1
  - id: traceable
    name: Traceable to a source
    weight: 1
  - id: fresh
    name: Up to date
    weight: 1
  - id: effort
    name: Little to build and maintain
    weight: 1
  - id: growth
    name: Room to grow
    weight: 1
  options:
  - option: '[[Retrieval from Documents]]'
    scores:
      figures: 1
      connections: 2
      traceable: 4
      fresh: 3
      effort: 3
      growth: 5
    because:
      figures: "Text search does not count or add up."
      connections: "Finds passages, not connections."
      traceable: "Refers to passages."
      fresh: "As soon as the search index has been updated."
      effort: "Search, splitting and access rules."
      growth: "Large collections are what it is for."
  - option: '[[Retrieval over a Knowledge Graph]]'
    scores:
      figures: 2
      connections: 5
      traceable: 4
      fresh: 2
      effort: 1
      growth: 4
    because:
      figures: "Can count things in the graph, but is no reporting tool."
      connections: "Follows connections and summarises groups."
      traceable: "Each connection can carry its source."
      fresh: "Only after the graph itself has been updated."
      effort: "The graph has to be built and maintained."
      growth: "Grows, with more upkeep."
  - option: '[[Questions Turned into Queries]]'
    scores:
      figures: 4
      connections: 3
      traceable: 5
      fresh: 5
      effort: 3
      growth: 4
    because:
      figures: "The database calculates correctly, but the model can write the wrong query."
      connections: "Only connections that are in the tables."
      traceable: "The query shows how the result was reached."
      fresh: "Reads the data at the moment of the question."
      effort: "Needs good descriptions of the data."
      growth: "Grows with the database."
  - option: '[[All Sources in the Prompt]]'
    scores:
      figures: 1
      connections: 3
      traceable: 3
      fresh: 4
      effort: 5
      growth: 1
    because:
      figures: "The model does the sums itself."
      connections: "Sees everything, but may overlook parts."
      traceable: "Can refer, within one long text."
      fresh: "As new as the files that are sent along."
      effort: "Nothing to build."
      growth: "Stops when the sources no longer fit."
assesses:
- '[[Retrieval from Documents]]'
- '[[Retrieval over a Knowledge Graph]]'
- '[[Questions Turned into Queries]]'
- '[[All Sources in the Prompt]]'
supports:
- '[[Select How AI Answers Are Grounded]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# AI Grounding Scoring Model

## Purpose

Make the trade-offs between ways to ground AI answers explicit. The [[AI Grounding Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Right figures (w1) | Connected questions (w1) | Traceable to a source (w1) | Up to date (w1) | Little to build and maintain (w1) | Room to grow (w1) | Weighted |
|---|---|---|---|---|---|---|---|
| [[Retrieval from Documents]] | 1 | 2 | 4 | 3 | 3 | 5 | 60.0% |
| [[Retrieval over a Knowledge Graph]] | 2 | 5 | 4 | 2 | 1 | 4 | 60.0% |
| [[Questions Turned into Queries]] | 4 | 3 | 5 | 5 | 3 | 4 | 80.0% |
| [[All Sources in the Prompt]] | 1 | 3 | 3 | 4 | 5 | 1 | 56.7% |

Why these scores:

- **[[Retrieval from Documents]]**
    - Right figures, 1: Text search does not count or add up.
    - Connected questions, 2: Finds passages, not connections.
    - Traceable to a source, 4: Refers to passages.
    - Up to date, 3: As soon as the search index has been updated.
    - Little to build and maintain, 3: Search, splitting and access rules.
    - Room to grow, 5: Large collections are what it is for.
- **[[Retrieval over a Knowledge Graph]]**
    - Right figures, 2: Can count things in the graph, but is no reporting tool.
    - Connected questions, 5: Follows connections and summarises groups.
    - Traceable to a source, 4: Each connection can carry its source.
    - Up to date, 2: Only after the graph itself has been updated.
    - Little to build and maintain, 1: The graph has to be built and maintained.
    - Room to grow, 4: Grows, with more upkeep.
- **[[Questions Turned into Queries]]**
    - Right figures, 4: The database calculates correctly, but the model can write the wrong query.
    - Connected questions, 3: Only connections that are in the tables.
    - Traceable to a source, 5: The query shows how the result was reached.
    - Up to date, 5: Reads the data at the moment of the question.
    - Little to build and maintain, 3: Needs good descriptions of the data.
    - Room to grow, 4: Grows with the database.
- **[[All Sources in the Prompt]]**
    - Right figures, 1: The model does the sums itself.
    - Connected questions, 3: Sees everything, but may overlook parts.
    - Traceable to a source, 3: Can refer, within one long text.
    - Up to date, 4: As new as the files that are sent along.
    - Little to build and maintain, 5: Nothing to build.
    - Room to grow, 1: Stops when the sources no longer fit.

Named by the decision tree, without a score here: [[Answers Within User Rights]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "AI Grounding Scoring Model" --weight figures=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about. A search page or a fixed report without an AI assistant is not in this table, because there is nothing to compare: the decision tree asks about it.
