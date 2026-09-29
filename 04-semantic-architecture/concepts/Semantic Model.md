---
id: DA-CON-0012
type: concept
title: Semantic Model
domain: Semantic Architecture
layer:
- semantic
status: proposed
quality: draft
confidence: medium
epistemic_status: expert-interpretation
maturity: 3
publication_tier: community
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
definition: An explicit, governed representation of meaning — concepts, their definitions, identity criteria and semantic relationships such as specialization, generalization, part-whole and equivalence.
represented-by:
- '[[Information Model]]'
constrained-by:
- '[[Meaning Before Representation]]'
governed-by:
- '[[Semantic Architect]]'
---

# Semantic Model

## Definition

A Semantic Model is an explicit, governed representation of meaning: concepts, their definitions and identity criteria, and semantic relationships such as specialization, generalization, part-whole and equivalence.

## Explanation

The semantic model answers **"what does something mean?"** — deliberately separated from **"how is that meaning represented in an information model?"** ([[Information Model]]) and **"how is it technically implemented?"** (physical and technical layers).

Semantic models range in formality:

| Form | Formality | Typical standard |
|---|---|---|
| [[Controlled Vocabulary]] | list of approved terms | — |
| [[Taxonomy]] | hierarchy (broader/narrower) | [[SKOS]] |
| Thesaurus | hierarchy + associative relations + synonyms | [[SKOS]] |
| [[Ontology]] | classes, properties, axioms, reasoning | [[OWL 2]] on [[RDF 1.1]] |

Choosing the formality is supported by [[Semantic Modeling Approach Decision Tree]].

## Distinctions

- Versus [[Conceptual Data Model]]: the conceptual model scopes data; the semantic model defines meaning, including concepts that never become data.
- Semantic relationships (specializes, equivalent-to) are different from data relationships (foreign keys).

## Examples

- "Natural Person" specializes "Party"; "Client" is equivalent to "Customer" in the sales vocabulary.
