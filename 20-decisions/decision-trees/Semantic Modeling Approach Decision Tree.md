---
id: DA-DTR-0005
type: decision-tree
title: Semantic Modeling Approach Decision Tree
domain: Architecture Decisions
layer:
- semantic
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
publication_tier: professional
owner: unassigned
reviewer: unassigned
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_date: 2027-03-29
sources: []
summary: Guides the choice of semantic model formality — controlled vocabulary, SKOS taxonomy/thesaurus or OWL ontology.
recommends:
- '[[Controlled Vocabulary]]'
- '[[Taxonomy]]'
- '[[Ontology]]'
- '[[Concept-to-Model Traceability]]'
---

# Semantic Modeling Approach Decision Tree

## Purpose

Select the formality of a [[Semantic Model]]; input to [[Select Semantic Modeling Formalism]].

## Entry Question

**Q1. Must machines infer new facts or check logical consistency from the model?**

## Decision Logic

- **Q1 = YES** → evaluate an [[Ontology]] in [[OWL 2]].
- **Q1 = NO** → **Q2. Are hierarchy (broader/narrower), synonyms or mappings to external vocabularies needed?**
  - **YES** → evaluate a [[Taxonomy]] / thesaurus in [[SKOS]].
  - **NO** → evaluate a [[Controlled Vocabulary]].
- **In all cases** → **Q3. Will data models represent these concepts?** → **YES** → apply [[Concept-to-Model Traceability]].

## Outcomes

| Path | Evaluate |
|---|---|
| reasoning required | [[Ontology]] ([[OWL 2]]) |
| hierarchy/synonyms/mappings | [[Taxonomy]] ([[SKOS]]) |
| flat list of terms | [[Controlled Vocabulary]] |

## Assumptions

- SKOS and OWL can be combined; the tree picks the primary formalism.

## Limitations

- Does not cover property-graph or UML-only semantic approaches.
