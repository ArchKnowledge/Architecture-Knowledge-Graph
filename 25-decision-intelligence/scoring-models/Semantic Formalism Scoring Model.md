---
id: DA-SCM-0005
type: scoring-model
title: Semantic Formalism Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-23
updated: 2026-12-30
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/185", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
summary: Comparison of a controlled vocabulary, a taxonomy and an ontology on machine reasoning, structure, maintenance by business people, exchange and effort.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: reasoning
    name: Machines can draw conclusions
    weight: 1
  - id: structure
    name: Shows how terms relate
    weight: 1
  - id: maintenance
    name: Business people can maintain it
    weight: 1
  - id: exchange
    name: Can be exchanged in a standard form
    weight: 1
  - id: effort
    name: Low effort to build and run
    weight: 1
  options:
  - option: '[[Controlled Vocabulary]]'
    scores:
      reasoning: 1
      structure: 2
      maintenance: 5
      exchange: 3
      effort: 5
    because:
      reasoning: "A list has no relationships to reason over."
      structure: "Links synonyms to a term, but has no hierarchy."
      maintenance: "A list with definitions is easy to read and change."
      exchange: "SKOS can hold it, although there is little structure to share."
      effort: "Can start as a simple list."
  - option: '[[Taxonomy]]'
    scores:
      reasoning: 2
      structure: 3
      maintenance: 4
      exchange: 5
      effort: 3
    because:
      reasoning: "Broader and narrower terms allow grouping, not more."
      structure: "Shows a hierarchy, but not what kind of relationship it is."
      maintenance: "Business people can maintain a hierarchy with some guidance."
      exchange: "SKOS is a W3C standard for exactly this."
      effort: "Needs agreement on one hierarchy."
  - option: '[[Ontology]]'
    scores:
      reasoning: 5
      structure: 5
      maintenance: 1
      exchange: 4
      effort: 1
    because:
      reasoning: "Logical axioms let software derive facts and find contradictions."
      structure: "Every type of relationship has its own meaning."
      maintenance: "Needs an ontology engineer and knowledge of logic."
      exchange: "OWL 2 is a W3C standard, but reuse takes expertise."
      effort: "Building, testing and explaining it takes much work."
assesses:
- '[[Controlled Vocabulary]]'
- '[[Taxonomy]]'
- '[[Ontology]]'
supports:
- '[[Select Semantic Modeling Formalism]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Semantic Formalism Scoring Model

## Purpose

Make the trade-offs between ways to model meaning explicit. The [[Semantic Modeling Approach Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Machines can draw conclusions (w1) | Shows how terms relate (w1) | Business people can maintain it (w1) | Can be exchanged in a standard form (w1) | Low effort to build and run (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Controlled Vocabulary]] | 1 | 2 | 5 | 3 | 5 | 64.0% |
| [[Taxonomy]] | 2 | 3 | 4 | 5 | 3 | 68.0% |
| [[Ontology]] | 5 | 5 | 1 | 4 | 1 | 64.0% |

Why these scores:

- **[[Controlled Vocabulary]]**
    - Machines can draw conclusions, 1: A list has no relationships to reason over.
    - Shows how terms relate, 2: Links synonyms to a term, but has no hierarchy.
    - Business people can maintain it, 5: A list with definitions is easy to read and change.
    - Can be exchanged in a standard form, 3: SKOS can hold it, although there is little structure to share.
    - Low effort to build and run, 5: Can start as a simple list.
- **[[Taxonomy]]**
    - Machines can draw conclusions, 2: Broader and narrower terms allow grouping, not more.
    - Shows how terms relate, 3: Shows a hierarchy, but not what kind of relationship it is.
    - Business people can maintain it, 4: Business people can maintain a hierarchy with some guidance.
    - Can be exchanged in a standard form, 5: SKOS is a W3C standard for exactly this.
    - Low effort to build and run, 3: Needs agreement on one hierarchy.
- **[[Ontology]]**
    - Machines can draw conclusions, 5: Logical axioms let software derive facts and find contradictions.
    - Shows how terms relate, 5: Every type of relationship has its own meaning.
    - Business people can maintain it, 1: Needs an ontology engineer and knowledge of logic.
    - Can be exchanged in a standard form, 4: OWL 2 is a W3C standard, but reuse takes expertise.
    - Low effort to build and run, 1: Building, testing and explaining it takes much work.

Named by the decision tree, without a score here: [[Concept-to-Model Traceability]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Semantic Formalism Scoring Model" --weight reasoning=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
